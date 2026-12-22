"""Offline calibration, scoring boundaries and device isolation."""

from copy import deepcopy
from itertools import product
from pathlib import Path
import subprocess
import sys
import unittest

if __package__:
    from . import calibrate_scores as scoring
    from . import score_band as canonical
else:
    import calibrate_scores as scoring
    import score_band as canonical


ROOT = Path(__file__).resolve().parent.parent


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.data = scoring.safe_load(scoring.FIXTURES.read_text(encoding="utf-8"))
        self.run = scoring.template(self.data)
        self.run.update(tool="local test", model="fixture")
        for key, case in self.data["cases"].items():
            self.run["cases"][key]["devices"] = deepcopy(case["devices"])

    def test_calibration_reexports_canonical_calculator(self):
        self.assertIs(scoring.DIMENSIONS, canonical.DIMENSIONS)
        self.assertIs(scoring.BANDS, canonical.BANDS)
        self.assertIs(scoring.band_for, canonical.band_for)

    def test_all_score_combinations_match_published_intervals(self):
        for skill, dimensions in scoring.DIMENSIONS.items():
            n = len(dimensions)
            thresholds = [5, 9, 11] if n == 3 else [7, 12, 14]
            for row in product(range(5), repeat=n):
                raw = sum(sum(row) >= threshold for threshold in thresholds)
                ceiling = (0, 1, 1, 3, 3)[min(row)]
                expected = scoring.BANDS[min(raw, ceiling)]
                self.assertEqual(scoring.band_for(skill, list(row)), expected, (skill, row))
            for index in range(n):
                row = [4] * n
                row[index] = None
                self.assertIsNone(scoring.band_for(skill, row))

    def test_same_75_percent_total_can_have_different_bands(self):
        for skill, dimensions in scoring.DIMENSIONS.items():
            with self.subTest(skill=skill):
                solid = [3] * len(dimensions)
                uneven = [4, 2, *solid[2:]]
                self.assertEqual(sum(solid), sum(uneven))
                self.assertEqual(scoring.band_for(skill, solid), "Solid")
                self.assertEqual(scoring.band_for(skill, uneven), "Significant rework")

    def test_high_scores_cannot_offset_poor_design(self):
        for scores, band in [
            ([4, 4, 0], "Broken"),
            ([3, 3, 2], "Significant rework"),
            ([4, 4, 1], "Significant rework"),
            ([4, 3, 2], "Significant rework"),
            ([3, 3, 3], "Solid"),
        ]:
            self.assertEqual(scoring.band_for("compass", scores), band)
        self.assertEqual(scoring.band_for("flywheel", [4, 4, 4, 2]), "Significant rework")
        self.assertEqual(scoring.band_for("flywheel", [4, 4, 3, 3]), "Excellent")
        self.assertIsNone(scoring.band_for("flywheel", [None, 2, None, None]))

    def test_comprehension_caps_only_an_otherwise_excellent_focal_band(self):
        for scores, band in [([4, 4, 3], "Solid"), ([4, 4, 0], "Broken"), ([4, None, 4], None)]:
            self.assertEqual(scoring.band_for("focal", scores, comprehension_failed=True), band)
        self.assertEqual(scoring.band_for("focal", [4, 4, 3]), "Excellent")

    def test_anchors_match_rubric_and_are_hidden_from_template(self):
        blank = scoring.template(self.data)
        skills = set()
        for key, case in self.data["cases"].items():
            skills.add(case["skill"])
            self.assertNotIn("rationale", blank["cases"][key])
            self.assertTrue(case["rationale"].strip())
            for device, anchor in case["devices"].items():
                output = blank["cases"][key]["devices"][device]
                self.assertTrue(all(value is None for value in output["scores"]))
                self.assertIsNone(output["band"])
                self.assertIsNone(output["severity"])
                self.assertIsNone(output["evidence"])
                self.assertEqual(scoring.band_for(case["skill"], anchor["scores"]), anchor["band"])
        self.assertEqual(skills, set(scoring.DIMENSIONS))
        self.assertEqual(scoring.compare(self.data, self.run), [])

    def test_cross_device_regression_cannot_cancel_a_gain(self):
        devices = self.run["cases"]["application"]["devices"]
        devices["desktop"].update(scores=[3, 3, 3], band="Solid")
        devices["mobile"].update(scores=[3, 2, 3], band="Significant rework")
        differences = scoring.compare(self.data, self.run)
        self.assertEqual(len(differences), 4)
        self.assertIn("application/desktop Path Economy", differences[0])
        self.assertIn("application/desktop band", differences[1])
        self.assertIn("application/mobile Path Economy", differences[2])
        self.assertIn("application/mobile band", differences[3])

    def test_evidence_and_severity_are_independent(self):
        self.run["cases"]["inaccessible-submit"]["devices"]["desktop"].update(
            evidence="Moderate", severity="P2"
        )
        differences = scoring.compare(self.data, self.run)
        self.assertEqual(len(differences), 2)
        self.assertIn("evidence", differences[0])
        self.assertIn("severity", differences[1])

    def test_bad_ratings_and_incomparable_runs_are_rejected(self):
        for invalid in ([3, 3], [True, 2, 3], [1, -1, 4], [1.5, 2, 3], [4, 5, 1]):
            with self.assertRaises(ValueError):
                scoring.band_for("soul", invalid)
        for field in ("dimensions", "task", "devices"):
            run = deepcopy(self.run)
            run["cases"]["application"][field] = {}
            with self.assertRaises(ValueError):
                scoring.compare(self.data, run)
        self.run["rubric"] = "previous"
        with self.assertRaises(ValueError):
            scoring.compare(self.data, self.run)

    def test_generalist_has_no_composite_band(self):
        self.assertNotIn("product-judgement", canonical.DIMENSIONS)
        with self.assertRaises(ValueError):
            canonical.band_for("product-judgement", [4, 4, 4])


class ScoreBandCLITests(unittest.TestCase):
    def run_cli(self, *arguments):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "score_band.py"), *arguments],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_complete_scores_print_only_the_band(self):
        result = self.run_cli("compass", "2", "1", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Broken\n")

    def test_first_matching_band_in_each_standalone_install(self):
        for name in (*scoring.DIMENSIONS, "product-judgement"):
            for last, expected in (("2", "Broken"), ("3", "Significant rework")):
                with self.subTest(skill=name, last=last):
                    result = subprocess.run(
                        [sys.executable, "-I", "scripts/score_band.py", "flywheel", "2", "1", "1", last],
                        cwd=ROOT / name, capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout, expected + "\n")

    def test_ne_suppresses_the_band(self):
        result = self.run_cli("compass", "2", "NE", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "N/E\n")

    def test_focal_comprehension_failure_caps_excellent(self):
        result = self.run_cli("focal", "4", "4", "4", "--comprehension-failed")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Solid\n")

    def test_cli_rejects_generalist_and_noncanonical_scores(self):
        for arguments in (
            ("product-judgement", "4", "4", "4"),
            ("focal", "4", "4", "4.0"),
            ("focal", "4", "4", "5"),
            ("focal", "4", "4"),
            ("compass", "4", "4", "4", "--comprehension-failed"),
        ):
            with self.subTest(arguments=arguments):
                result = self.run_cli(*arguments)
                self.assertEqual(result.returncode, 2)
                self.assertTrue(result.stderr.strip())


if __name__ == "__main__":
    unittest.main(verbosity=2)
