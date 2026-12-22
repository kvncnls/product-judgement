# Soul Search — formal product audit

Use for an explicit UX audit, product search, sweep, scorecard or coordinated Product Judgement audit. For an ordinary request to review a design or critique standalone artwork, use [Soul's creative guidance](../SKILL.md) and skip this scorecard. Assess an application's use of artwork only where it affects an evidenced experience. Never grade taste or predicted audience reactions.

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

- **A product or flow description**—reconstruct the default path and label every assumed beat. Walked evidence is valid when it is named as such; borrowed confidence is not.
- **Screens, Figma/Paper frames, or a prototype**—read the visible beats and their order. Include first-use, repeat-use, success, failure, interruption, and re-entry states when available. A frame does not prove timing, persistence, or repetition.
- **A live product or codebase**—walk the default path without live side effects. Use a sandbox or simulation to repeat frequent moments, reach success and test failure. Inspect reduced-motion behavior and note the last verified event. Code can expose lifecycle and frequency rules that static frames cannot.

## Check readiness

Map the consequential changes in the person’s experience. Group routine repetitions. Include current treatment, the user's goal, entry, outcome, frequency per person, significance and stakes. Separate what happens now from proposed additions. Inspect what people bring to the moment and take away from it. Identify first impressions, effort, discoveries, wins, transformations, handoffs and returns that deserve consideration even if no flaw is apparent. Mark inferred feelings as hypotheses.

- **Ready**—the primary user can reach the outcome with enough clarity, stability, trust, and control that expressive work will not cover a defect.
- **Deferred**—a screen, path, or relationship failure materially prevents the outcome or makes treatment cosmetic. Name the owner: Focal for the screen, Compass for the path, Flywheel for the relationship stage.
- **N/E—insufficient evidence**—the available artifact cannot establish whether that working floor holds. Name the next check; this is neither an observed failure nor a blocker. Continue recording supported treatment findings, with investment conditional on that check.

Readiness is deliberately **unscored**. The other Skills already score structural and lifecycle quality; scoring it again would double-penalize the same failure. A Deferred result still records observed treatment problems and future candidates, but **Next** starts with the handoff. Any gate that the available evidence cannot support is `N/E—insufficient evidence`, whether or not readiness is Deferred; supported gates remain scored. Do not calculate a `/12` total when a required gate is N/E. A screen, path or value failure can defer investment. Lower a Soul score only for observed treatment problems that meet that gate's rubric.

Error branches are not Net-New candidates, but they are evidence for restraint. Check whether failure copy, motion, and personality preserve clarity and dignity; do not turn the error itself into a delight opportunity.

Apply Soul’s day-one question to the surrounding feedback, even for one detail.
Three confirmations can each make sense and still delay the person who
needs the receipt. Lead with that consequence, distinguish first use from
repetition and recommend what to retain or change.

Use **Placement** for where feedback lands, **Proportion** for intensity,
repetition or duration, and **Character** for meaning, tone and identity.
If repeated effects cover a result, charge **Proportion once**. Their location and distraction describe that interruption. Lower Placement separately if another important moment lacks feedback even with the effects removed. Lower Character separately if the surviving message itself misleads, mocks or confuses. Reserve
0 for a verified failure of the gate such as obstruction, harm or inversion.
Use 1 for a serious mismatch and 2 for a partial or inconsistent result.
Test the proposed repair against the same task, including a repeat visit and
reduced motion where relevant.

## Locate every finding

Use a four-part locator for every issue, opportunity, next action and handoff. Reuse an exact locator by beat number when all four fields match.

1. **Screen**—the exact beat, touchpoint, message, or control.
2. **Flow**—the named happy path or transition.
3. **State**—the rendered or system condition: first-use, empty, loading, success, failure, re-entry, and so on.
4. **Lifecycle**—the occurrence: first run, every run, recurring milestone, first value, return, lapse, or recovery.

Use the narrowest defensible locator. `Payment notification · invoice-to-payment · successful settlement · recurring value realization` is actionable; `the ending` is not. If any locator field is not evidenced, write `not shown` and name the fastest validating check in **Coverage** or **Basis**—do not invent behavior.

## Consider the experience as a whole

Compare how the product draws attention, builds confidence and expresses character across the journey. What do its repeated decisions communicate together? Weigh first use, frequency, personal significance and stakes. Use the [moment guide](moments.md) for close calls. Give the evidence behind the judgment. Include tier names only if they clarify the decision or someone requests them.

Distinguish what to protect, what impedes the goal and where a stronger idea could fit. Treat a missing transition as a possible opportunity until an actual cost is established. Tie it to a real event. Describe just the [creative comparison](treatments.md) that could resolve an open question. Consider cumulative impact and competition for attention without imposing a count.

**Score the current experience only.** Preserve what works. Keep optional explorations separate from confirmed issues and their severity. Never deduct for a missing idea, unproven recall, a familiar convention or zero Net-New moments. Proposals cannot raise today's score.

## The three scored gates

### Gate 1—Placement *(where does expressiveness belong?)*

- Compare where attention actually goes with the user's goal, effort, expected outcome and real exposure. Check for dumping grounds such as hidden games or error mascots that get special care while a consequential result goes unexplained. Confirm reach and user impact before judging placement.
- Check whether the treatment is justified by frequency, significance, stakes and reach. Compare the strongest alternative, including restraint. A deliberate choice to keep standard behavior deserves an explanation.
- Identify a concrete missed need or consequence before scoring a mismatch. A new idea can be worthwhile even when the current treatment is exemplary.

| Score | Criteria |
|---|---|
| 0 | Backwards or harmful—expressiveness concentrates in dumping grounds, obstructs the path, or exploits failure while consequential beats are neglected |
| 1 | A consequential moment observably lacks needed feedback or care while incidental moments get attention |
| 2 | Partial—some on-path craft exists, but an identifiable mismatch leaves a more useful moment underserved |
| 3 | Deliberate—attention goes to the moments that matter. Specific details and restraint serve the person’s goal across the journey. |
| 4 | Exemplary—treatment and restraint are ranked against the strongest available candidates, specific alternatives can be ruled out on evidence, and each choice is unusually effective for its context |

### Gate 2—Proportion *(does intensity fit frequency, magnitude, and stakes?)*

- Does an every-run beat use repetition-proof craft rather than novelty that decays?
- Does intensity match the size of the moment?
- On high-stakes actions, do reassurance, records, and control precede feeling?
- Does the ending receive enough weight without turning routine completion into ceremony?

| Score | Criteria |
|---|---|
| 0 | Inverted or harmful—celebration precedes safety on a high-stakes action, or heavy novelty repeatedly obstructs a core task |
| 1 | Uniform—one intensity is applied everywhere, so routine and milestone beats carry the same emotional weight |
| 2 | Mostly fit with a material mismatch—one decayed repeat, misplaced ceremony, or underplayed consequential ending |
| 3 | Fit—frequent beats are repetition-proof, rare beats may carry greater expression, and intensity follows magnitude and stakes |
| 4 | Exemplary—variation, pacing, and restraint remain unusually effective across first use, repetition, reduced-motion behavior, and the ending |

### Gate 3—Character

Judge how consistently the interaction serves its purpose through wording, timing, feedback and restraint. Use observable decisions across the states available. Distinctiveness helps when it reinforces the job. Familiar controls and exceptionally clear, calm feedback may be the strongest possible treatment.

- Compare the simplest safe alternative on first use, repetition and failure. Check keyboard feedback, touch response, reduced motion and interruptions where applicable.
- On desktop, test what survives without hover. On mobile, check responsiveness and whether motion delays a repeated action or conceals the outcome.
- Never deduct for conventional design, missing decoration or zero Net-New moments alone. Ask which detail earns its place and what cost it saves.

| Score | Criteria |
|---|---|
| 0 | Expression obstructs the task, mocks failure, coerces or materially misleads. |
| 1 | A serious mismatch in tone or inconsistent feedback undermines confidence in a consequential result. |
| 2 | A recognizable approach exists, but a specific inconsistency or distraction creates a material cost. |
| 3 | Coherent, appropriate and restrained. Feedback supports the job dependably, including conventional experiences. |
| 4 | Unusually effective choices preserve clarity, dignity and control under demanding conditions. An exceptionally quiet password reset can earn 4 when evidence shows why the treatment outperforms ordinary feedback. |

## Scoring rules

Every evaluated gate uses the same integer anchors:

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

Judge each gate as a whole. Apply its local caps and prerequisites. One serious failure can decide a gate. Avoid hidden sub-scores, checklist subtraction, averaging, half-points and novelty quotas.

**Quiet feedback still needs evidence.** A status next to the action that people use to verify completion supports Placement. Its intensity on repeated use supports Proportion. Consistent, specific wording across relevant states supports Character. Judge each separately. A working path or silence about effects cannot establish calm timing or appropriate tone. Keep a relevant but unseen treatment N/E, including when another Skill owns a blocker.

- If more than one independent failure sits in a gate, score the *worst* one, then list the others as separate issues.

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

The three scores for Placement, Proportion and Character add up to a maximum of 12.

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

Readiness, dimension score, overall quality band, issue severity, critical blocker, and the authored-state verdict are separate. A Deferred readiness result is not itself P0. Every P0 is a blocker, but a blocker does not automatically rewrite a score to 0; a score of 0 does not automatically imply P0. Non-critical methodology failures belong in the local verdict, score, sequencing, or handoff—not in **Blocker**.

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

**Ordering.** Rank by severity, then consequence, reach, recoverability and evidence strength. Honor dependencies. Never let a higher score elsewhere hide a blocker.

## Output format

Include the scoring line once before the first numeric score. Omit it if all criteria are unevaluated. Explain the result briefly in the scorecard itself.

Start with the highest-impact outcome and release implications across supported paths. Repeat the verdict, environment and scorecard for each evaluated device. A compact side-by-side table is fine when it preserves independent rationales and coverage. Give supported but wholly untested devices one N/E row and a specific next check. Consolidate shared issues and next actions once with their device tags.

For each scored dimension state its evidence strength. Unknown or insufficient evidence for the core claim requires N/E. Only a complete in-scope scorecard earns the secondary Total row. Never put the total in the headline. Include a comparison only where the evidence allows one. Ground repairs in observed issues. Label optional creative opportunities as proposals. Omit unused example rows.

```markdown
**Verdict:** <authored | appropriately restrained | inconsistent | misplaced | exhausting | deferred | N/E> · <the most important strength, issue or gap and release implication>
**Environment:** <device and viewport · input · preferences · source and limitations>

**Product:** <what it is, for whom> · **Path:** <N> beats, <entry> → <outcome> · **Ends feeling:** <intended feeling and basis or hypothesis>
**Readiness:** <Ready | Deferred | N/E—insufficient evidence> · <why, plus owner when Deferred>
**Screen:** <exact touchpoint(s) or `not shown`>
**Flow:** <named happy path or transition(s) or `not shown`>
**State:** <exact rendered or system state(s) reviewed>
**Lifecycle:** <exact occurrence(s) reviewed>
**Coverage:** <app states and lifecycle occurrences actually reviewed> · gaps: <material states or occurrences not shown, or `none`>
**Basis:** <observed from a screenshot or artifact | inferred from code | tested in a prototype or live product | walked from a description | measured from product data> · confirm with: <fastest validating check>
**Blocker:** <affected device and path, none observed or unverified>

## The path
| # | Beat · touchpoint · lifecycle | Current treatment | Frequency | Significance | Stakes | What to preserve or change and why |
|---|---|---|---|---|---|---|
| 1 | <action, location, occurrence> | <observed behavior or gap> | <actual cadence> | <low/moderate/high> | <low/medium/high> | <treatment and deciding evidence> |

## Scorecard

**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

| Gate | Quality | Evidence strength | Why this score | Recommended change, if any |
|---|---:|---|---|---|
| Placement | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| Proportion | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| Character | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| **Total** | **<_/12 · _._/4>** | — | **<final band and exact sum>** | <deciding criterion or ceiling in one short phrase> |

**Comparison:** <strength to preserve · device-specific cost or gap · comparable before → after by device with reason, or validation needed>

## Issues (most severe first)
- **[P0–P3 · beat <n> | off-path restraint · <device scope> · <evidence strength>]** **At:** screen: <exact beat/touchpoint> · flow: <named path or transition> · state: <exact app state> · lifecycle: <exact occurrence>. <Name>—<observation and consequence>. **Fix:** <fix>.

## Strengths and opportunities
- **Keep** — <location, effective treatment and the benefit it protects>
- **Optional** — <location, possibility, tradeoff, comparison and what would change the choice>

## Next
- **Now**: **At:** screen: <exact beat/touchpoint> · flow: <named path or transition> · state: <exact app state> · lifecycle: <exact occurrence> · <first treatment—or required readiness handoff>
- **After it lands**: **At:** screen: <exact beat/touchpoint or `not shown`> · flow: <named path or transition or `not shown`> · state: <exact app state or `not shown`> · lifecycle: <exact occurrence or `not shown`> · <next justified treatment, or `None`>
- **Hand off**: **At:** screen: <exact beat/touchpoint or `not shown`> · flow: <named path or transition or `not shown`> · state: <exact app state or `not shown`> · lifecycle: <exact occurrence or `not shown`> · <isolated screen structure → Focal; isolated path/navigation → Compass; isolated relationship leak → Flywheel; one cross-owner decision → Product Judgement; `None` if ready>
```

### Reporting guidance

- Use the path to locate consequential findings. Group repetitions unless their effect differs. Preserve a well-judged convention as readily as a bold detail. State actual cadence where known. Use `not shown` and a check for gaps.
- Omit unused opportunity and handoff rows. The same idea can span multiple screens. Explain a consequential tradeoff once. Keep proposals conditional and skip creative alternatives for settled decisions.
- **Issues** contains only supported P0–P3 problems. If there are none, say so. An optional experiment can belong in **Next** even for an exemplary product. For Deferred readiness, place the upstream repair first and keep further investment conditional.
- **Coverage and Basis** name only states and occurrences actually observed or walked. An unsupported gate gets `N/E—insufficient evidence` and a check, even when readiness is Ready. A missing variant alone does not make a gate N/E.
