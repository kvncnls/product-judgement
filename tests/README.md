# Behavioral contracts

[`behavioral-contracts.yml`](./behavioral-contracts.yml) contains representative prompts and evidence conditions that guard the collection’s decision boundaries. Each fixture states behavior an agent should produce and behavior it must reject.

Use separate checks for source integrity, behavior and score calibration. [`scripts/verify.py`](../scripts/verify.py) guards **text**: frontmatter, links, the cross-file identity of the shared audit contract, the plugin manifests, and exact bundle synchronization. It is free, runs on every push, and catches deletion and drift. [`scripts/eval.py`](../scripts/eval.py) guards **behavior**: it runs each fixture against a model and grades the result. It costs real tokens, so it is opt-in and never runs in CI. [`scripts/calibrate_scores.py`](../scripts/calibrate_scores.py) compares recorded ratings against the reference cases below without calling a model.

## Score calibration

Rubric 1.3.0 requires 3/4 on every scored criterion. A 2/4 now caps a complete scorecard at Significant rework, even if the average is 3/4 or higher. Recalculate earlier bands from the component scores before comparing runs. Partial reviews and single-play Flywheel scores still omit the total and band.

[Five reference cases](score-calibration.yml) exercise the four scored skills. Their proposed ratings are examples for review. A human reviewer should first assess the prompts without the proposed answers, reconcile the differences with the rationale and record their name, date and rubric revision in `human_review` only after accepting or correcting all cases. Leave it null until then. Reset it when a case, criterion or interpretation changes.

Run these checks from the repository root. They make no model calls.

```sh
uv run scripts/test_calibration.py
uv run scripts/calibrate_scores.py > review.json
```

For each tool or model being compared, provide only the blank JSON and the corresponding installed skills in a fresh context. Ask for a formal review of each task. Keep the full reasoning for human comparison. Copy each final dimension score into the indicated order in a separate copy of the JSON. Record the tool and model version. Keep the task, device set and rubric unchanged. Use JSON null for N/E scores, omitted bands and unassessed severity. Use "none" for no observed issue after review. For the main finding on each device record the evidence strength and highest supported severity. Keep unverified platforms Unknown.

```sh
uv run scripts/calibrate_scores.py review-a.json review-b.json
```

The report lists discrepancies separately per run, case, device and field. Exit 0 means agreement with the current anchors, 1 indicates differences and 2 indicates invalid inputs. A disagreement is a review prompt. Inspect cause, scope and remediation even when the numbers agree. Run several fresh sessions to check variability. Reassess the same evidence under a changed rubric before comparing versions. Never treat a change in test coverage as a product improvement.

## Running the fixtures

Complete the [maintainer setup](../CONTRIBUTING.md#setup) first.

```bash
uv run scripts/eval.py --dry-run
```

`--dry-run` renders every candidate prompt, resolves every argv, checks the excerpt verifier, verifies the namespaced invocation and ablation body, and checks that expected/reject text is withheld. It spends nothing. Run it first, every time. A real pass adds the baseline arm:

```bash
uv run scripts/eval.py --ablation --repeat 3
```

`--ablation` is the option that decides whether the suite means anything. It runs each fixture a second time with the Skills unloaded; a fixture that passes in both arms is reported **NO SIGNAL**, because it is measuring the base model rather than these instructions. Use `--id` for a bounded representative run before attempting a larger sample.

`scripts/eval.py --help` lists the rest. The unit of measurement is `(fixture, assertion)` and the number is always `k/N` — the runner is non-deterministic, with no temperature or seed available, so a per-fixture boolean is a number the harness cannot honestly produce.

Exit codes separate what was learned from what was not: `0` green, `1` a behavioral regression, `2` a harness or runner error (auth, timeout, budget — meaning nothing was learned), `3` no fixture matched the filters, `4` a fixture-quality failure only, such as NO SIGNAL or a judge-control leak.

## Testing the collection together

[Integration cases](integration.yml) use the original user turn without a mode prefix or a rule forbidding questions. This lets Shape choose between an audit, quick advice and a focused question. The initial “Review this design $shape” case includes a selected desktop design, a local handler and a project requirement. It tests whether the answer distinguishes a visible promise, a simulated request and actual fulfillment.

```bash
uv run scripts/eval.py --integration-file tests/integration.yml --dry-run
uv run scripts/eval.py --integration-file tests/integration.yml --id bare-design --dry-run --verbose
```

Most cases run twice with the same prompt and evidence. One temporary project has all six skill folders and the other has only the complete Markdown bundle for guidance. Compare their conclusions against the same assertions. The `repeat-checkout` and `missing-soul` cases use identical checkout evidence. The latter stages five folders and omits Soul entirely. Check that the absent reviewer changes coverage without erasing the other assessments.

Each case has an `id`, a verbatim `prompt`, and judge-only `expected` and `reject` lists. Use `window` for the supplied project context and `project` for a mapping of relative file paths to text. Use `omit_skills: [soul]` to exercise a partial folder installation without the combined bundle. Put no grading hints in the supplied files or context. Use fictional examples and inert test data. The staged project may be sent to the model during a live evaluation.

Look for decisions that change with the evidence. Cases cover stale research, a consequential question only the requester can answer, a disputed investment, scope on informational and interactive pages, a discarded signup fix, separate roles and devices, safe handoffs, results after a pilot, a targeted Activation score through Shape and a direct Focal consultation. A correct report can describe the observed interface and its implementation. Verifying file-read order or actual delegation requires an execution trace.

The runner uses safe mode and points to the staged instructions in each project. This tests how the supplied skills work together. The standard fixtures exercise plugin loading and ablation separately. The dry run and offline tests check setup and isolation. They cannot determine how a model will answer. For a live run, remove `--dry-run` only after reviewing the case selection, runner and budget.

## What these fixtures do not cover

Read this before treating a green run as coverage.

- **These scenarios cover selected decisions.** Cases include a mistaken premise, costly retries, qualified conversions, restrained feedback, an unchanged flow and competing designs. A challenge case tests the first question only. The harness cannot tell whether later questions adapt to an answer. No prompt check measures an actual lift in conversion or usability.
- **The standard fixture mode supplies the skill.** `--invoke slash` hands the model the Skill. In production a Skill fires, or fails to, off its `description`. `--invoke auto` tests that, at higher variance and cost.
- **`--repeat 3` is underpowered.** A regression that fails 20% of the time reads as PASS about half the time at N=3. It catches gross regressions and is blind to drift.
- **The judge is a model, and its agreement with a human is unmeasured.** Excerpt verification catches fabricated quotes, not misreading. `--calibrate` grades hand-labeled transcripts in `tests/judge-calibration/` when that directory exists.
- **One CLI at a time.** The integration suite can give the runner `bundles/all.md` as its only collection reference. Other hosts may retrieve different portions of an uploaded document. Compare actual outputs in each target environment before claiming parity.
- **Usefulness is only a model-judged proxy.** Several assertions now require a situated locator, concrete evidence-to-consequence fix, preserved context or protection, and a named tradeoff. Those checks reject generic slogans, but they do not establish human usefulness, craft quality, or that a real team would act on the recommendation.
- **Being opt-in means it will rarely run, and its existence is not coverage.** Record the last real run below and let it visibly go stale.

## Last full run

No complete CLI ablation has finished. A bounded attempt on 2026-09-05 UTC stopped during provenance preflight because the local Claude OAuth session had expired. It produced no behavioral grades. A separate fresh-agent comparison and its limits are recorded in [the remediation validation note](validation-2026-09-05.md); it is not a completed CLI suite or human calibration.

## What the fixtures concentrate on

- Signal decision briefs, biased demand evidence, competing investments, scoped AI experiments, optional Design Lab comparisons and reassessment after fair or inconclusive tests.
- contextual Focal density instead of a hard item quota, including an expert row with more than eight needed facts;
- Focal reviews with uncertain user goals, missing capabilities, changes in role or state, misleading selection scope and verified keyboard blockers, plus an invoice build with unconfirmed dependencies.
- finite and open-ended Compass journeys, named stages without a numeric counter, user-chosen task order, final submit, and conditional sensitive resume;
- Compass cases covering uncertain goals, route predictions, unavailable paths, external handoffs, deliberate exits and different starting points.
- platform-appropriate retreat behavior and evidence-bounded missing states;
- targeted versus full Flywheel scoring;
- Soul restraint, Readiness, early and late opportunities, a 25-step submission, first impressions, private wins, repeat utility and unscored creative exploration.
- success and clean exit for an infrequent finite service without manufactured retention;
- applicable completion, partial-failure, permission, and interruption/recovery states in representative builds for Focal, Compass, Flywheel, and Soul;
- candidate prompt isolation: the mode and evidence reach the candidate, while grading assertions stay with the judge;
- the orchestrated pass: each local Skill suppressing its own locked template while preserving its scores;
- Shape cross-scale routing and deduplication, a missing sibling Skill, and skipping the local calibration reads;
- Shape reviews that start with the visible design, check the implementation, distinguish missing behavior evidence from an open product premise, select reviewers, revise earlier fixes and check outcomes after a change.
- the intentionally uncommon `4/4` threshold.
