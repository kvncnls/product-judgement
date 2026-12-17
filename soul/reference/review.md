# Soul Search—the readiness check and three-gate happy-path sweep

Map the working happy path, decide where expressive treatment belongs, and return a restrained set of opportunities. Use when the user asks to search, sweep, audit, review, or find the soul in a product that feels generic, forgettable, over-decorated, or inconsistently authored.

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

## Input modes

- **A product or flow description**—reconstruct the default path and label every assumed beat. Walked evidence is valid when it is named as such; borrowed confidence is not.
- **Screens, Figma/Paper frames, or a prototype**—read the visible beats and their order. Include first-use, repeat-use, success, failure, interruption, and re-entry states when available. A frame does not prove timing, persistence, or repetition.
- **A live product or codebase**—walk the default path without live side effects. Use a sandbox or simulation to repeat frequent moments, reach success and test failure. Inspect reduced-motion behavior and note the last verified event. Code can expose lifecycle and frequency rules that static frames cannot.

## Step 0 — Discover and check readiness

Map the path with [SKILL.md](../SKILL.md). Include current treatment, the user's goal, entry, outcome, frequency per person, significance and stakes. Separate what happens now from proposed additions. Inspect what people bring to the moment and take away from it. Identify first impressions, effort, discoveries, wins, transformations, handoffs and returns that deserve consideration even if no flaw is apparent. Mark inferred feelings as hypotheses.

- **Ready**—the primary user can reach the outcome with enough clarity, stability, trust, and control that expressive work will not cover a defect.
- **Deferred**—a screen, path, or relationship failure materially prevents the outcome or makes treatment cosmetic. Name the owner: Focal for the screen, Compass for the path, Flywheel for the relationship stage.
- **N/E—insufficient evidence**—the available artifact cannot establish whether that working floor holds. Name the next check; this is neither an observed failure nor a blocker. Continue recording supported treatment findings, with investment conditional on that check.

Readiness is deliberately **unscored**. The other Skills already score structural and lifecycle quality; scoring it again would double-penalize the same failure. A Deferred result still records observed treatment problems and future candidates, but **Next** starts with the handoff. Any gate that the available evidence cannot support is `N/E—insufficient evidence`, whether or not readiness is Deferred; supported gates remain scored. Do not calculate a `/12` total when a required gate is N/E. A screen, path or value failure can defer investment. Lower a Soul score only for observed treatment problems that meet that gate's rubric.

Error branches are not Net-New candidates, but they are evidence for restraint. Check whether failure copy, motion, and personality preserve clarity and dignity; do not turn the error itself into a delight opportunity.

## Locate every finding

Use a four-part locator for every issue, opportunity, next action and handoff. Reuse an exact locator by beat number when all four fields match.

1. **Screen**—the exact beat, touchpoint, message, or control.
2. **Flow**—the named happy path or transition.
3. **State**—the rendered or system condition: first-use, empty, loading, success, failure, re-entry, and so on.
4. **Lifecycle**—the occurrence: first run, every run, recurring milestone, first value, return, lapse, or recovery.

Use the narrowest defensible locator. `Payment notification · invoice-to-payment · successful settlement · recurring value realization` is actionable; `the ending` is not. If any locator field is not evidenced, write `not shown` and name the fastest validating check in **Coverage** or **Basis**—do not invent behavior.

## Classify and create

Apply the [selection guide](moments.md) to every beat. Use frequency and significance to start the comparison. Explain the deciding evidence for the target and what should stay familiar. Record first and later encounters separately when the recommendation changes. A missing transition may be worth designing even if no current screen represents it. Locate the proposed change against a real event and label it optional. Unknown behavior needs a check.

Rank zero to three Net-New moments for the whole journey. Include existing moments to preserve. Name Elevated opportunities separately, including uncommon acknowledgments and durable details on repeated actions. For the strongest open creative decision in **each** justified tier above Expected, use [treatments.md](treatments.md) to compare Refined, Unexpected and Distinctive alternatives. Recommend one and its tradeoff. Group shared constraints once. Skip directions for settled choices and deferred investment.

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
| 3 | Deliberate—every meaningful beat has a defensible tier; Elevated craft is distributed where useful; zero to three Net-New moments are chosen only when justified |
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

Scores of 0–2 mean poor design for that criterion. For each proposed 4, identify what this criterion does unusually well compared with ordinary strong execution under the same constraints. A single exceptional detail needs separate evidence to justify a 4 in another dimension. Repeated success can strengthen confidence while quality stays at 3.
<!-- END SHARED: anchors -->

Score each evaluated gate holistically against its local rubric. Read all checks and evidence, choose the anchor that best describes the gate overall, apply explicit local caps or prerequisites, and let one severe material failure determine the score when the rubric warrants it. Do not use hidden sub-scores, checklist subtraction, averaging, half-points, or a Net-New count as a proxy for quality. A `4` is exemplary for the gate being scored; a restrained `3` can be better product judgment than an over-authored `4` attempt.

- If more than one independent failure sits in a gate, score the *worst* one, then list the others as separate issues.

### Score rationale—required

A score without an explanation is invalid. Fill every scorecard row with the same chain: **evidence → consequence → rubric anchor → next-point change**. State what was observed, inferred, tested, walked, or measured; what it costs the user; why that evidence earns the integer under the local rubric and stops there; and the smallest concrete change that would raise it one point. A `2` must say what works and name the material weakness; a `3` names a supported remaining gap or says `None justified by the evidence` rather than inventing a change to earn `4`; a `4` must explain why the gate is exemplary and say `None—already exemplary` in the next-point field. If the evidence does not expose a state or occurrence, say `not shown` in Coverage/Basis and name the validating check. Score the supported behavior; do not award credit or invent failure for an unknown condition.

<!-- BEGIN SHARED: evidence -->
Use `N/E—insufficient evidence` when the available artifact cannot support a dimension's rubric. A missing variant does not automatically make the whole dimension unevaluable. Report supported findings and the next evidence check; do not convert unknown behavior into a defect, an implementation recommendation, or a score. If any required dimension is N/E, omit the native total, average, band, and weakest-dimension ceiling.

Before assigning `0`, `1`, or `2`, identify the observed condition that meets the negative rubric anchor. “Not shown,” “untested,” and “unknown” cannot supply that condition. If an essential part of the dimension is unsupported, use N/E rather than a lower score as a substitute for uncertainty. Supported strengths can still be described without a number.
<!-- END SHARED: evidence -->

The three scores for Placement, Proportion and Character add up to a maximum of 12.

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

Readiness, dimension score, overall quality band, issue severity, critical blocker, and the authored-state verdict are separate. A Deferred readiness result is not itself P0. Every P0 is a blocker, but a blocker does not automatically rewrite a score to 0; a score of 0 does not automatically imply P0. Non-critical methodology failures belong in the local verdict, score, sequencing, or handoff—not in **Blocker**.

## Issue severity

<!-- BEGIN SHARED: severity -->
| Priority | Meaning |
|----------|---------|
| **P0 — Critical** | Blocks the core outcome; traps the user; destroys work or state; causes or risks material harm; hides material cost, consequence, permission, or risk; removes informed choice; or uses coercive manipulation. Fix before release. |
| **P1 — Major** | Materially damages comprehension, completion, orientation, trust, value realization, or return for a meaningful share of users. Fix before release. |
| **P2 — Moderate** | Creates real friction, confusion, dilution, or missed value with a viable recovery, workaround, or limited scope. Fix in the next planned pass. |
| **P3 — Minor** | Low-impact craft, consistency, or polish. Fix when time permits. |

Assign severity from consequence, reach, and recoverability. A methodology rule violation is not automatically P0.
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
| # | Beat · touchpoint · lifecycle | Current treatment | Frequency | Significance | Stakes | Target and reason |
|---|---|---|---|---|---|---|
| 1 | <action, location, occurrence> | <observed behavior or gap> | <actual cadence> | <low/moderate/high> | <low/medium/high> | <Expected/Elevated/Net-New and deciding factor> |

## Scorecard

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Gate | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Placement | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <change, `None—already exemplary`, or fastest evidence check> |
| Proportion | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <change, `None—already exemplary`, or fastest evidence check> |
| Character | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <change, `None—already exemplary`, or fastest evidence check> |
| **Total** | **<_/12 · _._/4>** | — | **<final band and exact sum>** | <deciding criterion or ceiling in one short phrase> |

**Comparison:** <strength to preserve · device-specific cost or gap · comparable before → after by device with reason, or validation needed>

## Net-New moments (ranked, up to three)
- **At:** <screen · flow · state · lifecycle · device> — <preserve or propose, what changes, feeling before → after, why here over the best alternative, evidence and constraints>

## Elevated moments
- **At:** <screen · flow · state · lifecycle · device> — <preserve or propose, specific treatment, feeling before → after and why it earns attention>

## Creative directions
**Moment:** <beat and target, baseline and common test>
- **Refined** — <trigger, experience, benefit and cost>
- **Unexpected** — <different mechanism, benefit and cost>
- **Distinctive** — <product-specific mechanism, benefit and cost>
- **Pick** — <recommendation, tradeoff, shared safeguards, test and reversal condition>

## Issues (most severe first)
- **[P0–P3 · beat <n> | off-path restraint · <device scope> · <evidence strength>]** **At:** screen: <exact beat/touchpoint> · flow: <named path or transition> · state: <exact app state> · lifecycle: <exact occurrence>. <Name>—<observation and consequence>. **Fix:** <fix>.

## Kept Expected, on purpose
<beats kept standard and the strongest reason—convention, frequency, stakes, already-sufficient craft>

## Next
- **Now**: **At:** screen: <exact beat/touchpoint> · flow: <named path or transition> · state: <exact app state> · lifecycle: <exact occurrence> · <first treatment—or required readiness handoff>
- **After it lands**: **At:** screen: <exact beat/touchpoint or `not shown`> · flow: <named path or transition or `not shown`> · state: <exact app state or `not shown`> · lifecycle: <exact occurrence or `not shown`> · <next justified treatment, or `None`>
- **Hand off**: **At:** screen: <exact beat/touchpoint or `not shown`> · flow: <named path or transition or `not shown`> · state: <exact app state or `not shown`> · lifecycle: <exact occurrence or `not shown`> · <isolated screen structure → Focal; isolated path/navigation → Compass; isolated relationship leak → Flywheel; one cross-owner decision → Shape; `None` if ready>
```

### Filling the template

- **The path** includes all consequential beats, including Expected. State actual cadence where known. Use `not shown` with the fastest check for gaps in evidence. A prospective target remains conditional where context is missing.
- **Net-New and Elevated moments** can be empty. Keep the heading and give the strongest reason for restraint. A first encounter may deserve a different choice than the repeat. Avoid counting a single reveal across multiple screens as separate moments.
- **Creative directions** covers the leading open opportunity per eligible tier. Reuse locators from the lists. Make the comparisons specific enough to try side by side. If all decisions are settled or deferred, say why.
- **Issues** contains only supported P0–P3 problems. If there are none, say so. An optional experiment can belong in **Next** even for an exemplary product. For Deferred readiness, place the upstream repair first and keep further investment conditional.
- **Coverage and Basis** name only states and occurrences actually observed or walked. An unsupported gate gets `N/E—insufficient evidence` and a check, even when readiness is Ready. A missing variant alone does not make a gate N/E.
