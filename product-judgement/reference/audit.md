# Holistic audit

Run the four UX reviews against one evidence map. Crux is optional context for disputed premises and never contributes a score. Keep product assumptions separate from observed UX issues.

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
| Misplaced, exhausting, or anonymous treatment on a working path | Soul |

A coherent but over-demanding setup can be Flywheel; a broken route through that setup is Compass. Voluntary return because value compounds is Flywheel; how that working return is authored is Soul. Fixing hierarchy is Focal even when it affects activation.

One condition may legitimately affect several local scores, but prints once in the issue ledger. For example, lost drafts on resume lower Compass Continuity and may damage Flywheel Emotion; Compass owns the state repair, and Flywheel cites its relationship consequence.

## Run the local passes

Load each relevant spine and its review contract. Follow its decision procedures and rubric, including conditionally needed references. Reuse a shared contract already in context rather than rereading identical material. This is the evidence order, not an automatic fix order:

1. **Focal:** [spine](../../focal/SKILL.md) and [review](../../focal/reference/review.md). Review the decision surfaces and representative states. Preserve the Clear Intent verdict. For several screens, use the worst evaluated screen for the summary row, identify it, and report other issues separately; do not average screens.
2. **Compass:** [spine](../../compass/SKILL.md) and [review](../../compass/reference/review.md). Trace primary journeys, branches, entry points, retreat, interruption, and recovery. Preserve the Never Lost verdict. Do not rescore local layout here.
3. **Flywheel:** [spine](../../flywheel/SKILL.md) and [review](../../flywheel/reference/review.md). Establish first value and intended cadence. Evaluate Trust, Friction, Wins, and Emotion. Record the earliest evidenced relationship problem separately from the most consequential repair, and make the ordering provisional when lifecycle evidence is missing. Healthy completion or infrequent use can be the intended outcome.
4. **Soul:** [spine](../../soul/SKILL.md) and [review](../../soul/reference/review.md). Check unscored Readiness, then map treatment, restraint, frequency, and stakes. Record evaluable treatment even when Readiness is Deferred; sequence expression after structural, trust, or value repairs. Zero Net-New recommendations is valid.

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

## Holistic output

This wrapper supersedes local output instructions. During an orchestrated pass, local Voice sections, example-calibration reads, build trailers, and sibling handoffs do not apply. Local analysis and rubrics still apply. Keep detailed local reports available; print them only when requested.

```markdown
**Verdict:** <coherent | needs structural work | needs lifecycle work | needs authorship | provisional> · <largest supported issue or evidence gap>
**Product:** <audience and goal> · first value: <event or undefined> · cadence: <intended usage> · stakes: <low | medium | high>
**Coverage:** <Screen · Flow · State · Lifecycle reviewed> · gaps: <material missing evidence>
**Basis:** <observed / inferred / walked / tested / measured, matched to claims> · confirm with: <specific check>
**Blocker:** <None. | supported release-critical condition>

## Four-scale scorecard
| Skill | Native verdict | Score | Principal finding or gap |
|---|---|---|---|
| Focal | <Clear Intent verdict or unavailable> | <total/12 or N/E> | <screen named> |
| Compass | <Never Lost verdict or unavailable> | <total/12 or N/E> | <journey named> |
| Flywheel | <earliest evidenced problem or undetermined> | <total/16 or N/E> | <stage named> |
| Soul | <Readiness + authored-state verdict or unavailable> | <total/12 or N/E> | <moment named> |

## Score rationale
- **<Skill> · <component> · <integer/4 or N/E>:** <locator; evidence → consequence → rubric anchor → next-point change, or specific evidence gap>.
- **<Skill> summary:** <average, band, and weakest-dimension ceiling only when complete>.

## Cross-scale findings
- **[P0–P3 · <owner> · <dimension>]** **At:** <Screen · Flow · State · Lifecycle>. <Observed condition and consequence>. **Fix:** <supported change>. **Depends on:** <repair or none>.

## Priority changes (up to 4)
1. **<priority · owner>** **At:** <Screen · Flow · State · Lifecycle>. **Change:** <concrete warranted change>. **Why now:** <consequence and dependency>. **Check:** <outcome vs baseline, guardrail and reversal condition>.

## Handoffs and validation
- **<owner>:** **At:** <Screen · Flow · State · Lifecycle>. <remaining local work, omitted priorities, or dependency>.
- **Validation:** <highest-consequence uncertain claim; evidence to obtain; what would confirm or change the recommendation>.
```

Repeat component rationale rows for every local dimension, including N/E rows. Native totals without component rationales are invalid. Emit zero to four warranted priority changes; if no implementation change is supported, say so and give the validating check. Keep empty sections concise instead of manufacturing findings.
