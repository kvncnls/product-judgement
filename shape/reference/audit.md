# Holistic audit

Run the four UX reviews against one evidence map. Signal is optional context for disputed premises and never contributes a score. Keep product assumptions separate from observed UX issues.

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

## Frame the evidence

Establish the audience, user goal, product goal, stakes, intended first-value event, expected usage cadence, and constraints. Use available research, support themes, analytics, and prior experiments to explain the artifact; do not manufacture that context.

Combine evidence according to the claim. Rendered UI supports hierarchy and visible states; code exposes routes, validation, and state logic; interaction tests establish behavior; product data and user research inform outcomes. Static frames and code alone do not prove lived usability, retention, or memory. Preserve distinctions between **observed, inferred, walked, tested, and measured** claims.

Map the relevant screens, ordered journeys and branches, lifecycle stages, and happy-path moments. Include consequential failure, permission, completion, interruption, and re-entry states when available. Mark missing evidence `not shown` and name the fastest check that would expose it. Missing evidence is a validation task, not proof that the product needs an implementation change.

Use the narrowest defensible **Screen · Flow · State · Lifecycle** locator for findings, priorities, and handoffs. State means the rendered/system condition; lifecycle means when it occurs in use. A missing field stays `not shown`.

## Keep ownership clear

| Failure | Primary owner |
|---|---|
| Competing local intents, hidden decision context, or misdirected attention | Focal |
| Unclear route, dead end, lost state, or failed recovery | Compass |
| Untrusted promise, excessive effort before value, invisible value, or unearned return | Flywheel |
| Misplaced, exhausting or inconsistent treatment on a working path | Soul |

A coherent but over-demanding setup can be Flywheel; a broken route through that setup is Compass. Voluntary return because value compounds is Flywheel; how that working return is authored is Soul. Fixing hierarchy is Focal even when it affects activation.

One condition may legitimately affect several local scores, but prints once in the issue ledger. For example, lost drafts on resume lower Compass Continuity and may damage Flywheel Relationship; Compass owns the state repair, and Flywheel cites its relationship consequence.

## Run the local passes

Load each relevant spine and its review contract. Follow its decision procedures and rubric, including conditionally needed references. Reuse a shared contract already in context rather than rereading identical material. This is the evidence order, not an automatic fix order:

1. **Focal:** [spine](../../focal/SKILL.md) and [review](../../focal/reference/review.md). Review the decision surfaces and representative states. Preserve the Clear Intent verdict. For multiple screens name the decision and screen behind each result. Surface the most consequential failure on the core task within each device, preserve affected screen scores separately and avoid averaging screens. Show the purpose, action and prediction checks, including any comprehension cap.
2. **Compass:** [spine](../../compass/SKILL.md) and [review](../../compass/reference/review.md). Trace primary journeys, branches, entry points, retreat, interruption, and recovery. Preserve the Never Lost verdict. Cover cognitive, physical, waiting, recovery and input-access costs. A supported audience unable to complete the core path is a release blocker. Do not rescore local layout here.
3. **Flywheel:** [spine](../../flywheel/SKILL.md) and [review](../../flywheel/reference/review.md). Establish first value and intended cadence. Evaluate Trust, Activation, Value Realization, and Relationship. Record the earliest evidenced relationship problem separately from the most consequential repair, and make the ordering provisional when lifecycle evidence is missing. Healthy completion or infrequent use can be the intended outcome. Preserve the separate conversion assessment for each device, including quality after the conversion event.
4. **Soul:** [spine](../../soul/SKILL.md) and [review](../../soul/reference/review.md). Check unscored Readiness, then assess Placement, Proportion and Character, including justified restraint, repetition and reduced motion. Record evaluable treatment even when Readiness is Deferred; sequence expression after structural, trust, or value repairs. Zero Net-New recommendations is valid.

### When a sibling Skill is not installed

Check whether each methodology and its review contract are readable at the linked paths or already present in context. `bundles/all.md` contains them in one file; do not mistake absent filesystem paths for absent instructions. Never simulate a methodology you could not read.

Keep unavailable rows as `N/E—Skill not installed`, name the gap in Coverage, and make reconciliation provisional. With fewer than two available scales, stop the holistic pass and offer the available local review. The complete plugin or `scripts/install.sh` installs all six skills. Consult the installation guide for the current platform.

### Shared evidence and scoring

<!-- BEGIN SHARED: evidence -->
Use `N/E—insufficient evidence` when the available artifact cannot support a dimension's rubric. A missing variant does not automatically make the whole dimension unevaluable. Report supported findings and the next evidence check; do not convert unknown behavior into a defect, an implementation recommendation, or a score. If any required dimension is N/E, omit the native total, average, band, and weakest-dimension ceiling.

Before assigning `0`, `1`, or `2`, identify the observed condition that meets the negative rubric anchor. “Not shown,” “untested,” and “unknown” cannot supply that condition. If an essential part of the dimension is unsupported, use N/E rather than a lower score as a substitute for uncertainty. Supported strengths can still be described without a number.
<!-- END SHARED: evidence -->

Preserve each evaluated component's integer and rationale: **evidence → consequence → rubric anchor → next-point change**. A next-point change can be an evidence check when the limitation is evidence; it must not assert missing functionality. Fully evaluated Focal, Compass, and Soul use `/12`; Flywheel uses `/16`. Scores are ordinal judgments within the named coverage, not percentages or measured product outcomes. Compare scores only with equivalent scope, evidence, rubric, and audience.

## Reconcile and prioritize

Deduplicate conditions, assign one primary owner, preserve secondary score consequences, and record dependencies. Sort by severity first. Within one severity compare consequence, reach, recovery and confidence. For comparable benefits prefer the smaller, reversible change. Check dependencies and ongoing cost. Do not assign invented percentages or let convenience outrank harm. Do not prioritize a finding merely because its Skill ran first.

Rank concrete changes: prevent material harm and loss of informed choice; repair upstream blockers to the user's outcome; clarify decision surfaces; make delivered value understandable; then consider expressive treatment. Evidence may change that sequence. A relationship problem does not outrank a state-loss defect just because retention is the business goal.

For each priority give the outcome to check, the baseline or alternative, and a sign the change made things worse. Revisit the same path after implementation, including recovery. Separate a verified interaction from a measured improvement in the intended outcome. Keep uncertain claims in validation work until supported. Preserve deliberate conventions and justified restraint. Do not fill a quota or reserve a priority slot for Soul.

## Summarize the decision

Answer whether the change is worth building, whether it is ready to ship within the reviewed scope and what would most improve the experience. State when evidence of demand is missing. Use Signal only when a premise is open. Do not infer demand from UX scores. For readiness, mark **Blocked** for P0, **Fix before release** for P1, **Provisional** for material coverage gaps or **Ready within reviewed scope** otherwise. Apply the most restrictive supported finding across devices. A high quality score never cancels a release issue.

Use one scorecard per device with one row per available reviewer, or compare them side by side. Preserve missing reviewer and N/E reasons. Report evidence strength for each claim. For the overview, name the evidence behind the principal decision without averaging confidence. Keep quality, evidence strength and issue severity independent. Never calculate a product total.

## Holistic output

This wrapper supersedes local output instructions. During an orchestrated pass, local Voice sections, example-calibration reads, build trailers, and sibling handoffs do not apply. Local analysis and rubrics still apply. Keep detailed local reports available; print them only when requested.

```markdown
**Verdict:** <most consequential supported finding and affected devices>
**Worth building:** <reason, unresolved premise or already settled>
**Release:** <decision, blocker and device/input or outstanding coverage>
**Improve first:** <action, user benefit and validation>
**Product:** <audience, user goal, business goal, first value, cadence and stakes>
**Coverage:** <device, viewport, input, preferences, task, version and gaps>
**Basis:** <sources, confidence and limits matched to claims>

## Four-scale scorecard · <device>
| Skill | Verdict and dimensions (each /4 or N/E) | Principal finding and evidence strength | Highest severity |
| --- | --- | --- | --- |
| Focal | <Clear Intent, comprehension, IA, disclosure, hierarchy> | <screen and basis> | <P0–P3 or none observed> |
| Compass | <Never Lost, orientation, path economy, continuity> | <transition and basis> | <severity> |
| Flywheel | <earliest loss, Trust, Activation, Value Realization, Relationship> | <stage and basis> | <severity> |
| Soul | <Readiness, placement, proportion, character> | <moment and basis> | <severity> |

## Score rationale
- **<device · skill · component · integer/4 or N/E · evidence strength>** <locator, evidence → consequence → anchor → next change or specific check>
- **<device · skill>** <secondary native total, average, band and applied ceilings only for a complete review>

## Conversion and comparison
- <device · user outcome · business outcome · event · eligible cohort and window · baseline · downstream quality · guardrail · evidence gaps>
- <device differences and strengths to preserve · matched changes within each device · regressions and reason · unknowns>

## Cross-scale findings
- **[<P0–P3 · device scope · owner · dimension · evidence strength>]** <Screen · Flow · State · Lifecycle>. <Observed behavior and consequence, fix and dependency>.

## Priority changes (up to 4)
1. **<priority · device · owner>** <Screen · Flow · State · Lifecycle>. <Change, why now, outcome versus baseline, guardrail and reversal condition>.

## Handoffs and validation
- **<device · owner>** <Screen · Flow · State · Lifecycle>. <Remaining work and dependencies>.
- **Validation** <highest-consequence uncertain claim, evidence to obtain and what would change the recommendation>.
```

Repeat component rationales for every evaluated device and local dimension. For a missing skill or entirely untested device, one N/E row with the next check suffices. Keep useful findings from partial coverage. Emit zero to four supported priority changes and distinguish proposed validation from completed checks.
