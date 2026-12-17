"""Offline calibration, scoring boundaries and device isolation."""

from copy import deepcopy
from itertools import product
import unittest

if __package__:
    from . import calibrate_scores as scoring
else:
    import calibrate_scores as scoring


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.data = scoring.safe_load(scoring.FIXTURES.read_text(encoding="utf-8"))
        self.run = scoring.template(self.data)
        self.run.update(tool="local test", model="fixture")
        for key, case in self.data["cases"].items():
            self.run["cases"][key]["devices"] = deepcopy(case["devices"])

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
