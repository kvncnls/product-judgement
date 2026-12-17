# Holistic audit

Shape is unscored. Consider the four UX reviewers in order against one shared understanding of the task and evidence. Signal is optional and unscored. Keep product assumptions separate from observed UX issues.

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

For each device, keep distinct tasks and roles separate when they change the outcome. Mark an unrelated review area `Outside scope` with the reason. An applicable judgment lacking evidence is `N/E—insufficient evidence`. Preserve targeted review rules. Under Shape, an applicable reviewer that cannot be loaded is `N/E—Skill not installed`. None of these earns a score.

Ask what would remain if the underlying cause were fixed. Record one owner and one repair for that cause. A second reviewer may reflect an observed consequence in its own score if the evidence meets its rubric, even when one repair resolves both effects. Preserve each reviewer's rules against double counting within its own disciplines. Add a separate fix only for a problem that survives. Revisit or drop dependent advice when a step changes or disappears. Score the current experience throughout.

Under Shape, reuse the filtered role, goal and evidence. Report changes or conflicts in that account once. Keep the native assessments, strengths and supported effects for every relevant unit. Attach the role and device to the existing Screen · Flow · State · Lifecycle locator when they affect the finding. Return sibling issues to Shape without starting another consultation.

Verify each handoff up to the last observed event. Distinguish a local message, service receipt, fulfillment and the recipient's use. Keep unverified effects in validation, without severity or score deductions.
<!-- END SHARED: reconciliation -->

## Frame the evidence

Follow [Understand before judging](../SKILL.md) before calling any reviewer. For “Review this design”, capture what the visible entry suggests first. Check relevant implementation and context next. Only then decide if Signal or a question is warranted. With limited evidence, report what could be assessed and where the interpretation might change. Do not wait for a brief.

Share the filtered context from Shape with all applicable reviewers. Name each role's goal, first benefit and observable success. In an invitation flow, the sender can finish inviting while the recipient still lacks access. Track the transfer, owner of the next step and last verified event separately. Establish cadence only where it matters. Explain any conflict between the design, implementation and observed behavior. Preserve the plausible alternative that most changes the review.

Match the source to the claim. Rendered UI shows hierarchy and visible states. Code exposes routes, validation and state logic. Interaction tests establish behavior in the tested environment. Product data and user research inform outcomes. Separate **observed, inferred, walked, tested and measured** claims. Record where a prototype, stub or simulated service stops. A local confirmation proves that the message appeared. To say a request was received or fulfilled, verify the corresponding handoff or result.

For example, a prototype says “Request sent” after writing a local flag. Report “simulates a request” throughout, including the headline. Approval is a constraint. If the screen promises immediate fulfillment, Focal owns that misleading promise. Check for a separate supported effect before changing another reviewer's score. The same wording alone cannot establish a tone problem for Soul, a failed handoff for Compass or lost value for Flywheel. Receipt, recovery and duplicate prevention remain validation questions until observed.

Map relevant screens, entries, branches, lifecycle stages and moments. Reassess the immediate goal when someone changes course, role or permissions. Include consequential failures, interruption and re-entry. Follow each material branch to the last verified result, pending handoff or deliberate exit. An informed decline may complete the job. An unexplained departure stays unknown. Mark missing evidence `not shown` and name the fastest check. Keep it out of defects and implementation recommendations.

Use the narrowest defensible **Screen · Flow · State · Lifecycle** locator for findings, priorities, and handoffs. State means the rendered/system condition; lifecycle means when it occurs in use. A missing field stays `not shown`.

## Keep ownership clear

| Failure | Primary owner |
|---|---|
| Competing local intents, hidden decision context, or misdirected attention | Focal |
| Unclear route, dead end, lost state, or failed recovery | Compass |
| Untrusted promise, excessive effort before value, invisible value, or unearned return | Flywheel |
| Misplaced, exhausting or inconsistent treatment on a working path | Soul |

Consider moving an account requirement from preview to Save. Flywheel owns the premature commitment. If Save still forces repeated entry, Compass owns that detour. Focal owns an inaccurate label and Soul owns a celebration that interrupts work. If signup disappears, withdraw its proposed polish. Keep protection that private data still requires.

At a handoff, distinguish a button promising approval when it only submits a request (Focal), no way to check pending status or recover (Compass), and evidence that recipients cannot use the result (Flywheel). Soul can improve how the verified outcome is recognized. Keep external fulfillment outside the product's responsibility unless the product promises it.

For example, losing a draft on resume may impair both Compass Continuity and Flywheel Relationship. Compass owns the repair. To lower Relationship too, show how the loss undermines the relevant return or completion. Resolve severity from the actual consequence, reach and recovery for each affected path. When reviewers disagree, compare their evidence for the same role and state before choosing a severity.

## Run the local passes

Consider **Focal → Compass → Flywheel → Soul** in this order. For each applicable reviewer load the available entrypoint and review contract and follow its decision procedures and rubric, including conditionally needed references. Reuse shared contracts already in context. Pass along material discoveries and conflicts. Set the repair order during reconciliation.

Determine applicability from the task. On a marketing page, guide or lesson, Flywheel can assess an answer that supports a decision and Soul can assess the first encounter. Apply Focal to functional decisions such as a plan picker, form or calculator. Apply Compass where an actual route, navigation choice or handoff is part of the job. A purely informational answer may require neither. Record each exclusion once with the reason. Unrelated areas do not reduce confidence or make a review provisional. When only one area applies, give that focused review.

1. **Focal** — [instructions](../../focal/SKILL.md) and [review](../../focal/reference/review.md). Compare needed actions with available capabilities, cues, observed interpretations and actual scope or result. Preserve Clear Intent, the three comprehension checks and any applicable cap. Without evidence from a person, mark purpose, action and prediction N/E. A label that contradicts the handler supports a design finding on its own. It cannot establish what anyone understood. Identify each decision and its screen. Preserve affected screen scores separately per device and surface the most consequential failure without averaging screens.
2. **Compass** — [instructions](../../compass/SKILL.md) and [review](../../compass/reference/review.md). From each material entry, check discovery, expected versus actual destinations, viable routes, effort, retreat, interruption and recovery. Include cognitive, physical, waiting and input-access costs. At handoffs check what transferred, who acts next and how to verify progress. Preserve Never Lost. A supported audience unable to complete the core path is a release blocker.
3. **Flywheel** — [instructions](../../flywheel/SKILL.md) and [review](../../flywheel/reference/review.md). Run all four plays. Distinguish promised, demonstrated, delivered, perceived and realized value where they differ. Check what earns a distinct second benefit or makes completion and exit successful. Preserve the earliest evidenced loss separately from the highest priority repair, unscored value and return evidence, and conversion quality per device. Keep ordering provisional where lifecycle evidence is missing.
4. **Soul** — [instructions](../../soul/SKILL.md) and [review](../../soul/reference/review.md). Preserve unscored Readiness. Assess Placement, Proportion and Character, including first impressions, significance, repetition, reduced motion and restraint. Separate strengths, supported problems and optional creative opportunities. Record evaluable treatment even when Readiness is Deferred. Keep expressive investment conditional on repairing the underlying experience. Zero Net-New recommendations is valid.

### When a sibling Skill is not installed

Check whether each methodology and its review contract are readable at the linked paths or already present in context. `bundles/all.md` contains them in one file; do not mistake absent filesystem paths for absent instructions. Never simulate a methodology you could not read.

For a missing applicable reviewer use `N/E—Skill not installed`, name the gap in Coverage, and make reconciliation provisional. If the request spans several areas but fewer than two applicable reviewers are available, stop the holistic pass and offer the available local review. The complete plugin or `scripts/install.sh` installs all six skills. Missing Signal alone has no impact on UX coverage.

### Shared evidence and scoring

<!-- BEGIN SHARED: bands -->
For a complete scorecard, add the component scores and divide by the number of criteria. Use the exact average to select the **first matching** band. Round only the displayed average to one decimal place.

| Band | Rule |
|---|---|
| **Broken** | Any score is 0 or the average is at most 1.5. |
| **Significant rework** | Any score is 1 or 2. |
| **Solid** | Every score is at least 3 and the average is below 3.5. |
| **Excellent** | Every score is at least 3 and the average is at least 3.5. |

Report only the final band. Never grade the average separately. Both `4 + 3 + 2` and `4 + 3 + 3 + 2` average 3/4 yet require **Significant rework** because one criterion scores 2/4. Apply any stricter local ceiling. For an incomplete scorecard or a single-play review, explain each supported score against the same 3/4 minimum and omit the total, average and band.
<!-- END SHARED: bands -->

<!-- BEGIN SHARED: evidence -->
Use `N/E—insufficient evidence` when the available artifact cannot support a dimension's rubric. A missing variant does not automatically make the whole dimension unevaluable. Report supported findings and the next evidence check; do not convert unknown behavior into a defect, an implementation recommendation, or a score. If any required dimension is N/E, omit the native total, average, band, and weakest-dimension ceiling.

Before assigning `0`, `1`, or `2`, identify the observed condition that meets the negative rubric anchor. “Not shown,” “untested,” and “unknown” cannot supply that condition. If an essential part of the dimension is unsupported, use N/E rather than a lower score as a substitute for uncertainty. Supported strengths can still be described without a number.
<!-- END SHARED: evidence -->

Before calculating totals, remove unknowns from each score rationale and check whether the remaining evidence meets that anchor. One visible button alone cannot establish low journey effort. An unverified receipt alone cannot justify an Activation deduction. When the remaining evidence is insufficient, use N/E and omit that assessment's total. Preserve the supported dimensions.

Give each integer a rationale using **evidence → consequence → rubric anchor → next-point change**. Where more evidence is needed, name the check. Fully evaluated Focal, Compass and Soul use `/12`. Full Flywheel uses `/16`. Scores express ordinal quality within the named coverage. Compare them only with equivalent scope, evidence, rubric and audience.

## Reconcile and prioritize

Before ranking changes, check the premise behind each recommendation against later findings. Keep the original evidence and explain material reversals. If a premise remains contested, show which choice depends on it and the smallest check that would resolve it. Update only affected judgments when their evidence changes.

For each remaining change, identify the outcome it advances or the access, choice, safety or recovery it protects. Omit unsupported fixes. A verified interaction failure can block release without fitting any numeric dimension. Keep its owner, consequence and severity, omit the dimension and apply the release rule. Assign a score consequence only where the local rubric supports it.

Deduplicate conditions, assign one primary owner, preserve secondary score consequences, and record dependencies. Sort by severity first. Within one severity compare consequence, reach, recovery and confidence. For comparable benefits prefer the smaller, reversible change. Check dependencies and ongoing cost. Do not assign invented percentages or let convenience outrank harm. Do not prioritize a finding merely because its Skill ran first.

Rank concrete changes: prevent material harm and loss of informed choice; repair upstream blockers to the user's outcome; clarify decision surfaces; make delivered value understandable; then consider expressive treatment. Evidence may change that sequence. A relationship problem does not outrank a state-loss defect just because retention is the business goal.

For each priority give the outcome to check, the baseline or alternative, and a sign the change made things worse. Revisit the same path after implementation, including recovery. Compare observed results with the original prediction and safeguard. Distinguish working behavior, comprehension and actual benefit. A broken test leaves the claim open. Update only affected priorities and explain any reversal. Preserve deliberate conventions and justified restraint. Do not fill a quota or reserve a priority slot for Soul.

## Summarize the decision

Lead with the decision and what to improve first. Keep these questions separate.

- **Is the opportunity supported?** If investment is open, preserve the applicable Signal recommendation, claim status, evidence limits and conditions, or state the remaining uncertainty. Never infer demand from an audit.
- **Does the experience work?** Report UX readiness for the tested scope and environment. Use the first matching verdict in priority order. **Blocked** for P0. **Fix before release** for P1. **Provisional** for material coverage gaps. Otherwise **Ready within reviewed scope**. Keep coverage gaps separate when a P0 or P1 already decides readiness. Apply the most restrictive supported finding across devices. A high quality score never cancels a release issue.
- **What can proceed?** State the warranted commitment and the next condition for expanding it. A usable prototype can be ready for a controlled test while production remains unverified and demand is unknown. Strong demand cannot waive a blocker. Respect settled choices and preserve safe work that can proceed independently.

Use a compact overview followed by the supporting assessments. For each device, repeat rows by the units below. Separate roles when the assessment changes. Keep state-specific differences under the corresponding screen or journey. Group identical evidence with explicit scope. Preserve distinct scores, verdicts, critical exceptions and reasons for omissions. Never average screens, journeys, audiences, confidence or devices, or calculate a product total.

## Holistic output

Include the scoring line once before the first numeric score. Omit it if all criteria are unevaluated. Explain the result briefly in the scorecard itself.

This wrapper supersedes local output instructions. During an orchestrated pass, local Voice sections, example-calibration reads, build trailers, and sibling handoffs do not apply. Local analysis and rubrics still apply. Keep detailed local reports available; print them only when requested.

```markdown
**Verdict:** <most consequential supported finding and affected devices>
**Opportunity:** <if open, decision, scope, conditions and evidence for the premise>
**UX readiness:** <release verdict within the reviewed scope, affected device/input or outstanding coverage>
**Commitment now:** <what can proceed, what must wait and what would change that>
**Improve first:** <action, user benefit and validation>
**Working understanding:** <who, trigger, desired outcome and success, product responsibility, constraints and distinct business aim if known. Mark material inferences and competing interpretations.>
**First impression:** <what the visible cues suggested and what investigation confirmed, contradicted or left open. State if no rendered view was available.>
**Coverage:** <device, viewport, input, preferences, task, version and gaps>
**Basis:** <design source, matching handler, route or test inspected, then relevant context. State evidence strength, last verified event, simulations and gaps.>

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

## Four-scale scorecard · <device>

| Reviewer and scope | Unscored findings | Native dimensions (each /4 or N/E) | Principal finding and evidence strength | Highest severity |
| --- | --- | --- | --- | --- |
| Focal · <screen, noting material states> | <Clear Intent Yes/No/N/E, purpose, action and prediction each Pass/Fail/N/E> | <Information Architecture, Progressive Disclosure, Visual Hierarchy> | <decision and basis> | <P0–P3 or none observed> |
| Compass · <independent journey and role> | <Never Lost Yes/No/N/E> | <Orientation, Path Economy, Continuity> | <transition and basis> | <severity> |
| Flywheel · <audience and intended outcome> | <earliest loss, none observed or undetermined> | <Trust, Activation, Value Realization, Relationship> | <stage and basis> | <severity> |
| Soul · <journey> | <Readiness Ready/Deferred/N/E, significant moments and tiers> | <Placement, Proportion, Character> | <moment and basis> | <severity> |

## Score rationale
- **<device · skill · component · integer/4 or N/E · evidence strength>** <locator, evidence → consequence → anchor → next change or specific check>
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

Even in a compact response, keep the unscored findings column. Repeat component rationales for every assessed unit, device and local dimension. Soul's gates remain journey-level. Keep moments and proposed tiers unscored. For a missing skill or entirely untested device, one N/E row with the next check suffices. Omit irrelevant measurement lines. Emit zero to four supported priority changes and distinguish proposed validation from completed checks.

### Check the report against the evidence

- Before calling behavior unknown, check whether the matching source is available. If it is, trace the action to its effect and cite the file or test. For design-only coverage, name the search that found no matching implementation or the specific access or scope limit. A requirement alone cannot establish behavior.
- Trace the headline, scores and priorities back to the last verified event. If the prototype simulates a handoff, say so wherever that result matters. Keep a misleading promise as a finding. Move unknown delivery, comprehension and impact to validation. An expected wait or a required approval alone supplies no defect.
- For each negative rating or severity, name the observed problem that warrants it under that reviewer's rules. Remove deductions inherited from another reviewer without a supported consequence here. Use N/E when the essential judgment is unsupported and recompute any affected totals. Derive the release decision once from the surviving findings and use it consistently.
- Check that every proposed repair addresses a finding within scope. For example, a local confirmation warrants no new status or retry feature unless the evidence shows a gap. Check the handoff safely first. Keep checks out of the numbered repairs. Give each repair a single primary owner and list other affected reviewers as dependencies.
