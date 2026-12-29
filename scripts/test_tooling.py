#!/usr/bin/env python3
"""Offline regressions for source validation and generated-file maintenance."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent


class ToolingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory(prefix="product-judgement-tooling-")
        cls.checkout = Path(cls.temporary.name) / "checkout"
        shutil.copytree(
            ROOT,
            cls.checkout,
            ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "dist", "results"),
        )

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def run_tool(self, name, *arguments):
        return subprocess.run(
            [sys.executable, str(self.checkout / "scripts" / name), *arguments],
            cwd=self.checkout,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def check_rejected_edit(self, path, transform, expected):
        target = self.checkout / path
        original = target.read_bytes()
        try:
            target.write_text(transform(original.decode("utf-8")), encoding="utf-8")
            result = self.run_tool("verify.py")
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn(expected, result.stderr)
        finally:
            target.write_bytes(original)

    def test_clean_checkout(self):
        result = self.run_tool("verify.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_one_correct_legend_cannot_mask_a_stale_scored_example(self):
        self.check_rejected_edit(
            "focal/reference/examples.md",
            lambda text: text.replace("You don’t need a perfect score.", "Aim for perfection.", 1),
            "inconsistent worked score key",
        )

    def test_coordinated_scorecard_explains_the_per_criterion_target(self):
        self.check_rejected_edit(
            "product-judgement/reference/audit.md",
            lambda text: text.replace("3/4 (75%) in every criterion", "75% overall"),
            "holistic score key",
        )

    def test_holistic_audit_rejects_reordered_reviewers(self):
        self.check_rejected_edit(
            "product-judgement/reference/audit.md",
            lambda text: text.replace("1. **Focal**", "1. **Compass**").replace(
                "2. **Compass**", "2. **Focal**"
            ),
            "expected holistic order",
        )

    def test_signal_is_required_in_the_package(self):
        self.check_rejected_edit(
            "package.json",
            lambda text: text.replace('    "signal/",\n', ""),
            "omits signal/",
        )

    def test_frontmatter_description_limit(self):
        # A Unicode character counts as one character, not its UTF-8 byte length.
        self.check_rejected_edit(
            "focal/SKILL.md",
            lambda text: text.replace("description:", "description: " + "é" * 1025 + "\nold-description:", 1),
            "1024",
        )

    def test_frontmatter_aliases_are_rejected(self):
        self.check_rejected_edit(
            "focal/SKILL.md",
            lambda text: text.replace("license: MIT", "license: &license MIT\nmetadata: *license", 1),
            "alias",
        )

    def test_yaml_objects_are_rejected(self):
        self.check_rejected_edit(
            "focal/SKILL.md",
            lambda text: text.replace("license: MIT", "license: !!python/object:builtins.object {}", 1),
            "YAML",
        )

    def test_ci_cannot_invoke_paid_harness(self):
        self.check_rejected_edit(
            ".github/workflows/verify.yml",
            lambda text: text + '\n      - run: uv run "scripts/eval.py" --ablation\n',
            "must not run scripts/eval.py",
        )

    def test_stale_bundle_is_rejected_and_rebuild_repairs_it(self):
        target = self.checkout / "bundles/focal.md"
        original = target.read_bytes()
        try:
            target.write_bytes(original + b"Stale generated text.\n")
            result = self.run_tool("build_bundles.py", "--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(target.read_bytes(), original + b"Stale generated text.\n")
            result = self.run_tool("build_bundles.py")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(target.read_bytes(), original)
        finally:
            target.write_bytes(original)

    def test_bundles_include_one_root_license_and_refresh_after_edit(self):
        license_path = self.checkout / "LICENSE"
        original_license = license_path.read_bytes()
        bundle_names = ("signal", "focal", "compass", "flywheel", "soul", "product-judgement", "all")
        bundle_paths = [self.checkout / "bundles" / f"{name}.md" for name in bundle_names]
        originals = {path: path.read_bytes() for path in bundle_paths}

        try:
            for path, content in originals.items():
                self.assertEqual(content.count(original_license), 1, path)

            updated_license = original_license.rstrip(b"\n") + b"\n\nTemporary tooling-test notice.\n"
            license_path.write_bytes(updated_license)
            check = self.run_tool("build_bundles.py", "--check")
            self.assertNotEqual(check.returncode, 0, check.stdout + check.stderr)
            for name in bundle_names:
                self.assertIn(f"bundles/{name}.md", check.stderr + check.stdout)

            regenerate = self.run_tool("build_bundles.py")
            self.assertEqual(regenerate.returncode, 0, regenerate.stdout + regenerate.stderr)
            for path in bundle_paths:
                self.assertEqual(path.read_bytes().count(updated_license), 1, path)

            current = self.run_tool("build_bundles.py", "--check")
            self.assertEqual(current.returncode, 0, current.stdout + current.stderr)
        finally:
            license_path.write_bytes(original_license)
            for path, content in originals.items():
                path.write_bytes(content)

    def test_contract_check_is_read_only_and_sync_repairs_it(self):
        for name, path, other in (
            ("score-key", "product-judgement/SKILL.md", "focal/SKILL.md"),
            ("initiative", "soul/SKILL.md", "flywheel/SKILL.md"),
            ("first-principles", "product-judgement/SKILL.md", "soul/SKILL.md"),
            ("first-principles", "signal/SKILL.md", "compass/SKILL.md"),
            ("bands", "flywheel/reference/review.md", "product-judgement/reference/audit.md"),
            ("evidence", "focal/reference/review.md", "compass/reference/review.md"),
            ("context", "focal/SKILL.md", "product-judgement/SKILL.md"),
            ("reconciliation", "focal/reference/review.md", "product-judgement/reference/audit.md"),
            ("severity", "product-judgement/reference/audit.md", "soul/reference/review.md"),
        ):
            with self.subTest(fragment=name):
                self.check_contract_repair(path, name, other)

    def check_contract_repair(self, path, fragment, untouched_path):
        target = self.checkout / path
        original = target.read_bytes()
        untouched = self.checkout / untouched_path
        untouched_original = untouched.read_bytes()
        begin = f"<!-- BEGIN SHARED: {fragment} -->\n".encode("utf-8")
        stale = original.replace(begin, begin + b"Stale fragment.\n", 1)
        self.assertNotEqual(stale, original)
        try:
            target.write_bytes(stale)

            result = self.run_tool("sync_contracts.py", "--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"Shared contracts are stale: {path}", result.stderr)
            self.assertEqual(target.read_bytes(), stale)
            self.assertEqual(untouched.read_bytes(), untouched_original)

            result = self.run_tool("sync_contracts.py")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(target.read_bytes(), original)
            self.assertEqual(untouched.read_bytes(), untouched_original)
        finally:
            target.write_bytes(original)

    def test_calculator_sync_repairs_missing_and_stale_standalone_copies(self):
        canonical = (self.checkout / "scripts/score_band.py").read_bytes()
        generalist = self.checkout / "product-judgement/scripts/score_band.py"
        focal = self.checkout / "focal/scripts/score_band.py"
        try:
            generalist.unlink()
            focal.write_bytes(b"# out of date\n")
            check = self.run_tool("sync_contracts.py", "--check")
            self.assertNotEqual(check.returncode, 0)
            self.assertIn("product-judgement/scripts/score_band.py", check.stderr)
            self.assertIn("focal/scripts/score_band.py", check.stderr)
            self.assertFalse(generalist.exists())
            self.assertEqual(focal.read_bytes(), b"# out of date\n")
            sync = self.run_tool("sync_contracts.py")
            self.assertEqual(sync.returncode, 0, sync.stderr)
            for skill in ("focal", "compass", "flywheel", "soul", "product-judgement"):
                self.assertEqual((self.checkout / skill / "scripts/score_band.py").read_bytes(), canonical)
            self.assertFalse((self.checkout / "signal/scripts/score_band.py").exists())
        finally:
            focal.write_bytes(canonical)
            generalist.write_bytes(canonical)

    def test_empty_canonical_contract_never_erases_installed_guidance(self):
        contract = self.checkout / "contracts/context.md"
        skill = self.checkout / "product-judgement/SKILL.md"
        original, installed = contract.read_bytes(), skill.read_bytes()
        try:
            contract.write_bytes(b"  \n")
            result = self.run_tool("sync_contracts.py")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("contracts/context.md: must not be empty", result.stderr)
            self.assertEqual(skill.read_bytes(), installed)
        finally:
            contract.write_bytes(original)

    def test_duplicate_contract_marker_prevents_partial_writes(self):
        target = self.checkout / "focal/reference/review.md"
        original = target.read_bytes()
        duplicate = original + b"\n<!-- BEGIN SHARED: evidence -->\nDuplicate.\n<!-- END SHARED: evidence -->\n"
        try:
            target.write_bytes(duplicate)
            result = self.run_tool("sync_contracts.py")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("expected exactly one evidence fragment", result.stderr)
            self.assertEqual(target.read_bytes(), duplicate)
        finally:
            target.write_bytes(original)

    def test_release_version_mismatch(self):
        result = self.run_tool("check_version.py", "0.0.0-invalid")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for path in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"):
            self.assertIn(path, result.stderr)

    def test_missing_release_version(self):
        result = self.run_tool("check_version.py")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
