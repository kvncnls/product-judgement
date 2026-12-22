# Flywheel Diagnose—the four-play audit

Find where a product loses value and name the one stage to fix first, or say that no leak is observed when the intended outcome is being met. First establish the intended cadence and success outcome: recurring products may need return and advocacy, while finite or infrequent services may succeed through completion, handoff, and exit. A full relationship diagnosis evaluates all four plays and reports `/16` only when all are supportable; a request explicitly limited to one stage scores that play only and reports no cross-play total. Use when the user asks to diagnose, audit, or review growth, retention, activation, conversion, churn, or a symptom like "nobody comes back."

Lead with what the person can or cannot do, the consequence for their task and
what should keep working. Treat a proposed mechanism as a hypothesis unless
the evidence establishes it. Count one cause once and add another finding only
when it survives the first repair.

For any added prompt, field, follow-up or referral, apply the [relationship
question](../SKILL.md#the-relationship-question). Evaluate it with the
existing asks. A useful result can be a better referral path than an early
referral request.

## Evidence and device coverage

<!-- BEGIN SHARED: confidence -->
Rate evidence for the specific claim separately from the direction of the finding or its severity.

| Evidence | What supports this claim? |
|---|---|
| Strong | Direct, relevant evidence covers the consequential conditions. A reproducible test can establish a dead end. Estimating prevalence needs representative observations. |
| Moderate | Relevant evidence covers part of the claim, with a named limitation such as one device or an incomplete sample. |
| Weak | An indirect signal, an untested explanation or an isolated account suggests a hypothesis. Name what would verify it. |
| Unknown | No applicable evidence. State the next check. |

Do not multiply a score by confidence. A recording can strongly establish what happened in that session while leaving its cause or conversion impact unknown. State the source and limits. Where evidence conflicts, report the conflict and what would resolve it.
<!-- END SHARED: confidence -->

<!-- BEGIN SHARED: devices -->
### Score each experience separately

- Establish supported devices, task, audience, version and coverage first. For a responsive product show **Desktop** and **Mobile** independently. Include **Tablet** or another environment when relevant. Respect a deliberately narrower scope. Distinguish outside scope from supported but untested. If the device is unknown, label the artifact **Unverified**. Score only what it establishes under that label and keep device-specific scores N/E. Never infer mobile behavior from desktop, or vice versa.
- For each environment record device class, viewport if known, input (keyboard, pointer, touch or assistive technology), relevant preferences (zoom or reduced motion), and evidence source (frame, code, emulation, physical device, observation or analytics). A viewport does not establish input. Emulation can establish layout at that size. It cannot establish physical reach, real keyboard behavior or actual assistive technology use without appropriate testing.
- Report the verdict, blocking condition and dimension scores with evidence strength first. Apply scoring rules, evidence gaps and ceilings independently per device. Put any eligible total last. Leave unsupported dimensions N/E. For a wholly untested supported device give one N/E row, the missing evidence and fastest check. No blended score, cross-device averaging, or imputation.
- Tag each finding **Desktop only**, **Mobile only**, **Shared**, **Unverified** or an explicit device set. Use “only” when comparable checks rule the issue out elsewhere in scope. Otherwise write e.g. **Desktop observed · Mobile unverified**. A shared finding needs evidence on each named device. List it once with separate consequences, confidence and severity where they differ. Preserve the Screen · Flow · State · Lifecycle locator. Name the affected input or preference even when other inputs work.
- Report strengths to preserve and observed pitfalls. A desktop–mobile gap is a difference, not a change over time. For comparable devices show the dimension gap and explain it. For revisions compare **before → after** within each device and flag gains, regressions and unchanged behavior. Require equivalent task, audience, rubric, state, input, evidence quality and coverage. Name changed conditions, omit invalid deltas and request a matching baseline. Never claim conversion lift from a score increase.
- A confirmed **P0** on any supported device or input blocks a positive release recommendation everywhere. **P1** still requires repair before release. If critical coverage is missing, report readiness as provisional unless already blocked. Never let a stronger result elsewhere override a blocker.
<!-- END SHARED: devices -->

<!-- BEGIN SHARED: reconciliation -->
### Scope and ownership

For each device, keep distinct tasks and roles separate when they change the outcome. Mark an unrelated review area `Outside scope` with the reason. An applicable judgment lacking evidence is `N/E—insufficient evidence`. Preserve targeted review rules. Under Product Judgement, an applicable reviewer that cannot be loaded is `N/E—Skill not installed`. None of these earns a score.

**Find defects before assigning scores.** Group symptoms by the smallest change that would fix them. Within this Skill, assign each defect to the one criterion that best describes what failed. Keep all observed effects in that finding. Before lowering another criterion, ask **if we fixed the first problem, what separate defect would remain?** Name that defect and its evidence in the second reason. Otherwise set that cause aside and judge the other criterion on the remaining observations. Never score the imagined repair.

Across Skills, each reviewer can score a distinct observed consequence of the same cause. Give the cause one repair and one primary owner. Drop advice that depends on a removed step.

Under Product Judgement, reuse the filtered role, goal and evidence. Report changes or conflicts in that account once. Keep the native assessments, strengths and supported effects for every relevant unit. Attach the role and device to the existing Screen · Flow · State · Lifecycle locator when they affect the finding. Return sibling issues to Product Judgement without starting another consultation.

Verify each handoff up to the last observed event. Distinguish a local message, service receipt, fulfillment and the recipient's use. Keep unverified effects in validation, without severity or score deductions.
<!-- END SHARED: reconciliation -->

## Input modes

- **A symptom** ("they sign up and never return")—compare possible explanations using [the diagnosis guide](diagnosis.md), scan all four plays and examine the best-supported one deeply.
- **A targeted stage** ("audit the upgrade moment")—run that play deeply. Mark the other rows `N/E—outside targeted scope`, and do not print a native total or common band. `N/E` means not evaluated, not zero.
- **Funnel data**—a drop-off locates a change in behavior. Establish whether it represents lost value and check at least one alternative cause. Use cohorts with a shared start point, and read distributions rather than averages.
- **An artifact** (a screenshot, a page, a flow, a product)—diagnose heuristically from the play's own checks. This is the common case and it is legitimate; label it as diagnosed rather than measured. If the artifact and supplied context expose no evidence for a play, use `N/E—insufficient evidence` rather than inventing lifecycle behavior.
- **A marketing page, guide or lesson**—start with the visitor's question. Check the accuracy, relevance, supporting evidence and limits of the answer. Look for understanding, application or an informed decision, including declining. A single page can cover the entire job. A silent exit alone leaves success unknown.
- **A finite or infrequent service**—judge completion, handoff, safe exit, and any explicitly intended later use. Do not treat absent return, frequency, conversion, engagement, or sharing as a defect unless the product's intended outcome requires it.

## Step 0—Frame, then find the leak

Before scoring, establish in one or two sentences each:

- **What does the first encounter communicate?** For each material entry path in scope, name what this person could do or learn, why it matters, the proof, the starting point and the cost. Compare that message with the actual offer and any unprompted explanation or first choice. If comprehension is untested, say what to ask. Keep reviewer inference distinct from observed understanding.
- **Whose situation should improve?** Describe the current alternative, the change sought and the difference in effort, cost or risk. Name the evidence of success for the beneficiary separately from any conversion for the business. If a material assumption could change the diagnosis, give the quickest check.
- **What is first value?** Name the event that changes the user's situation. If the team has not defined it, infer the strictest definition supported by the product evidence and label it as the audit's working definition—stage selection depends on it. Missing internal terminology does not cap a UX score by itself. If the evidence cannot establish a value-changing outcome, state the gap and use N/E for any play that depends on it. Score a weak outcome only when the observed product supports that finding.
- **What is the intended cadence and success outcome?** Record `finite`, `one-off`, `infrequent`, `recurring`, or `unknown`, then name the outcome that defines success for that cadence. A finite service may succeed by completing and exiting; do not invent a return, conversion, upgrade, share, or engagement target.
- **What are the stakes?** Low, medium, or high. In finance, health, children's products, employment, housing, education, identity, and safety, protective friction is a foundation and its removal is a defect, not an optimization.
- **Where is the loss?** Use the competing explanations in [the diagnosis guide](diagnosis.md). Distinguish a successful exit from lost value. Record the earliest supported loss separately from the first repair. If the evidence cannot establish a loss, state what to check. For conversion include the eligible group, unique outcome, window, baseline, downstream quality per starter and a guardrail. Distinguish a signal from causal evidence.
- **Which relationship and app states are covered?** Inventory evidence across arrival, consideration, activation before value, first value, completion/exit, and—only when the cadence calls for it—return, lapse, re-engagement, and advocacy. Mark consequential stages or states `not shown` rather than filling them in from assumption.
- **Measured or diagnosed?** State which. Findings from data and findings from reading an artifact carry different weight, and blending them silently is how a heuristic becomes a false certainty.
- **Is this request still warranted?** Apply the [relationship question](../SKILL.md#the-relationship-question) to all commitments, even when their history is unknown. Name the real user or product goal, the value that precedes it, the effort it adds, the right moment, what declining preserves and the quickest check. Keep any necessary protection even when it lowers completion.

## Locate every finding

Before scoring or suggesting a change, build a four-part implementation locator. Every issue, Fix this first recommendation, Next item, and handoff must carry the same locator:

1. **Screen**—the exact touchpoint, screen, message, or control.
2. **Flow**—the named journey or transition that carries the user to that touchpoint.
3. **State**—the rendered or system condition: first encounter, empty, loading, error, success, ask, retry, and so on.
4. **Lifecycle**—the relationship stage: arrival, consideration, activation before value, first value, completion/exit, return, lapse, re-engagement, or advocacy when applicable.

Use the narrowest defensible locator. `Report screen → result · report generation flow · success after processing · first value for a new signup` is actionable; `activation` is not. If any locator field is not evidenced, write `not shown` and name the metric or behavior that would confirm it in **Coverage** or **Basis**—do not invent behavior.

## Value and return evidence

Use the five distinctions in [the diagnosis guide](diagnosis.md) to trace one consequential promise to its use. State what is supported, contradicted or unknown and how to verify the weakest link. Group stages that coincide. A demo can establish fit, a successful job can deliver a result, and the recipient can still be unable to apply it. Look for use outside the product when relevant.

For recurring jobs, trace the next occasion and show what makes this product worth choosing again. Look for another useful result, whether from reliable repeated service or accumulated work. State what remains unverified. Separate fresh outcomes from recovery, repeated checks, forced activity and reminders. For finite jobs, trace completion, handoff and exit instead. For unknown cadence, give the check that would establish whether another occasion exists.

Keep this assessment **unscored**. Report design evidence separately from observed outcomes. Missing longitudinal data alone cannot lower a design score or prove retention. An observed barrier before first value can support an Activation finding. If delivery or use was never tested and no other evidence supports the downstream judgment, mark it N/E. In a targeted review, include only the links relevant to the requested play. Under Product Judgement, pass the findings through its evidence and coverage notes.

## Conversion assessment

For each device distinguish the intended user result and any business outcome. Where conversion applies, record the event, eligible starters, deduplication, observation window, denominator, baseline, meaningful downstream outcome and unintended consequences to monitor. Count qualified outcomes against the same eligible cohort. Keep consent, safe refusal, access, duplicate submissions and support burden in view. Without a conversion objective, use the user outcome and its verification method. A correct answer can be sufficient.

For activation, measure elapsed time from eligible start to first verified benefit alongside the share reaching it. For repeat use, measure time from first to second distinct benefit. Divide unique recipients achieving that second benefit within the chosen window by all eligible first-value recipients with full follow-up. Use a consistent person or team unit. Separate pending windows, deduplicate retries and disclose missing coverage. If renewed need is independently known, also report that subgroup's rate including eligible non-returners. Keep the original cohort visible. Report distributions or the measurement plan when times are unknown. See [Relationship](emotion.md) for a worked example.

Separate access to first value (Activation), recognizing and using it (Value Realization) and control after completion (Relationship). A submitted request can be counted even when delivery or usefulness is unknown. Report measured outcomes apart from UX scores. Never estimate rates from an interface. If measurement is absent, specify the event and follow-up needed. For cross-device journeys define attribution and link starts to completions only when supported. Avoid double counting and keep unlinked completions unknown.

Check whether desktop research continues on mobile or vice versa. Inspect mobile interruption, input burden and time to value against comparable desktop tasks. Name at least one rival explanation such as intent or acquisition source when interpreting an observed gap.

## The four gates

In a full diagnosis, evaluate all four plays even when only one appears to leak—a stage can be strong and still sit behind a broken one, and the reader needs to see that the fix is upstream. Score every play the available evidence supports. When the evidence cannot support a play's rubric, mark it `N/E—insufficient evidence`; never turn an absent lifecycle stage into either credit or failure. For a finite or infrequent service, completion, handoff, and safe exit can be the relevant downstream outcome; absent return is not a defect unless return is intended. In a targeted stage review, score only the selected play and mark the other three `N/E—outside targeted scope`.

### Gate 1—Trust *(the first push)*

- Can a newcomer identify a useful action or question this experience can answer from the actual entry state? Check how the promised outcome compares with the available capability and any evidence of comprehension.
- Can the user identify the next relationship commitment and its consequence? Local CTA competition is evidence only when it disrupts trust at this stage; Focal owns the screen-level hierarchy and action model.
- Is supporting evidence easy to find where the claim affects a decision, including on narrow screens?
- Do the entry points that carry real traffic preserve the promise that brought the user?
- Is consequence—cost, permission, reversibility—visible before the action that triggers it?

| Score | Criteria |
|-------|----------|
| 0 | Actively repels—misleading claims, hidden cost, or a first encounter that damages trust |
| 1 | Missing—no recognizable audience, outcome, or reason to continue |
| 2 | Functional—the category is clear but the outcome, evidence, or next step is not |
| 3 | Strong—relevant, comprehensible, supported, coherent, and safe |
| 4 | Exemplary—the first encounter establishes relevance, proof, and safe agency with unusual clarity for this context |

### Gate 2—Activation *(reaching first value)*

- Is first value identifiable as an outcome rather than setup? If the team has not named it, use the audit's evidence-backed working definition. A demonstrated path that ends at setup without delivering a value-changing outcome supports a score no higher than `2`; missing documentation or an unshown outcome supports an evidence check, not a cap.
- Walk the effort before first value and name its friction type. Use Compass to establish route mechanics; Flywheel scores whether that effort and uncertainty prevent the relationship from reaching value. Accidental and cognitive friction are waste; protective and productive friction are not.
- Does the person reach a useful result relative to their alternative? Check whether a sample, setup milestone or request is being mistaken for delivery. Is an avoidable commitment delaying value?
- Do empty states create a path to value, and do errors preserve the user's work?

| Score | Criteria |
|-------|----------|
| 0 | Protective friction removed, or a required step the user cannot satisfy |
| 1 | A setup wall—value is gated behind configuration the user has no context to complete |
| 2 | Reachable, but padded with accidental or cognitive friction, or the observed path ends at setup without a value-changing outcome |
| 3 | Lean path, purposeful steps, progress preserved, recovery designed |
| 4 | Exemplary—the fewest honest steps; safe inference and defaults do the work; protection intact and explained |

### Gate 3—Value Realization *(recognizing and using the result)*

- Can the intended recipient inspect, understand and use the result for the original task? What evidence shows actual benefit or a barrier to use? Distinguish an unusable output from a useful one that went unnoticed.
- Does feedback intensity match the magnitude of the win?
- Does every important workflow have a designed ending, or does it stop? For a finite or infrequent service, inspect completion, handoff, and safe exit instead of inventing repeat use.
- Does each ask land after the value it extends? Evaluate it with existing asks and the natural cadence. Does declining preserve value already earned, with any foregone benefit explicit and noncoercive? If a referral is proposed, is there a useful result or artifact to share rather than a request made after an early action?

| Score | Criteria |
|-------|----------|
| 0 | Claimed value is fabricated, or an ask uses hidden material consequence or coercion to extract action |
| 1 | Value is delivered silently, or a major barrier prevents inspection or use of the result |
| 2 | Feedback is generic, the ending leaves uncertainty or the result only partly supports the intended decision |
| 3 | The useful result is recognizable and actionable, with proportionate feedback. Related asks follow value and preserve it when declined |
| 4 | An unusually clear result helps the user verify or apply what changed. A finite service can earn this with a definitive receipt and clean exit. Any next ask is earned and optional. |

### Gate 4—Relationship *(continued value or a confident exit)*

- Is the intended relationship state named—confidence, control, momentum, mastery, belonging—and is there evidence it supports the product's stated success outcome? For recurring products, that may be return or preference; for finite services, it may be a confident completion and handoff.
- What need brings someone back, and how can they benefit again? Does the product preserve useful context or provide dependable utility for a new job? Check what a saved state actually enables. A restored workspace alone cannot establish a reason to return.
- If no return is intended, are completion, handoff and exit clear? Do not penalize healthy departure or require accumulation for an independent task.
- Does anything here rely on shame, urgency, streak pressure, or guilt?

| Score | Criteria |
|-------|----------|
| 0 | Emotion is weaponized—shame, false urgency, punitive streaks, guilt-based retention |
| 1 | A recurring journey repeatedly loses earned context, or a finite service leaves users unable to establish who is responsible after handoff. |
| 2 | Some control exists, but a material gap undermines return, completion, handoff or exit. |
| 3 | The next real need has a dependable path to further value, with relevant context preserved where useful. A finite job ends with a clear, controlled handoff and exit. |
| 4 | Evidence shows unusually effective repeat utility, continuity or control. A one-time service can earn this through independently verifiable completion, clear recourse and a safe exit with no return obligation. |

## What makes a finite service successful?

Judge only the intended lifecycle. A permit holder can leave with a durable receipt, independently check its validity and know exactly how to correct it. That can support exemplary Relationship even with zero repeat visits. The receipt alone cannot establish whether every applicant succeeded.

## Scoring rules

Every evaluated play uses the same integer anchors:

<!-- BEGIN SHARED: anchors -->
| Score | Canonical label | Shared meaning |
|---:|---|---|
| **0** | **Broken or harmful** | The dimension fails outright, blocks its core outcome, actively inverts the intended behavior, or creates material harm. |
| **1** | **Major failure** | The outcome may remain technically possible, but the dimension is seriously compromised, unreliable, or largely absent. Substantial correction is required. |
| **2** | **Partial or inconsistent** | The basic function exists, with a material weakness, missing decision, or inconsistency that prevents dependable quality. |
| **3** | **Strong** | Dependable, context-appropriate work with only minor gaps. This is the minimum for every criterion. |
| **4** | **Exemplary—above and beyond** | Fully realized and unusually effective for the relevant context, including realistic states and constraints. This is intentionally uncommon, not the normal target. |

Scores of 0–2 mean poor design for that criterion. A 3 requires observed strengths that meet the local standard. For a 4, show what exceeds ordinary strong execution under the same constraints. A single exceptional detail needs separate evidence to justify a 4 elsewhere. Repetition can strengthen confidence while quality stays at 3.
<!-- END SHARED: anchors -->

Judge each play as a whole under its local rubric. Apply only explicit prerequisites or caps. One material failure can determine the score. Avoid hidden sub-scores, checklist subtraction, averaging and half-points. Missing internal terminology and conventional craft carry no penalty.

**Locate the loss.** Judge Trust from the entry promise, proof and control. Judge Activation from the route to first value. An unusable required action can block Activation. It says nothing by itself about how the product introduces the offer. Leave Trust N/E when that evidence is missing, even if later steps are clear.

If a prompt blocks access to the result, record lost completions against that barrier once. For Value Realization look for what people can recognize and use in the result itself. For Relationship look for a distinct return benefit or a controlled finish and exit. A repeated obstacle is still one cause. An unusable result after clearing it is a second defect. Keep effects after an unobserved handoff open.

### Score rationale—required

<!-- BEGIN SHARED: evidence -->
**Before choosing a number**, ask what the evidence establishes for this criterion, role and state. Match the observation to the local rubric.

- **0–2** requires an observed defect assigned here. If another row already accounts for it, identify the separate failure that would survive its repair. A stop before a handoff cannot establish failed fulfillment.
- **3–4** requires a positive answer to **what did we observe that shows this works well?** Name the cue, behavior or result and how it meets the criterion. Silence about problems, a neighboring success or removing a duplicate deduction earns no credit.
- **N/E—insufficient evidence** applies when neither judgment is supported. Name the smallest check. An untested variant can stay in Coverage when the core judgment is supported.

Explain each score through **evidence → consequence → rubric anchor → recommended change, if any**.

- **0–2** — Name the smallest repair for the observed weakness. At 2, also explain what works.
- **3** — Name what to preserve. Suggest an optional change only if you can tie it to a concrete user benefit in the evidence. Otherwise write `None justified by the evidence` in the change field. A missing fourth point creates no issue, follow-up test or priority item.
- **4** — Explain the exceptional benefit and use `None—already exemplary`.

Keep unknowns out of defects, repairs and severity. With any required dimension N/E, omit the native total, average, band and weakest-dimension ceiling.
<!-- END SHARED: evidence -->

In a full diagnosis, Trust, Activation, Value Realization and Relationship add up to a maximum of 16. A targeted review scores only the selected play /4. Mark the other three rows `N/E—outside targeted scope` and omit the Total row.

<!-- BEGIN SHARED: bands -->
Freeze the evidence-backed integers first. For each complete scorecard run `python3 scripts/score_band.py <reviewer> <scores...>` from the Skill folder, using the lowercase specialist name and native order. Product Judgement runs it separately for each specialist and device. For a consequential Focal comprehension failure add `--comprehension-failed`. Use the returned band verbatim. Sum the scores and divide by the number of criteria for the average. Recalculate after any change. Incomplete or single-play reviews omit all three.

If execution or the script is unavailable, including in a Markdown bundle, stop at the **first matching** row. Use the exact average and round only its display to one decimal.

| Band | Rule |
|---|---|
| **Broken** | Any score is 0 or the average is at most 1.5. |
| **Significant rework** | Any score is 1 or 2. |
| **Solid** | Every score is at least 3 and the average is below 3.5. |
| **Excellent** | Every score is at least 3 and the average is at least 3.5. |

Check Broken first even without a zero. Totals of at most 4/12 or 6/16 qualify. A consequential comprehension failure caps Focal at Solid. Report only the final band.
<!-- END SHARED: bands -->

- If more than one independent failure sits in a play, score the *worst* one, then list the others as separate issues.

- **A dark pattern is a critical blocker regardless of total.** Hiding cost, permission, risk, or reversibility to increase action; weaponizing emotion; or removing informed choice must be tagged P0 and named in **Blocker**. Do not mechanically force an unrelated play to 0; score the play using its rubric.
- **Sequence repairs by severity.** P0 overrides other investment. Where evidence gaps affect sequencing, call the order provisional and name the check. Report the earliest evidenced loss even when a later, more serious issue gets repaired first.

A score measures the quality of one play. Assign severity independently from consequence, reach and recovery. Every P0 is a blocker. A score of 0 alone does not establish P0.

## Issue severity

<!-- BEGIN SHARED: severity -->
| Priority | Meaning |
|----------|---------|
| **P0 — Critical** | Blocks the core outcome, traps people, destroys work or state, risks material harm, conceals a material cost, consequence, permission or risk, removes informed choice or uses coercion. Block release. |
| **P1 — Major** | Materially undermines comprehension, completion, orientation, trust, value or return for an affected group. Fix before release. |
| **P2 — Moderate** | Causes real but limited friction or confusion with a workable recovery and no material loss. Fix in the next planned pass. |
| **P3 — Minor** | Low-impact craft, consistency or polish. Fix when time permits. |

Check P0 first. For P1 versus P2, name the observed consequence and what recovery actually achieved. Repeated withdrawals from a key action because its consequences are unclear warrant P1 even if an alternative exists. Extra steps people reliably clear to finish safely with their result intact warrant P2. Escalate when the steps materially obstruct the outcome. Frequency alone cannot decide. State the observed reach without extrapolating. Keep untested paths unassessed. Reserve “no issue” for assessed paths.
<!-- END SHARED: severity -->

**Ordering.** Use the same priority for Issues and Fix this first. Compare severity first, then consequence, reach, recoverability and confidence. Honor dependencies and prefer smaller reversible changes when benefits are comparable. Stage order breaks remaining ties.

## Output format

Include the scoring line once before the first numeric score. Omit it if all criteria are unevaluated. Explain the result briefly in the scorecard itself.

Start with the highest-impact outcome and release implications across supported paths. Repeat the verdict, environment and scorecard for each evaluated device. A compact side-by-side table is fine when it preserves independent rationales and coverage. Give supported but wholly untested devices one N/E row and a specific next check. Consolidate shared issues and next actions once with their device tags.

For each scored dimension state its evidence strength. Unknown or insufficient evidence for the core claim requires N/E. Only a complete in-scope scorecard earns the secondary Total row. Never put the total in the headline. Include a comparison only where the evidence allows one. Keep recommendations grounded in observed issues and omit unneeded example lines.

```
**Verdict:** <the leaking stage | No leak observed | undetermined pending evidence> · <the one biggest loss, "no evidenced loss," or evidence gap, one phrase>
**Environment:** <device and viewport · input · preferences · source and limitations>

**Product:** <what it is, for whom> · first value: <the event, or "undefined"> · cadence: <finite | one-off | infrequent | recurring | unknown> · success outcome: <the outcome that defines success for that cadence> · stakes: <low | medium | high>
**Scope:** <full relationship diagnosis | targeted stage: Trust | Activation | Value Realization | Relationship>
**Screen:** <exact touchpoint(s) or `not shown`>
**Flow:** <named journey or transition(s) or `not shown`>
**State:** <exact rendered or system state(s) reviewed>
**Lifecycle:** <exact relationship stage(s) reviewed>
**Coverage:** <relationship stages and app states actually reviewed> · gaps: <material stages or states not shown or measured, or "none">
**Basis:** <observed from a screenshot or artifact | inferred from code | tested in a prototype or live product | walked from a description | measured from product data> · confirm with: <rival explanation and distinguishing check, plus the conversion definition and guardrail when relevant>
**Blocker:** <affected device and path, none observed or unverified>

## Value and return (unscored)
- First encounter: <what someone can do or learn, why, proof, starting point and cost vs observed understanding or the quickest check>
- Benefit: <user's goal, alternative and tradeoff. Trace promised, demonstrated, delivered, perceived and realized value with evidence or gaps>
- Return or exit: <what carries forward, next need, reason to return and second benefit, or completion and controlled exit. State what is known>

## Conversion assessment
- User outcome · business outcome and conversion event if applicable · attribution
- Eligible cohort · time to first value · window · baseline · qualified result per starter
- When recurring: <time to second value, repeat value numerator and denominator, renewed-need comparison where known, or the measurement plan>
- Evidence and gaps · competing explanation · negative consequence to monitor · reversal condition

## Scorecard

**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

| Play | Quality | Evidence strength | Why this score | Recommended change, if any |
|---|---:|---|---|---|
| Trust | <_/4 or N/E with reason> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <supported change, no change justified, already exemplary or N/E with reason> |
| Activation | <_/4 or N/E with reason> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <supported change, no change justified, already exemplary or N/E with reason> |
| Value Realization | <_/4 or N/E with reason> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <supported change, no change justified, already exemplary or N/E with reason> |
| Relationship | <_/4 or N/E with reason> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <supported change, no change justified, already exemplary or N/E with reason> |
| **Total** | **<_/16 · _._/4>** | — | **<final band and exact sum>** | <deciding criterion or ceiling in one short phrase> |

**Comparison:** <strength to preserve · device-specific cost or gap · comparable before → after by device with reason, or validation needed>

## Issues (most severe first)
- **[P0 · Trust · <device scope> · <evidence strength>]** **At:** screen: <exact touchpoint> · flow: <named flow or transition> · state: <exact app state> · lifecycle: <exact relationship stage>. <Name>—<observation>. <what it costs>. **Fix:** <fix>.
- **[P1 · Activation · <device scope> · <evidence strength>]** **At:** screen: <exact touchpoint> · flow: <named flow or transition> · state: <exact app state> · lifecycle: <exact relationship stage>. <Name>—<observation>. <what it costs>. **Fix:** <fix>.

## Fix this first
**At:** screen: <exact touchpoint or `not applicable`> · flow: <named flow or transition or `not applicable`> · state: <exact app state or `not applicable`> · lifecycle: <exact relationship stage or `not applicable`>
<the highest-priority repair and why, identifying any earlier supported loss separately | `None—no leak observed.`>

## Next
- **Now**: **At:** screen: <exact touchpoint> · flow: <named flow or transition> · state: <exact app state> · lifecycle: <exact relationship stage> · <the change at the leaking stage>
- **After it moves**: **At:** screen: <exact touchpoint> · flow: <named flow or transition> · state: <exact app state> · lifecycle: <exact relationship stage> · <what becomes worth doing once that stage holds>
- **Hand off**: **At:** screen: <exact touchpoint or `not shown`> · flow: <named flow or transition or `not shown`> · state: <exact app state or `not shown`> · lifecycle: <exact relationship stage or `not shown`> · <isolated screen structure → Focal; isolated multi-screen path → Compass; isolated expressive moment treatment → Soul; one cross-owner decision → Product Judgement; "None" if all of it is Flywheel's>
```

Filling it:
- **Value and return**—use brief evidence statements per device. Omit out-of-scope lines in a targeted pass. Do not turn a demonstrated capability into a claim about comprehension, application or repeat behavior. Assess any supported issue under its own play. The trace adds no score, deduction or ceiling.
- **Coverage**—name only relationship stages and app states the evidence actually exposes. Use `gaps` for consequential stages such as first value, completion/exit, return, lapse, or re-engagement that were not shown or measured.
- **Scope and total**—use `/16` only when all four required plays have supported scores. In a full diagnosis, an unsupported play is `N/E—insufficient evidence`; in a targeted stage review, the three out-of-scope rows are `N/E—outside targeted scope`. Neither kind of `N/E` is `0`, and either prevents a total, average, band, or weakest-play ceiling.
- **Issues and suggestions**—repeat the issue line once per cause, and give every issue, Fix this first recommendation, Next item, and handoff a complete **Screen · Flow · State · Lifecycle** locator. Lead with the user consequence, keep the mechanism as a supported finding or labeled hypothesis and do not add a second issue for the same repair. Keep the `At` locator precise enough to identify the exact touchpoint and cohort moment that must change. `<observation>` may run two or three sentences when being specific and quantitative; the rest stay tight. If nothing ranks above P3, write "None above P3." under the Issues header and keep the header.
- **Fix this first**—one stage, never a list. If no supported loss is observed, write `None—no leak observed.` Omit unsupported Next items. Request a check only for a material uncertainty.
- **Basis**—never claim measurement you do not have. Use the controlled basis vocabulary in the template, and name the fastest confirming metric or behavior.
