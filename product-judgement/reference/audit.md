# Holistic audit

Product Judgement is unscored. Consider the four UX reviewers in order against one shared understanding of the task and evidence. Signal is optional and unscored. Keep product assumptions separate from observed UX issues.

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

## Frame the evidence

Follow [Understand before judging](../SKILL.md) before calling any reviewer. For an explicit audit, capture what the visible entry suggests first. Check relevant implementation and context next. Only then decide if Signal or a question is warranted. With limited evidence, report what could be assessed and where the interpretation might change. Do not wait for a brief.

**Before the specialist reviews**, trace what people actually encounter, including what covers the screen, delays a result or requires dismissal. Preserve that sequence for every reviewer. Separately ask where each need would fit if all requirements were known on day one. Use that hypothesis to challenge the structure even without feature history. Only the observed experience earns scores.

Separate each role’s goal, first benefit, observable success and constraints. In an invitation flow, the sender can finish inviting while the recipient still lacks access. Track the transfer, owner of the next step and last verified event separately. Establish cadence only where it matters. Explain any conflict between the design, implementation and observed behavior. Preserve the plausible alternative that most changes the review.

Match the source to the claim. Rendered UI shows hierarchy and visible states. Code exposes routes, validation and state logic. Interaction tests establish behavior in the tested environment. Product data and user research inform outcomes. Separate **observed, inferred, walked, tested and measured** claims. Record where a prototype, stub or simulated service stops. A local confirmation proves that the message appeared. To say a request was received or fulfilled, verify the corresponding handoff or result.

For example, a prototype says “Request sent” after writing a local flag. Report “simulates a request” throughout, including the headline. Approval is a constraint. If the screen promises immediate fulfillment, Focal owns that misleading promise. Check for a separate supported effect before changing another reviewer's score. The same wording alone cannot establish a tone problem for Soul, a failed handoff for Compass or lost value for Flywheel. Receipt, recovery and duplicate prevention remain validation questions until observed.

Map relevant screens, entries, branches, lifecycle stages and moments. Reassess the immediate goal when someone changes course, role or permissions. Include consequential failures, interruption and re-entry. Follow each material branch to the last verified result, pending handoff or deliberate exit. An informed decline may complete the job. An unexplained departure stays unknown. Mark missing evidence `not shown` and name the fastest check. Keep it out of defects and implementation recommendations.

Use the narrowest defensible **Screen · Flow · State · Lifecycle** locator for findings, priorities, and handoffs. State means the rendered/system condition; lifecycle means when it occurs in use. A missing field stays `not shown`.

## Run the local passes

**Applicability.** For each task and role, ask whether seeing the whole task would give this reviewer a relevant question. Use `Outside scope` only for an unrelated or explicitly excluded area. Give the reason once. A static answer can involve value and first impression without any route to assess. A plan picker brings Focal into scope, a navigation choice brings Compass, and a confirmation brings Soul. An exclusion carries no readiness penalty.

**Evidence.** Keep the same questions on each supported device unless the task differs. For an unshown device or a criterion that lacks evidence, keep the reviewer in scope and use `N/E—insufficient evidence` with the smallest check. Score what the observations support. Plain feedback counts. If people use a quiet confirmation to verify a result, Soul can judge where it appears. Silence about timing or tone establishes neither restraint nor a defect.

**Impact.** Let each applicable specialist assess the observed experience before choosing the repair owner. Preserve distinct effects across reviewers, including on a blocked path. A different owner supplies no evidence of quality. A route can preserve state without revealing anything about the tone of feedback.

Consider **Focal → Compass → Flywheel → Soul** in this order. For each applicable reviewer load its entrypoint and review contract, follow its rubric and read any required references. Reuse shared contracts and pass along material discoveries and conflicts. When only one area applies, give that focused review.

1. **Focal** — [instructions](../../focal/SKILL.md) and [review](../../focal/reference/review.md). Compare needed actions with available capabilities, cues, observed interpretations and actual scope or result. Preserve Clear Intent, the three comprehension checks and any applicable cap. Without evidence from a person, mark purpose, action and prediction N/E. A label that contradicts the handler supports a design finding on its own. It cannot establish what anyone understood. Identify each decision and its screen. Preserve affected screen scores separately per device and surface the most consequential failure without averaging screens.
2. **Compass** — [instructions](../../compass/SKILL.md) and [review](../../compass/reference/review.md). From each material entry, check discovery, expected versus actual destinations, viable routes, effort, retreat, interruption and recovery. Include cognitive, physical, waiting and input-access costs. At handoffs check what transferred, who acts next and how to verify progress. Preserve Never Lost. A supported audience unable to complete the core path is a release blocker.
3. **Flywheel** — [instructions](../../flywheel/SKILL.md) and [review](../../flywheel/reference/review.md). Run all four plays. Distinguish promised, demonstrated, delivered, perceived and realized value where they differ. Check what earns a distinct second benefit or makes completion and exit successful. Preserve the earliest evidenced loss separately from the highest priority repair, unscored value and return evidence, and conversion quality per device. Keep ordering provisional where lifecycle evidence is missing.
4. **Soul** — [instructions](../../soul/SKILL.md) and [review](../../soul/reference/review.md). Preserve unscored Readiness. Assess Placement, Proportion and Character, including first impressions, significance, repetition, reduced motion and restraint. Separate strengths, supported problems and optional creative opportunities. Record evaluable treatment even when Readiness is Deferred. Keep expressive investment conditional on repairing the underlying experience. Zero Net-New recommendations is valid.

### When a sibling Skill is not installed

Check whether each methodology and its review contract are readable at the linked paths or already present in context. `bundles/all.md` contains them in one file; do not mistake absent filesystem paths for absent instructions. Never simulate a methodology you could not read.

For a missing applicable reviewer use `N/E—Skill not installed`, name the gap in Coverage, and make reconciliation provisional. If the request spans several areas but fewer than two applicable reviewers are available, stop the holistic pass and offer the available local review. The complete plugin or `scripts/install.sh` installs all six skills. Missing Signal alone has no impact on UX coverage.

### Shared evidence and scoring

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

Distinguish reaching a result from using it. If some people stop at a prompt and others use the result successfully, assess the barrier to reaching it separately from the evidence about its usefulness. An early exit alone cannot establish a second failure downstream.

**Check the reasons before accepting a scorecard.** Within each specialist, can two low scores be traced to the same repair? Have that reviewer identify the separate defect or reassess the extra row without the shared cause. For each pass, find the observation that demonstrates that criterion. Return unsupported scores to N/E and remove incomplete totals. Keep disagreements about coverage separate from disagreements about quality.

Fully assessed Focal, Compass and Soul use `/12`. Full Flywheel uses `/16`. Compare scores only with equivalent scope, evidence, rubric and audience.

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

### Assign release priority

<!-- BEGIN SHARED: severity -->
| Priority | Meaning |
|----------|---------|
| **P0 — Critical** | Blocks the core outcome, traps people, destroys work or state, risks material harm, conceals a material cost, consequence, permission or risk, removes informed choice or uses coercion. Block release. |
| **P1 — Major** | Materially undermines comprehension, completion, orientation, trust, value or return for an affected group. Fix before release. |
| **P2 — Moderate** | Causes real but limited friction or confusion with a workable recovery and no material loss. Fix in the next planned pass. |
| **P3 — Minor** | Low-impact craft, consistency or polish. Fix when time permits. |

Check P0 first. For P1 versus P2, name the observed consequence and what recovery actually achieved. Repeated withdrawals from a key action because its consequences are unclear warrant P1 even if an alternative exists. Extra steps people reliably clear to finish safely with their result intact warrant P2. Escalate when the steps materially obstruct the outcome. Frequency alone cannot decide. State the observed reach without extrapolating. Keep untested paths unassessed. Reserve “no issue” for assessed paths.
<!-- END SHARED: severity -->

## Reconcile and prioritize

**Ownership.** Group findings by cause and assign one repair. Keep each reviewer's supported effects and scores. Revisit a judgment only if the evidence, scope or application of its rubric changes. Explain consequential corrections.

| Failure | Primary owner |
|---|---|
| Competing local intents, hidden decision context, or misdirected attention | Focal |
| Unclear route, dead end, lost state, or failed recovery | Compass |
| Untrusted promise, excessive effort before value, invisible value, or unearned return | Flywheel |
| Misplaced, exhausting or inconsistent treatment on a working path | Soul |

A recurring animation covers a needed instruction until dismissed. Soul owns the repair and assesses the repeated interruption under Proportion. Focal assesses the hidden instruction under Progressive Disclosure. Compass assesses the extra tap under Path Economy. Preserve all three effects. To lower Hierarchy too, show an independent ranking problem. A tap alone establishes neither disorientation nor loss of state.

At a handoff, distinguish a button promising approval when it only submits a request (Focal), no way to check pending status or recover (Compass), and evidence that recipients cannot use the result (Flywheel). Soul can improve how the verified outcome is recognized. Keep external fulfillment outside the product's responsibility unless the product promises it.

**After the specialist reviews**, test the combined advice against the same day-one question. Follow the familiar task and the changed one end to end. Several reasonable fixes can compete for attention, repeat work or add a commitment. Revise or discard those fixes while preserving the original findings. Keep distinct routes that protect access or choice. If the premise remains disputed, say what evidence would decide it.

For example, a booking confirmation, a reminder offer and a calendar prompt can each be clear yet make it harder to retrieve the ticket. If people have to dismiss both prompts to get it, lead with the ticket. Place optional actions where people can use them later. Keep any required verification and a direct route back. Check both immediate retrieval and the optional actions.

For each remaining change, identify the outcome it advances or the access, choice, safety or recovery it protects. Omit unsupported fixes. A verified interaction failure can block release without fitting any numeric dimension. Keep its owner, consequence and severity, omit the dimension and apply the release rule. Assign a score consequence only where the local rubric supports it.

Resolve disagreements against the evidence for the same role and state. Sort by severity first. Within one severity compare consequence, reach, recovery and confidence. For comparable benefits prefer the smaller, reversible change. Check dependencies and ongoing cost. Do not assign invented percentages or let convenience outrank harm. Do not prioritize a finding merely because its Skill ran first.

Rank concrete changes: prevent material harm and loss of informed choice; repair upstream blockers to the user's outcome; clarify decision surfaces; make delivered value understandable; then consider expressive treatment. Evidence may change that sequence. A relationship problem does not outrank a state-loss defect just because retention is the business goal.

For each priority give the outcome to check, the baseline or alternative, and a sign the change made things worse. Revisit the same path after implementation, including recovery. Compare observed results with the original prediction and safeguard. Distinguish working behavior, comprehension and actual benefit. A broken test leaves the claim open. Update only affected priorities and explain any reversal. Preserve deliberate conventions and justified restraint. Do not fill a quota or reserve a priority slot for Soul.

## Summarize the decision

Lead with the decision. If no change is warranted, say what to keep and why. Keep these questions separate.

- **Is the opportunity supported?** If investment is open, preserve the applicable Signal recommendation, claim status, evidence limits and conditions, or state the remaining uncertainty. Never infer demand from an audit.
- **Does the experience work?** Report UX readiness for the tested scope and environment. Use the first matching verdict in priority order. **Blocked** for P0. **Fix before release** for P1. **Provisional** for material coverage gaps. Otherwise **Ready within reviewed scope**. Keep coverage gaps separate when a P0 or P1 already decides readiness. Apply the most restrictive supported finding across devices. A high quality score never cancels a release issue.
- **What can proceed?** State the warranted commitment and the next condition for expanding it. A usable prototype can be ready for a controlled test while production remains unverified and demand is unknown. Strong demand cannot waive a blocker. Respect settled choices and preserve safe work that can proceed independently.

Use a compact overview followed by the supporting assessments. For each device, repeat rows by the units below. Separate roles when the assessment changes. Keep state-specific differences under the corresponding screen or journey. Group identical evidence with explicit scope. Preserve distinct scores, verdicts, critical exceptions and reasons for omissions. Never average screens, journeys, audiences, confidence or devices, or calculate a product total.

## Holistic output

Include the scoring line once before the first numeric score. Omit it if all criteria are unevaluated. Explain the result briefly in the scorecard itself.

**Check the decision against the surviving findings.** Keep the highest supported severity for each path after reconciling duplicates. When priorities differ, identify the observed consequence and recovery that decide the boundary. A wholly untested path stays N/E in the summary. Recompute each eligible specialist band from its final scores.

This wrapper supersedes local output instructions. During an orchestrated pass, local Voice sections, example-calibration reads, build trailers, and sibling handoffs do not apply. Local analysis and rubrics still apply. Keep detailed local reports available; print them only when requested.

```markdown
**Verdict:** <most consequential supported finding and affected devices>
**Opportunity:** <if open, decision, scope, conditions and evidence for the premise>
**UX readiness:** <release verdict within the reviewed scope, affected device/input or outstanding coverage>
**Commitment now:** <what can proceed, what must wait and what would change that>
**Improve first:** <smallest useful change and what to preserve, or keep the current design and explain why>
**Working understanding:** <who, trigger, desired outcome and success, product responsibility, constraints and distinct business aim if known. Mark material inferences and competing interpretations.>
**First impression:** <what the visible cues suggested and what investigation confirmed, contradicted or left open. State if no rendered view was available.>
**Coverage:** <device, viewport, input, preferences, task, version, exclusions with reasons and evidence gaps with checks>
**Basis:** <design source, matching handler, route or test inspected, then relevant context. State evidence strength, last verified event, simulations and gaps.>

**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

## Four-scale scorecard · <device>

| Reviewer and scope | Unscored findings | Native dimensions (each /4 or N/E) | Principal finding and evidence strength | Highest severity |
| --- | --- | --- | --- | --- |
| Focal · <screen, noting material states> | <Clear Intent Yes/No/N/E, purpose, action and prediction each Pass/Fail/N/E> | <Information Architecture, Progressive Disclosure, Visual Hierarchy> | <decision and basis> | <P0–P3 or none observed> |
| Compass · <independent journey and role> | <Never Lost Yes/No/N/E> | <Orientation, Path Economy, Continuity> | <transition and basis> | <severity> |
| Flywheel · <audience and intended outcome> | <earliest loss, none observed or undetermined> | <Trust, Activation, Value Realization, Relationship> | <stage and basis> | <severity> |
| Soul · <journey> | <Readiness Ready/Deferred/N/E, significant moments and tiers> | <Placement, Proportion, Character> | <moment and basis> | <severity> |

## Score rationale
- **<device · skill · component · integer/4 or N/E · evidence strength>** <locator, evidence → consequence → anchor → supported change, no change justified, or a specific check for N/E. For a pass, name what worked. For another deduction within this Skill, name the separate defect that survives the first fix.>
- **<device · skill · assessed unit>** <only for a complete assessment, give the native total, average and final band with the deciding criterion or cap in a short phrase>

## Outcomes and comparison
- <device · role · first benefit · what was promised, demonstrated, delivered, understood and used · verified handoff or informed exit · gaps>
- <if activation or conversion matters, eligible starters · share and time to first benefit · business event · window · baseline · downstream quality per starter · guardrail>
- <if recurring, time to next distinct benefit · repeat recipients / eligible first-benefit recipients with full follow-up · pending windows and retries kept separate · renewed-need subgroup including non-returners if known · or a measurement plan>
- <device differences and strengths to preserve · matched changes within each device · regressions and reason · unknowns>

## Cross-scale findings
- **[<P0–P3 · device scope · owner · dimension if applicable · evidence strength>]** <Screen · Flow · State · Lifecycle>. <Observed behavior and consequence, fix and dependency>.

## Priority changes (up to 4)
1. **<priority · device · one primary owner>** <Screen · Flow · State · Lifecycle>. <Repair linked to an observed finding, why now, outcome versus baseline, guardrail and reversal condition>.

## Handoffs and validation
- **<device · owner>** <Screen · Flow · State · Lifecycle>. <Remaining work and dependencies>.
- **Validation** <unverified claim, evidence to obtain and what would change the recommendation. No severity or repair rank>.
- **Optional opportunity** <only where justified, include benefit, dependency and check. Keep separate from defects.>
```

Even in a compact response, keep the scoring line above the first score and retain the unscored findings column. Repeat component rationales for every assessed unit, device and local dimension. Soul's gates remain journey-level. Keep moments and proposed tiers unscored. For a missing skill or entirely untested device, one N/E row with the next check suffices. Omit irrelevant measurement lines. Emit zero to four supported priority changes and distinguish proposed validation from completed checks.

### Check the report against the evidence

- If any score appears, check that the reader sees the 75% and 100% explanation once before it. If the design meets the need, say what to keep. Omit speculative follow-up work. A validation step needs a specific uncertainty that could change the decision.

- Before calling behavior unknown, check whether the matching source is available. If it is, trace the action to its effect and cite the file or test. For design-only coverage, name the search that found no matching implementation or the specific access or scope limit. A requirement alone cannot establish behavior.
- Trace the headline, scores and priorities back to the last verified event. If the prototype simulates a handoff, say so wherever that result matters. Keep a misleading promise as a finding. Move unknown delivery, comprehension and impact to validation. An expected wait or a required approval alone supplies no defect.
- Check each exclusion against the task. Missing observations belong in coverage as N/E. Check the affected state before and after an interruption. Keep distinct impacts, remove unsupported deductions and recompute affected totals. Derive the release decision once from the surviving findings and use it consistently.
- Check that every proposed repair addresses a finding within scope. For example, a local confirmation warrants no new status or retry feature unless the evidence shows a gap. Check the handoff safely first. Keep checks out of the numbered repairs. Give each repair a single primary owner and list other affected reviewers as dependencies.
