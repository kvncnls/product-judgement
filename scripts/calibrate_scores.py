"""Offline score comparison for manually collected reviews. No model or network calls."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

if __package__:
    from .yaml_utils import safe_load
else:
    from yaml_utils import safe_load

FIXTURES = Path(__file__).resolve().parents[1] / "tests" / "score-calibration.yml"
DIMENSIONS = {
    "focal": ["Information Architecture", "Progressive Disclosure", "Visual Hierarchy"],
    "compass": ["Orientation", "Path Economy", "Continuity"],
    "flywheel": ["Trust", "Activation", "Value Realization", "Relationship"],
    "soul": ["Placement", "Proportion", "Character"],
}
BANDS = ("Broken", "Significant rework", "Solid", "Excellent")


def band_for(skill, scores, *, comprehension_failed=False):
    """Use the exact average. Every component must reach 3 for Solid or better."""
    if not isinstance(scores, list) or len(scores) != len(DIMENSIONS[skill]):
        raise ValueError(f"Expected one rating for each {skill} dimension")
    for value in scores:
        if value is not None and (type(value) is not int or not 0 <= value <= 4):
            raise ValueError(f"Expected an integer from 0 to 4 or null, got {value!r}")
    if None in scores:
        return None
    average = sum(scores) / len(scores)
    if 0 in scores or average <= 1.5:
        return "Broken"
    if min(scores) < 3:
        return "Significant rework"
    if average < 3.5 or (skill == "focal" and comprehension_failed):
        return "Solid"
    return "Excellent"


def template(data):
    """Withhold the proposed ratings and rationale from the candidate."""
    cases = {}
    for key, case in data["cases"].items():
        dimensions = DIMENSIONS[case["skill"]]
        cases[key] = {
            "skill": case["skill"],
            "task": case["task"],
            "dimensions": dimensions,
            "devices": {
                device: dict(scores=[None] * len(dimensions), band=None, evidence=None, severity=None)
                for device in case["devices"]
            },
        }
    return dict(rubric=data["rubric"], tool="", model="", cases=cases)


def compare(data, run):
    """Return disagreements per case and device, never a blended product score."""
    blank = template(data)
    if not run["tool"].strip() or not run["model"].strip():
        raise ValueError("Identify both the host tool and model")
    if run["rubric"] != data["rubric"] or run["cases"].keys() != blank["cases"].keys():
        raise ValueError("Use the same rubric and set of cases")
    differences = []
    for key, case in data["cases"].items():
        observed = run["cases"][key]
        original = blank["cases"][key]
        if any(observed[k] != original[k] for k in ("skill", "task", "dimensions")):
            raise ValueError(f"{key}: scenario or dimension order changed")
        if observed["devices"].keys() != case["devices"].keys():
            raise ValueError(f"{key}: unmatched devices")
        for device, expected in case["devices"].items():
            actual = observed["devices"][device]
            label = f"{key}/{device}"
            for row in (expected, actual):
                band_for(case["skill"], row["scores"])
                if row["band"] not in (*BANDS, None):
                    raise ValueError(f"{label}: unknown band")
                if row["evidence"] not in ("Strong", "Moderate", "Weak", "Unknown"):
                    raise ValueError(f"{label}: give the evidence strength for the main finding")
                if row["severity"] not in ("P0", "P1", "P2", "P3", "none", None):
                    raise ValueError(f"{label}: invalid severity")
            for name, wanted, found in zip(
                original["dimensions"], expected["scores"], actual["scores"], strict=True
            ):
                if wanted != found:
                    differences.append(f"{label} {name}: {found!r} (anchor {wanted!r})")
            for field in ("band", "evidence", "severity"):
                if actual[field] != expected[field]:
                    differences.append(f"{label} {field}: {actual[field]!r} (anchor {expected[field]!r})")
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="*", help="Filled JSON templates, one per run")
    opts = parser.parse_args()
    data = safe_load(FIXTURES.read_text(encoding="utf-8"))
    if not opts.runs:
        print(json.dumps(template(data), indent=2))
        return 0
    print("Human-reviewed anchors" if data["human_review"] else "Proposed anchors, awaiting human review")
    changed = False
    for path in opts.runs:
        try:
            run = json.loads(path.read_text(encoding="utf-8"))
            differences = compare(data, run)
        except (OSError, ValueError, KeyError, AttributeError, TypeError) as error:
            parser.error(f"{path}: {error}")
        print(f"{path} ({run['tool']}, {run['model']}): {len(differences)} differences")
        for item in differences:
            print("  " + item)
        changed |= bool(differences)
    return int(changed)


if __name__ == "__main__":
    raise SystemExit(main())
