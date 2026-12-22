#!/usr/bin/env python3
"""Synchronize canonical shared contract fragments into installed Skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path


if __package__:
    from .skill_catalog import REVIEWERS, SKILLS
else:
    from skill_catalog import REVIEWERS, SKILLS


ROOT = Path(__file__).resolve().parent.parent
AUDIT = ["confidence", "devices", "reconciliation", "evidence", "bands", "severity"]


def main(argv: list[str]) -> int:
    if any(argument != "--check" for argument in argv):
        print("Usage: uv run scripts/sync_contracts.py [--check]", file=sys.stderr)
        return 1
    check = "--check" in argv

    changes: dict[str, str] = {}
    errors: list[str] = []

    targets: list[tuple[str, list[str]]] = [
        (f"{skill}/reference/review.md", [*AUDIT, "anchors"]) for skill in REVIEWERS
    ]
    targets.append(("product-judgement/reference/audit.md", AUDIT))
    targets.append(("README.md", ["modes"]))
    for skill in SKILLS:
        fragments = ["modes", "first-principles", "consult", "context"]
        if skill in REVIEWERS or skill == "product-judgement":
            fragments.append("score-key")
        elif skill == "signal":
            fragments.append("confidence")
        targets.append((f"{skill}/SKILL.md", fragments))

    canonical: dict[str, str] = {}
    for name in sorted({fragment for _, fragments in targets for fragment in fragments}):
        path = ROOT / "contracts" / f"{name}.md"
        try:
            canonical[name] = path.read_bytes().decode("utf-8").strip()
            if not canonical[name]:
                errors.append(f"contracts/{name}.md: must not be empty")
        except FileNotFoundError:
            errors.append(f"contracts/{name}.md: missing")
        except UnicodeDecodeError as error:
            errors.append(f"contracts/{name}.md: invalid UTF-8 ({error})")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    for relative_path, fragments in targets:
        path = ROOT / relative_path
        try:
            content = path.read_bytes().decode("utf-8")
        except FileNotFoundError:
            errors.append(f"{relative_path}: missing")
            continue
        except UnicodeDecodeError as error:
            errors.append(f"{relative_path}: invalid UTF-8 ({error})")
            continue
        original = content
        for name in fragments:
            start = f"<!-- BEGIN SHARED: {name} -->"
            finish = f"<!-- END SHARED: {name} -->"
            pattern = re.compile(re.escape(start) + r"\n.*?\n" + re.escape(finish), re.DOTALL)
            matches = pattern.findall(content)
            if len(matches) != 1:
                errors.append(f"{relative_path}: expected exactly one {name} fragment, found {len(matches)}")
                continue
            content = pattern.sub(
                lambda _match: f"{start}\n{canonical[name]}\n{finish}",
                content,
                count=1,
            )

        for earlier, later in (("consult", "context"), ("devices", "reconciliation")):
            if later in fragments:
                first = content.find(f"<!-- END SHARED: {earlier} -->")
                second = content.find(f"<!-- BEGIN SHARED: {later} -->")
                if 0 <= second < first:
                    errors.append(f"{relative_path}: {later} fragment must follow {earlier}")
        if content != original:
            changes[relative_path] = content

    # Installed Skills must work independently, including Product Judgement without its siblings.
    calculator = ROOT / "scripts" / "score_band.py"
    try:
        source = calculator.read_bytes().decode("utf-8")
        if not source.strip():
            raise ValueError("empty calculator")
        compile(source, str(calculator), "exec")
        for skill in (*REVIEWERS, "product-judgement"):
            target = ROOT / skill / "scripts" / calculator.name
            if target.parent.is_symlink() or target.is_symlink():
                errors.append(f"{target}: refusing to write through a symlink")
            elif not target.exists() or target.read_bytes() != source.encode("utf-8"):
                changes[target.relative_to(ROOT).as_posix()] = source
    except (OSError, ValueError, SyntaxError) as error:
        errors.append(f"scripts/score_band.py: {error}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    if check:
        if changes:
            changed = ", ".join(changes)
            print(
                f"Shared contracts are stale: {changed}. Run uv run scripts/sync_contracts.py",
                file=sys.stderr,
            )
            return 1
        print(
            "Shared consultation, context, evidence, device, reconciliation, confidence, "
            "score and severity contracts are current."
        )
        return 0

    for relative_path, content in changes.items():
        (ROOT / relative_path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / relative_path).write_bytes(content.encode("utf-8"))
    print(f"Synchronized {len(changes)} Skill file(s) from contracts/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
