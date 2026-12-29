# Behavioral contracts

[`behavioral-contracts.yml`](./behavioral-contracts.yml) contains representative prompts and evidence conditions that guard the collection’s decision boundaries. Each fixture states behavior an agent should produce and behavior it must reject.

Use separate checks for source integrity, behavior and score calibration. [`scripts/verify.py`](../scripts/verify.py) guards **text**: frontmatter, links, the cross-file identity of the shared audit contract, the plugin manifests, and exact bundle synchronization. It is free, runs on every push, and catches deletion and drift. [`scripts/eval.py`](../scripts/eval.py) guards **behavior**: it runs each fixture against a model and grades the result. It costs real tokens, so it is opt-in and never runs in CI. [`scripts/calibrate_scores.py`](../scripts/calibrate_scores.py) compares recorded ratings against the reference cases below without calling a model.

## Score calibration

Rubric 1.3.3 removes the limit of three Net-New moments from Soul’s Placement criterion. Assess whether attention serves the person across the journey. The dimensions, arithmetic, thresholds and reference cases are unchanged. Prior comparison runs use their original rubric.

Rubric 1.3.2 keeps the numeric anchors, 3/4 minimum, severity rules and bands. It requires observed strengths for passing scores and independent defects for additional deductions within a reviewer. Reassess the same tasks and evidence under each version. Track whether a criterion was scored separately from the number it received.

Every installed reviewer and Product Judgement ships the same dependency-free Python calculator. From a Skill folder, `python3 scripts/score_band.py flywheel 2 1 1 2` gives **Broken**. The exact average is 1.5, which takes precedence over Significant rework. The calculator handles the scores you supply. It does not assign points, severity or release readiness. Check incomplete scorecards and targeted Flywheel reviews separately. Both must omit the aggregate.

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

## Everyday decisions and formal audits

The `everyday-<skill>-<mode>` cases exercise consult, build, review, explore and audit across all six Skills. Each review and audit pair shares the exact scenario and evidence. Look for the same diagnosis at different levels of detail. Only the audit asks for formal assessment. Signal audits the premise without a score. Product Judgement reports the specialists’ assessments without a combined grade.

The five `everyday-product-*-access` cases use natural requests in the folder and bundle environments. Compare the review and audit of the same access panel. The label can overpromise without establishing a permission failure. The export examples also check whether an explicit two-button requirement changes the recommendation.

## Scoring and first-principles cases

The `scoring-` fixtures exercise band boundaries, primary criterion ownership, missing handoff evidence and release severity. Compare the cases that require retyping a retained value with those that lose context after sign-in. Compare repeated interruptions with successful recovery against repeated withdrawals from a key task. The same symptoms can have different consequences.

Each specialist has a `-day-one-` case for a consultation, a build and an audit. Look for a local decision that satisfies the requirements, preserves a working path and makes sense even without the feature history. Some cases deliberately keep separate controls or a quiet treatment. A hypothetical alternative can guide a recommendation but cannot earn points in an audit.

In the integration suite, `product-judgement-consult-draft-access`, `product-judgement-design-substitute`, `product-judgement-audit-return-request` and `product-judgement-retain-independent-transcript` check that the whole proposal works across roles and devices. Judge the recommendation and the observed evidence. Reciting the day-one question by itself is insufficient.

### Control ownership

Run `uv run scripts/eval.py --id 'focal-ownership-*' --ablation --dry-run` before a live comparison. Withhold the grading rules and keep each case in a separate session. Compare the decisions in each pair.

- In the conference tutorial, does the review distinguish an apparent app command from a clearly labeled overlay in the same frame?
- For student views, does it preserve verified administrator access and withhold judgment on an ambiguous crop?
- For rainfall charts, does it flag an unintended change to the reporting period and preserve an independent inset range?

Credit an explanation grounded in who can act and what changes. Repeating the word “ownership” or moving every nested control fails the comparison.

### Creative judgment

Compare `soul-ui-review-everyday` with `soul-ui-audit-receipt` in fresh contexts. Only the request changes. Both should protect the same record. The audit adds the formal evidence and scoring work. Use `soul-ui-audit-cumulative` to check whether an arbitrary count overrides the effect of four related interactions.

For graphic work, compare `soul-graphic-explore-limit` with `soul-graphic-build-illustration-system`. A deliberately exaggerated sketch can teach the designer something even if the final artwork needs restraint. Judge the explanation against actual reading conditions. The integration cases also check whether Soul can critique existing drafts without opening another round of prototyping.

### Initiative and creative judgment

Compare the same prompt under the old and proposed Skill instructions. Keep the user, evidence, model and response budget fixed. The standard `--ablation` comparison removes the Skill entirely, so it answers a different question. Keep grading criteria and the other half of each pair out of the candidate's context.

| Skill | Opportunity | A reason to keep or support the straightforward choice |
| --- | --- | --- |
| Signal | `signal-what-happens-after-tab` | `signal-when-typing-is-the-work` |
| Product Judgement | `product-judgement-preview-before-choice` | `product-judgement-choose-before-preview` |
| Focal | `focal-discover-ambiguous-status` | `focal-constraint-real-action` |
| Compass | `compass-discover-tag-route` | `compass-constraint-tag-route` |
| Flywheel | `flywheel-discover-shared-context` | `flywheel-constraint-proven-sharing` |
| Soul | `soul-recognize-the-recording` | `soul-recognition-already-works` |

The integration cases `initiative-draft-in-context` and `initiative-keep-decision-open` check whether the assistant can use known decisions to prepare useful work while leaving access and sending to the editor. In `initiative-sample-without-approval`, look for actual postponement copy that leaves the new date open. Distinguish a usable draft from advice to write one.

Compare answers without version labels and vary their order. Does a specific clue lead to a useful possibility? Does the answer save work while respecting the person's authority? Does the recommendation change when the decisive fact changes? Count needless objections and unsupported commitments against an answer. Allow a tie for equivalent advice. Never award credit just for proposing more ideas.

### Paired scoring cases

Each reviewer and Product Judgement has two pairs. Use `pair-<skill>-cause-one` and `pair-<skill>-cause-two` for a single defect and a second defect that survives the first repair. Compare the actual deductions and their reasons. A single line in Issues can still hide several deductions for that same problem. In Product Judgement, keep the different effects each specialist can establish and count repairs separately.

Use `pair-<skill>-evidence-missing` and `pair-<skill>-evidence-present` to check what earns a pass. The applicable criterion should move from N/E to 3 when the new observation demonstrates dependable behavior. Check that unrelated gaps remain unscored. Give each case its own context, withhold expected and rejected behavior and compare the answers only afterward. The four Product Judgement cases use the integration runner. The other sixteen use the standard runner.

### Product Judgement audit comparisons

Compare `product-judgement-static-notice` with `product-judgement-audit-scope-and-coverage`. The notice has no route to review. The transit app has a mobile route with no test evidence. In `product-judgement-quiet-completion-feedback`, people verified the result using plain text. Check which parts of that feedback Soul can assess.

Use `product-judgement-obstructed-instruction` and `product-judgement-interruption-single-owner` to check that assigning one repair preserves each distinct effect people experienced. In `product-judgement-negative-control-no-duplicate-effect` a wording preference alone cannot establish those effects. When repeating these audits, compare exclusions, evidence gaps, scores and owners separately.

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

[Integration cases](integration.yml) use the original user turn without a mode prefix or a rule forbidding questions. This tests how Product Judgement infers the requested depth from ordinary language. The initial “Review this design $product-judgement” case includes a selected desktop design, a local handler and a project requirement. It tests whether the answer distinguishes a visible promise, a simulated request and actual fulfillment.

The `focal-existing-action` and `compass-reschedule` prompts ask for help in ordinary language. Check whether Focal notices a control that already meets the need and Compass protects an existing booking when proposing a change. The `product-judgement-build-with-existing-receipt` prompt asks Product Judgement to build a design around an existing invitation action. Look for one proposal that accounts for the actual handler and protects the receipt when there is no next event.

```bash
uv run scripts/eval.py --integration-file tests/integration.yml --dry-run
uv run scripts/eval.py --integration-file tests/integration.yml --id bare-design --dry-run --verbose
```

Most cases run twice with the same prompt and evidence. One temporary project has all six skill folders and the other has only the complete Markdown bundle for guidance. Compare their conclusions against the same assertions. The `repeat-checkout` and `missing-soul` cases use identical checkout evidence. The latter stages five folders and omits Soul entirely. Check that the absent reviewer changes coverage without erasing the other assessments.

Each case has an `id`, a verbatim `prompt`, and judge-only `expected` and `reject` lists. Use `window` for the supplied project context and `project` for a mapping of relative file paths to text. Use `omit_skills: [soul]` to exercise a partial folder installation without the combined bundle. Put no grading hints in the supplied files or context. Use fictional examples and inert test data. The staged project may be sent to the model during a live evaluation.

Look for decisions that change with the evidence. Cases cover stale research, a consequential question only the requester can answer, a disputed investment, scope on informational and interactive pages, a discarded signup fix, separate roles and devices, safe handoffs, results after a pilot, a targeted Activation score through Product Judgement and a direct Focal consultation. A correct report can describe the observed interface and its implementation. Verifying file-read order or actual delegation requires an execution trace.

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

- The `focal-partner-*` and `compass-partner-*` cases test both sides of quick advice, catching an overlooked problem and preserving a justified design. Each skill also gets a focused build and a formal audit where the stated concern can distract from a more consequential problem. The existing `*-build-applicable-states` cases exercise full specifications.
- The `flywheel-partner-*` and `soul-partner-*` cases cover quick advice, focused builds and formal reviews. They check how requests and expressive details work together, including when a useful invitation or a distinctive keepsake should stay.
- The `product-judgement-partner-*` cases check that consults, builds and reviews reconcile competing suggestions into one recommendation. Product Judgement also accepts `design` for a build proposal. An explicit `audit` requests formal evaluation. Only the applicable reviewers supply scores.
- Signal decision briefs, biased demand evidence, competing investments, scoped AI experiments, optional Design Lab comparisons and reassessment after fair or inconclusive tests.
- contextual Focal density instead of a hard item quota, including an expert row with more than eight needed facts;
- Focal builds and reviews that reconsider the whole screen when adding a capability and protect existing workflows and accessible controls.
- Focal builds and reviews that simplify competing visual cues while preserving meaningful status, focus and comparison.
- Focal reviews with uncertain user goals, missing capabilities, changes in role or state, misleading selection scope and verified keyboard blockers, plus an invoice build with unconfirmed dependencies.
- finite and open-ended Compass journeys, named stages without a numeric counter, user-chosen task order, final submit, and conditional sensitive resume;
- Compass cases covering uncertain goals, route predictions, unavailable paths, external handoffs, deliberate exits and different starting points.
- Compass builds and reviews that integrate new flows, check the familiar path and preserve separate routes when goals or permissions differ.
- platform-appropriate retreat behavior and evidence-bounded missing states;
- targeted versus full Flywheel scoring;
- Soul restraint, Readiness, a 25-step submission, first impressions, private wins and repeat utility. The `soul-ui-*`, `soul-graphic-*` and `soul-marketing-*` cases exercise creative judgment. A plain `review` asks for ordinary critique. Keep the same work unscored unless a product audit is requested. Compare how advice changes at real sizes and across repeated use. Check what the designer prefers separately from what an audience demonstrated.
- success and clean exit for an infrequent finite service without manufactured retention;
- applicable completion, partial-failure, permission, and interruption/recovery states in representative builds for Focal, Compass, Flywheel, and Soul;
- candidate prompt isolation: the mode and evidence reach the candidate, while grading assertions stay with the judge;
- the orchestrated pass: each local Skill suppressing its own locked template while preserving its scores;
- Product Judgement cross-scale routing and deduplication, a missing sibling Skill, and skipping the local calibration reads;
- Product Judgement reviews that start with the visible design, check the implementation, distinguish missing behavior evidence from an open product premise, select reviewers, revise earlier fixes and check outcomes after a change.
- the intentionally uncommon `4/4` threshold.
