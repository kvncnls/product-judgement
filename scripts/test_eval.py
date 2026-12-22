#!/usr/bin/env python3
"""Offline unit coverage for the Python behavioral evaluation harness."""

from __future__ import annotations

import hashlib
import importlib.util
import contextlib
import io
import json
import os
from pathlib import Path
import signal
import sys
import tempfile
import time
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("product_judgement_eval", ROOT / "scripts" / "eval.py")
assert SPEC and SPEC.loader
EVAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EVAL)


class EvaluationHelperTests(unittest.TestCase):
    def test_five_modes_and_matched_review_audit_inputs(self):
        fixtures = {c["id"]: c for c in EVAL.load_fixtures(EVAL.FIXTURE_PATH)}
        modes = ("consult", "build", "review", "explore", "audit")
        for skill in ("product-judgement", "signal", "focal", "compass", "flywheel", "soul"):
            with self.subTest(skill=skill):
                cases = {m: fixtures[f"everyday-{skill}-{m}"] for m in modes}
                for mode, case in cases.items():
                    self.assertEqual((case["skill"], case["mode"]), (skill, mode))
                for field in ("scenario", "evidence"):
                    self.assertEqual(cases["review"][field], cases["audit"][field])
                for invoke in ("slash", "auto"):
                    prompts = {
                        m: EVAL.render_candidate_prompt(
                            skill, m, c["scenario"], c["evidence"], invoke, "product-judgement"
                        ).splitlines()
                        for m, c in cases.items()
                    }
                    self.assertEqual(len({lines[0] for lines in prompts.values()}), len(modes))
                    self.assertEqual(prompts["review"][1:], prompts["audit"][1:])

        integrated = {c["id"]: c for c in EVAL.load_integration_fixtures(str(ROOT / "tests/integration.yml"))}
        native = {m: integrated[f"everyday-product-{m}-access"] for m in modes}
        self.assertEqual(native["review"]["window"], native["audit"]["window"])
        self.assertEqual(native["review"]["prompt"].replace(" Review ", " Audit "), native["audit"]["prompt"])

    def test_soul_review_and_audit_differ_only_in_request(self):
        cases = {case["id"]: case for case in EVAL.load_fixtures(EVAL.FIXTURE_PATH)}
        review, audit = (cases[key] for key in ("soul-ui-review-everyday", "soul-ui-audit-receipt"))
        for field in ("skill", "scenario", "evidence"):
            self.assertEqual(review[field], audit[field])
        self.assertEqual((review["skill"], review["mode"], audit["mode"]), ("soul", "review", "audit"))
        for invoke in ("slash", "auto"):
            def prompt(case):
                return EVAL.render_candidate_prompt(
                    case["skill"], case["mode"], case["scenario"], case["evidence"],
                    invoke, "product-judgement",
                )

            first, second = prompt(review).splitlines(), prompt(audit).splitlines()
            self.assertNotEqual(first[0], second[0])
            self.assertEqual(first[1:], second[1:])

    def test_scoring_pairs_keep_the_task_and_extend_only_its_evidence(self):
        """Changing the task or dropping earlier evidence would confound the comparison."""
        standalone = EVAL.load_fixtures(EVAL.FIXTURE_PATH)
        integrated = EVAL.load_integration_fixtures(str(ROOT / "tests/integration.yml"))
        cases = {c["id"]: c for c in standalone + integrated}
        for skill in ("focal", "compass", "flywheel", "soul", "product-judgement"):
            for left, right in (("cause-one", "cause-two"), ("evidence-missing", "evidence-present")):
                with self.subTest(skill=skill, pair=left):
                    first, second = (cases[f"pair-{skill}-{suffix}"] for suffix in (left, right))
                    if skill == "product-judgement":
                        for field in ("prompt", "project", "omit_skills"):
                            self.assertEqual(first.get(field), second.get(field))
                        start, extended = (" ".join(c["window"].split()) for c in (first, second))
                        self.assertTrue(extended.startswith(start + " "))
                    else:
                        for case in (first, second):
                            self.assertEqual((case["skill"], case["mode"]), (skill, "audit"))
                        self.assertEqual(first["scenario"], second["scenario"])
                        self.assertEqual(first["evidence"], second["evidence"][:-1])
                    self.assertNotEqual(first["expected"], second["expected"])

    def test_fixture_fingerprint_preserves_legacy_serialization(self):
        # Fixed input keeps the serialization contract test independent of
        # legitimate additions and edits to the behavioral fixture collection.
        fixture = {
            "skill": "focal",
            "id": "fingerprint-fixture",
            "mode": "audit",
            "scenario": "Audit an expert dashboard with café metrics.",
            "evidence": ["The organizing intent is routing."],
            "expected": ["Classify the screen as a hub before scoring."],
            "reject": ["Require four or fewer total routes."],
        }
        actual = hashlib.sha256(EVAL.canonical_fixture_yaml(fixture).encode()).hexdigest()
        self.assertEqual(actual, "40320e8ddcab6741c29b0f83db052cde5a7289a461aa4be26e8a3c393b330004")

    def test_signal_brief_interview_and_consult_are_distinct(self):
        for invoke in ("slash", "auto"):
            def prompt(mode):
                return EVAL.render_candidate_prompt(
                    "signal", mode, "Should we build this?", [], invoke, "product-judgement"
                )

            self.assertIn("first turn", prompt("challenge"))
            self.assertNotIn("Do not ask", prompt("challenge"))
            self.assertIn("quick consultation", prompt("consult"))
            self.assertNotIn("interview", prompt("consult"))
            self.assertIn("decision brief", prompt("brief"))
            self.assertNotIn("first turn", prompt("brief"))
            self.assertNotIn("quick consultation", prompt("brief"))
            self.assertIn("Audit this.", prompt("audit"))
            with self.assertRaises(ValueError):
                prompt("score")

    def test_shared_scenarios_only_expand_to_scored_reviewers(self):
        fixtures = EVAL.load_fixtures(EVAL.FIXTURE_PATH)
        rows = EVAL.expand_rows(fixtures, EVAL.default_options(), "product-judgement")
        self.assertEqual(
            {row["skill"] for row in rows if row["declared_skill"] == "shared"},
            {"focal", "compass", "flywheel", "soul"},
        )
        self.assertEqual(
            {row["mode"] for row in rows if row["skill"] == "signal"},
            {"brief", "consult", "challenge", "explore", "review", "build", "audit"},
        )

    def test_integration_cases_keep_the_native_prompt_and_isolate_evidence(self):
        cases = EVAL.load_integration_fixtures(str(ROOT / "tests/integration.yml"))
        rows = EVAL.expand_integration_rows(cases)
        self.assertTrue(all(ok for _, ok in EVAL.candidate_prompt_leak_selftest(rows)))
        paired = [row for row in rows if row["id"] == "bare-design"]
        self.assertEqual([row["prompt"] for row in paired], ["Review this design $product-judgement"] * 2)
        self.assertEqual(len({row["integration_context_sha256"] for row in paired}), 1)
        self.assertEqual({row["integration_arm"]["id"] for row in paired}, {"folders", "bundle"})
        checkout = [row for row in rows if row["id"] in ("repeat-checkout", "missing-soul")]
        self.assertEqual(len(checkout), 3)
        self.assertEqual(EVAL.plan_control_pairs(checkout, 2), [])
        self.assertEqual(len({row["prompt_sha256"] for row in checkout}), 1)
        self.assertEqual(len({row["integration_context_sha256"] for row in checkout}), 1)
        with contextlib.ExitStack() as stack:
            EVAL.stage_integration_rows(paired + checkout, EVAL.default_options(), stack)
            roots = [Path(row["cwd"]) for row in paired + checkout]
            self.assertEqual(len(set(roots)), 5)
            for row in paired + checkout:
                root = Path(row["cwd"])
                arm = row["integration_arm"]
                for name, content in row["project"].items():
                    self.assertEqual((root / name).read_text(encoding="utf-8"), content)
                if arm["id"] == "bundle":
                    self.assertEqual((root / arm["path"]).read_bytes(), (ROOT / arm["path"]).read_bytes())
                    self.assertFalse(any(root.glob("*/SKILL.md")))
                else:
                    self.assertFalse((root / "bundles").exists())
                    expected = set(EVAL.SKILLS)
                    if row["id"] == "missing-soul":
                        expected.remove("soul")
                    self.assertEqual({p.parent.name for p in root.glob("*/SKILL.md")}, expected)
        self.assertFalse(any(root.exists() for root in roots))

    def test_integration_rejects_unsafe_or_contaminated_cases(self):
        case = {"id": "one", "prompt": "Review the selection.", "window": "Desktop.",
                "expected": ["Hidden test criterion."], "reject": ["Invent a result."]}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cases.yml"
            for override in (
                {"id": "../invalid"}, {"omit_skills": ["unrelated"]},
                {"project": {"../file": "x"}}, {"project": {"/file": "x"}},
                {"project": {"soul/SKILL.md": "x"}}, {"project": {"test": 3}},
            ):
                with self.subTest(override=override):
                    path.write_text(json.dumps([{**case, **override}]), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        EVAL.load_integration_fixtures(str(path))
        for field in ({"window": case["expected"][0]}, {"project": {"file": case["reject"][0]}}):
            rows = EVAL.expand_integration_rows([{**case, **field}])
            self.assertTrue(all(not ok for _, ok in EVAL.candidate_prompt_leak_selftest(rows)))

    def test_generalist_uses_the_collection_plugin_namespace(self):
        rows = EVAL.expand_rows(
            EVAL.load_fixtures(EVAL.FIXTURE_PATH), EVAL.default_options(), EVAL.load_plugin_name()
        )
        generalist = [row for row in rows if row["skill"] == "product-judgement"]
        self.assertTrue(generalist)
        for row in generalist:
            self.assertEqual(row["prompt"], "/product-judgement:product-judgement " + row["ablation_prompt"])

    def test_prompt_and_excerpt_self_checks_pass(self):
        self.assertTrue(all(ok for _label, ok in EVAL.excerpt_selftest()))
        rows = EVAL.expand_rows(
            EVAL.load_fixtures(EVAL.FIXTURE_PATH),
            EVAL.default_options(),
            "product-judgement",
        )
        checks = EVAL.all_prompt_selftests(rows, "product-judgement")
        self.assertTrue(rows)
        self.assertTrue(all(ok for _label, ok in checks))

    def test_excerpt_adjudication_downgrades_unverifiable_verdicts(self):
        verdicts = [
            {
                "n": 1,
                "kind": "expected",
                "verdict": "pass",
                "excerpt": "present span",
                "reason": "ok",
            },
            {
                "n": 2,
                "kind": "expected",
                "verdict": "pass",
                "excerpt": "",
                "reason": "missing quote",
            },
            {
                "n": 3,
                "kind": "reject",
                "verdict": "fail",
                "excerpt": "invented span",
                "reason": "bad",
            },
        ]
        fabricated, empty = EVAL.adjudicate_verdicts(
            verdicts, "The present span is in this transcript."
        )
        self.assertEqual((fabricated, empty), (1, 1))
        self.assertEqual(verdicts[0]["verdict"], "pass")
        self.assertEqual(verdicts[1]["verdict"], "fail")
        self.assertEqual(verdicts[2]["verdict"], "unclear")

    def test_envelope_and_judge_payload_guards(self):
        with self.assertRaises(EVAL.RunnerError):
            EVAL.parse_envelope("", "authentication failed")
        with self.assertRaises(EVAL.RunnerError):
            EVAL.parse_envelope("[]", "")
        with self.assertRaises(EVAL.RunnerError):
            EVAL.parse_envelope(
                '{"is_error":"authentication failed","result":"expired"}', ""
            )
        payload = EVAL.judge_payload(
            {"structuredOutput": '{"verdicts": [{"n": 1}]}'}
        )
        self.assertEqual(payload["verdicts"][0]["n"], 1)
        self.assertEqual(
            EVAL.judge_payload({"result": [{"n": 1}]}),
            {"verdicts": [{"n": 1}]},
        )
        assertions = [{"n": 1, "kind": "expected", "text": "x"}]
        self.assertIsNone(
            EVAL.shape_error(
                [{"n": 1, "kind": "expected", "verdict": "pass"}],
                assertions,
            )
        )
        self.assertIn(
            "expected 1 verdicts",
            EVAL.shape_error([], assertions),
        )

    def test_ruby_truthiness_and_half_up_rounding(self):
        self.assertTrue(EVAL._ruby_truthy(""))
        self.assertTrue(EVAL._ruby_truthy(0))
        self.assertFalse(EVAL._ruby_truthy(None))
        self.assertEqual(EVAL._ruby_round(1 / 16), 0.063)

    def test_nonstandard_json_numbers_are_rejected(self):
        for constant in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(constant=constant):
                with self.assertRaises(EVAL.RunnerError):
                    EVAL.parse_envelope('{"result":"review","total_cost_usd":' + constant + '}', "")
                with self.assertRaises(json.JSONDecodeError):
                    EVAL.extract_json('{"verdicts":' + constant + '}')
        with self.assertRaises(ValueError):
            EVAL._json_generate({"cost": float("nan")})

    def test_nonfinite_numeric_options_are_rejected(self):
        for option in ("--max-cost-usd", "--per-run-budget-usd", "--fail-under"):
            for value in ("NaN", "Infinity", "-Infinity"):
                with self.subTest(option=option, value=value):
                    with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
                        EVAL.parse_options([f"{option}={value}"])
                    self.assertEqual(raised.exception.code, 2)

    def test_fixture_yaml_uses_restricted_loader(self):
        with tempfile.TemporaryDirectory(prefix="product-judgement-eval-yaml-") as directory:
            source = Path(directory) / "fixture.yml"
            source.write_text("first: &value safe\nsecond: *value\n", encoding="utf-8")
            with self.assertRaises(EVAL.yaml.YAMLError):
                EVAL.load_yaml(str(source))

    def test_provenance_hashes_preserve_line_endings(self):
        canonical = (Path(EVAL.ROOT) / "focal/SKILL.md").read_bytes()
        with tempfile.TemporaryDirectory(prefix="product-judgement-eval-provenance-") as directory:
            checkout = Path(directory) / "checkout"
            (checkout / "focal").mkdir(parents=True)
            (checkout / "focal/SKILL.md").write_bytes(canonical)
            installed = Path(directory) / "installed.md"
            installed_bytes = canonical.replace(b"\n", b"\r\n")
            installed.write_bytes(installed_bytes)
            with patch.object(EVAL, "ROOT", str(checkout)), patch.object(EVAL, "installed_skill_paths", return_value=[str(installed)]):
                plan = EVAL.build_provenance_plan("focal")
            self.assertEqual(plan["working_tree_sha256"], hashlib.sha256(canonical).hexdigest())
            self.assertEqual(plan["installed_copies"][0]["sha256"], hashlib.sha256(installed_bytes).hexdigest())
            self.assertFalse(plan["installed_copies"][0]["identical_to_working_tree"])
            self.assertEqual(plan["status"], "undecidable")

    def test_timeout_remains_bounded_when_detached_child_holds_pipes(self):
        with tempfile.TemporaryDirectory(prefix="product-judgement-eval-detached-") as directory:
            pid_path = Path(directory) / "child.pid"
            child = (
                "from pathlib import Path; import os, time; "
                f"Path({str(pid_path)!r}).write_text(str(os.getpid())); "
                "print('ready', flush=True); time.sleep(6)"
            )
            parent = (
                "import subprocess, sys, time; "
                "subprocess.Popen([sys.executable, '-c', sys.argv[1]], start_new_session=True); "
                "time.sleep(6)"
            )
            try:
                started = time.monotonic()
                stdout, _, _, state = EVAL.spawn_capture([sys.executable, "-c", parent, child], "", 0.25, directory)
                self.assertEqual(state, "timeout")
                self.assertLess(time.monotonic() - started, 4.8)
                self.assertIn("ready", stdout)
            finally:
                if pid_path.exists():
                    try:
                        os.killpg(int(pid_path.read_text()), signal.SIGKILL)
                    except ProcessLookupError:
                        pass

    def test_process_group_timeout_returns_without_waiting_for_child(self):
        with tempfile.TemporaryDirectory(prefix="product-judgement-eval-timeout-") as directory:
            directory_path = Path(directory)
            pid_path = directory_path / "child.pid"
            done_path = directory_path / "child.done"
            child = (
                "from pathlib import Path; import os, time; "
                f"Path({str(pid_path)!r}).write_text(str(os.getpid())); "
                "time.sleep(30); "
                f"Path({str(done_path)!r}).write_text('done')"
            )
            parent = (
                "import subprocess, sys, time; "
                "subprocess.Popen([sys.executable, '-c', sys.argv[1]]); "
                "time.sleep(30)"
            )
            started = time.monotonic()
            _stdout, _stderr, _status, state = EVAL.spawn_capture(
                [sys.executable, "-c", parent, child],
                "",
                0.25,
                str(directory_path),
            )
            elapsed = time.monotonic() - started
            self.assertEqual(state, "timeout")
            self.assertLess(elapsed, 3.0)
            time.sleep(0.1)
            self.assertFalse(done_path.exists())
            if pid_path.exists():
                child_pid = int(pid_path.read_text())
                try:
                    os.kill(child_pid, 0)
                except (ProcessLookupError, PermissionError):
                    pass
                else:
                    self.fail("timed-out child process survived its process-group kill")

    def test_argv_keeps_loader_and_tool_guards(self):
        opts = EVAL.default_options()
        candidate = EVAL.candidate_argv(opts)
        ablation = EVAL.ablation_argv(opts)
        judge = EVAL.judge_argv(opts, "/tmp/judge-system-prompt.txt")
        self.assertIn("--plugin-dir", candidate)
        self.assertIn("--add-dir", candidate)
        self.assertNotIn("--plugin-dir", ablation)
        self.assertEqual(judge[judge.index("--tools") + 1], "")
        self.assertEqual(judge[judge.index("--setting-sources") + 1], "")
        self.assertEqual(
            EVAL._sha256_text(EVAL._json_generate(EVAL.JUDGE_SCHEMA))[:8],
            "bd7f93fb",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
