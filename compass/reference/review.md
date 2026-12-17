# Compass Review: the three discipline flow audit

Use this reference for a `review` or `audit` of an existing flow, journey, finite task-list service, or navigation. Judge the route and its seams with evidence. Compass can report a supported finding without claiming that an unseen state exists.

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

## Input contract and modes

Use the supplied task, audience, stakes, entry points, paths and states. Identify the relevant choices, interruptions, recovery and outcome or home anchor. Mark an unseen state or transition `not shown`. A review scoped to one transition can proceed without a complete map of the product.

Use the mode that matches the evidence:

- **A described flow:** reconstruct only the narrated sequence. If the goal or journey type is uncertain, name the plausible interpretations, state which judgment changes and give the quickest check. Continue with supported findings. Ask a focused question only when necessary to proceed in a standalone review.
- **Screens or screenshots:** read the selected screens in order and judge the transitions they actually show. Screens prove visible structure and selected seams; they do not prove persistence, validation, timing, permission, or lifecycle behavior that is absent.
- **Clickable prototype or live URL:** trace the route, branches, Back, refresh and a relevant deep link. Check save, re-entry, error and submit states safely in a sandbox or simulation. Stop before any unauthorized live effect. Identify the last verified event and what remains untested.
- **Codebase:** inspect routes, state transitions, validation, persistence, permissions, expiry, revalidation, and re entry before making a claim. Treat code as evidence of behavior only where the path and state are reachable or otherwise verified.
- **Finite task-list service:** model a finite outcome composed of independently completable tasks. Capture the task hub, task names and statuses, user chosen order, task detail → hub returns, Save and return behavior, final review and submit, and any task dependencies or permission gates. Do not force this journey into a linear screen count.

## Step 0: frame and inventory the journey

Start with the person's job before following the provided route. Separate the desired outcome, the product's responsibility and any business target. Distinguish a stated requirement from observed behavior and an inferred goal. Use the brief, research, support reports or usage data where available. If sources conflict, name the disagreement. A click, conversion or exit alone cannot tell you why someone acted.

Name, in one or two sentences each:

- **The journey:** what observable result would meet the goal, or what the person is exploring and where home is. Separate independent jobs. Keep alternative resolutions of one decision together.
- **The user:** role, trigger, stakes and prior context. For materially different entries, compare what they expect, already know, have completed and are permitted to do. Check the actual prerequisites for each path.
- **The covered states and lifecycle paths:** only conditions walked or shown, such as default, loading, validation, retry, permission, Back, refresh, branch change, task order, save and return, interruption, re entry, deep link, review, or final submit.
- **The bar:** the best in category journey used as a comparator, when one is known.

For each required goal or exception, look for a route from the relevant start. Then ask which need each step serves, including protection and informed choice. Read route and retreat labels verbatim, record what carries over or must be repeated and note where the immediate goal changes. For a task list, count task work and hub visits without assuming a fixed order.

Use this compact inventory as working notes. Group equivalent transitions. Locate a verified missing route at the last reachable decision or entry point.

| Goal and entry | State and lifecycle | Cue → destination or result | Next evidence check |
|---|---|---|---|
| <role, need and starting point> | <state · lifecycle> | <expected vs evidenced route, change, exit or gap> | <fastest check, or `none`> |

Include only states appropriate to the actual flow. A task list usually needs task status, task detail → hub, order freedom, save and return, and final review → submit; a linear checkout may need payment retry and confirmation instead. Do not turn an exhaustive state checklist into a requirement.

**Decide what the evidence establishes.** A route can be present but poorly signposted, unavailable to one supported input, intentionally restricted for a role or simply outside the sample. Before reporting a missing route, establish both the requirement and the absence of a viable path for that role and context. Check alternate entries, existing service channels and automatic handling where relevant. An unshown link or one missed attempt establishes neither absence nor intent. Keep unresolved cases in Coverage with a targeted check.

### Evidence and N/E policy

<!-- BEGIN SHARED: evidence -->
Use `N/E—insufficient evidence` when the available artifact cannot support a dimension's rubric. A missing variant does not automatically make the whole dimension unevaluable. Report supported findings and the next evidence check; do not convert unknown behavior into a defect, an implementation recommendation, or a score. If any required dimension is N/E, omit the native total, average, band, and weakest-dimension ceiling.

Before assigning `0`, `1`, or `2`, identify the observed condition that meets the negative rubric anchor. “Not shown,” “untested,” and “unknown” cannot supply that condition. If an essential part of the dimension is unsupported, use N/E rather than a lower score as a substitute for uncertainty. Supported strengths can still be described without a number.
<!-- END SHARED: evidence -->

If a dimension has enough evidence to judge its rubric, score the supported behavior and put the unshown variants in **Coverage** or **Basis**. If the evidence cannot support its rubric, mark only that row N/E and name the behavior needed to evaluate it. Never create an issue, fix, or score from a missing state. For an unseen behavior, the next action is an evidence check, not an implementation recommendation.

Check the evidence needed by each discipline before choosing its integer. A position cue supports an Orientation strength, but not a whole-discipline score when retreat or home is essential and unknown. Named stages establish the advertised journey shape; Path Economy needs the actual actions, hops, and consequential commitments, supplied through a sufficiently concrete description, code, or a walked path. Continuity needs evidence of what crosses a relevant seam. Describe supported strengths without a number when these essentials are absent; do not treat an unshown problem as proof that the path is lean or safe.

## Locate every finding

Every issue, Top move, Next item, and handoff carries the same four part locator:

1. **Screen**: exact source, destination, entry point, or transition seam.
2. **Flow**: named journey and transition.
3. **State**: exact interaction or system condition.
4. **Lifecycle**: exact journey moment, such as first run, returning completion, interruption and re entry, recovery, or final submit.

Use the narrowest defensible locator supported by the evidence. If one field is not evidenced, write `not shown` and name the fastest validating check in **Coverage** or **Basis**. Do not fill an unknown locator with a guessed behavior. The rule is simple: do not invent behavior.

## Adjust for journey type

Classify with the decision tree in [SKILL.md](../SKILL.md), taking its first match. The journey type changes what counts as progress and recovery:

- **Linear:** one path to one outcome. Make the outcome and remaining work legible with a cue that fits the journey; a counter is optional. Back and exit should preserve safe state.
- **Branching:** a choice sends the user down a distinct sequence. Check the branch label, how to switch and whether each required choice has a viable path. Progress can differ by route.
- **Task-list:** a finite service has a task hub, independently completable tasks in user chosen order, returns to the hub, and one final review or submit outcome. Task statuses and the completion condition can orient the user; a linear step counter is not required. Judge Save and return, expiry, permission, stale-data revalidation, and recoverable re entry only when the service needs or exposes them.
- **Hub-and-spoke:** a center → detail → center loop. The hub is home and the return route must be explicit; a progress counter is not required when there is no endpoint beyond the loop.
- **Open ended:** browse, search, or explore without a fixed completion event. Judge position and home; do not penalize the absence of a progress indicator or invent a finish line.

An optional step that rejoins the same path remains linear. A drill down inside a longer journey remains part of that journey. A task list is distinct from an unbounded hub because its task set and final outcome are finite.

## Gate 1: Orientation (load bearing)

*Can the person choose a promising route, tell where they are, understand what remains when bounded, and retreat, get home or leave?*

- Run the drop test on each evidenced screen and seam, applying only the questions that fit its journey type.
- Check information scent before entry and at material forks. Compare labels and neighboring choices with the destination, object and state actually reached. Can someone recognize a wrong turn and get back? In a task test, give the goal without naming the route. Observe the first choice, ask what they expect, then compare with the landing. Without a test, distinguish your interpretation of the cue from user perception.
- Check that the outcome and remaining work are legible through an appropriate cue: named stages, task statuses, a checklist, a stable count when meaningful, or location and home. A named three stage stepper can be valid without a numeric counter.
- Check branch identity, the task hub and return route, or the home anchor as applicable. Browser Back can be sufficient when history is expected, discoverable, and state safe.
- Check a platform appropriate retreat and an escape from every owned bounded flow, modal, success, and error state that is shown. Do not demand duplicate controls that add no clarity.
- Hunt for dead ends. A screen the user can reach but not leave is a bug, not an assumed state.

| Score | Criteria |
|-------|----------|
| 0 | No recovery exists—a true dead end, or a flow the user cannot leave from any screen |
| 1 | A way out exists but is hidden or unlabeled; or progress is hidden and the drop test fails on a key screen. Browser Back alone is a failure only when the product owns a bounded flow, history is unsafe or surprising, or the retreat is absent from the screen's default state, reachable only by hover or gesture. A retreat that *wipes work* is Gate 3's, not this gate's |
| 2 | Orientable, but one applicable answer—where-am-I, what-remains-when-bounded, or how-to-retreat/get-home—is weak or absent at a step |
| 3 | Clear position, platform-appropriate retreat/home, and exit throughout; minor signposting gaps |
| 4 | At every step the user knows where they are, what remains when bounded, and how to proceed, retreat, get home, or escape—the journey-appropriate drop test passes everywhere |

A failed drop test is not automatically release-critical: assign severity from consequence, reach, and recoverability, and reserve blocker status for a key state where the user cannot orient, proceed, retreat, or recover.

## Gate 2: Path Economy

Evaluate cognitive work, physical effort and input switching, waiting and uncertainty, error recovery and accessibility separately for the same task. On desktop check the keyboard path, shortcuts and pointer travel. On mobile check reach, the on-screen keyboard, gestures, interruption and recovery. Report observed differences, even when a pair of scores is equal.

When a supported audience cannot complete the core task using its input method, record **P0** on that path, even if another method succeeds. A keyboard-only user who cannot reach Submit has a blocked path. A recoverable detour is a different finding. Name the affected route and score its root cause. An untested input is a coverage gap.

*For this journey type, is this the least needless effort without cutting protection?*

- Compare the current path with a credible alternative for the same job. Observe the heaviest decision, repeated entry, scrolling, forced input switches, waits and rework. Check keyboard-only completion from trigger through correction to focus return, plus touch and pointer where applicable. Record what was exercised. Avoid inventing times or adding unlike costs into a single number.
- Check route availability before optimizing length. Can the person satisfy the prerequisites from this entry? When the common route is unavailable, verify whether an alternative actually serves the same goal and audience. Include the cost of finding and using it. Check returning users for repeated setup and preserve required permission or freshness checks.
- Count the honest work. For a task list, include task completion and the hops through the hub, but respect user chosen order and do not invent one canonical route.
- Merge redundant screens and round trips where the result remains comprehensible. Defer screen density questions to Focal.
- Infer or default only safe, useful values. The inferred value and its source or meaning must be visible and correctable; provide a manual route when confidence is low.
- Confirm financial, identity, permission, legal, security, destination, quantity, destructive, or otherwise consequential values before commitment.
- Keep protective work. Hiding cost, risk, permission, consequence, or a required confirmation is a dark pattern, not economy.

| Score | Criteria |
|-------|----------|
| 0 | The path cannot be completed as designed—branches that dead-end, or a required step the user cannot satisfy |
| 1 | Completable but burdened by major avoidable effort or switching, a setup wall before first value, or a "shortcut" that hides cost or skips protection |
| 2 | A material but recoverable burden, such as unnecessary re-entry or an avoidable detour with an accessible alternative |
| 3 | Lean, purposeful path with protection intact; only minor opportunities, if any, remain |
| 4 | Unusually effective reduction of effort for a demanding task with protective checks and recovery intact. Name the comparison |

## Gate 3: Continuity

*Do context and state survive the seams between screens?*

- Check for a memory bridge. Within the same process, previously entered information that is required again should be visible or available to select, subject to essential, security, and invalid-data exceptions. See [W3C's Redundant Entry guidance](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html); it does not require storage between sessions.
- Test state on Back and refresh where those transitions are exposed. Back is a retreat, not a reset, when retaining that state is safe.
- Treat cross session save and return as conditional. Evaluate whether the service safely and permissibly stores the data, tells the user what is retained and when it expires, applies the authentication and authorization appropriate to the data and service at re entry, revalidates stale or consequential data, handles revoked access or conflicts, and offers a recoverable re entry path. Do not make “return tomorrow resumes everything” a universal requirement.
- Trace a slow submit, a known failure and a lost response where relevant. Does the user know what happened, what is safe to retry, and how to check without triggering a duplicate? Verify whether cancellation stops the work or only dismisses the UI. Mark unseen guarantees unknown. Use simulated requests for consequential tests.
- Test deep links, notifications, and search results where shown. They should land in context rather than at an unrelated start screen.
- Check whether consecutive screens keep the same object, anchors, and mental model.
- At a change of direction, compare the old and new goals. Can the person revise a choice, pause or decline without an unintended commitment? Verify which work survives and which choices need reconfirmation. Separate an observed informed exit from a forced dead end. Leave unexplained abandonment unresolved.
- Follow the result as far as the evidence and product responsibility extend. Compare the promised outcome with the last confirmed state for the same object. For a handoff, identify what the receiver accepted, who acts next, the status or return route and how to recover from delay, refusal or a lost response. A receipt can prove submission while fulfillment remains unverified. For open-ended exploration, check the return or chosen exit.

| Score | Criteria |
|-------|----------|
| 0 | The seams break the task through avoidable context or state loss, broken entry points, or unrecoverable re-entry |
| 1 | A memory bridge on a key step, or a "resume" that resets |
| 2 | Mostly continuous, but one transition drops context or state |
| 3 | Context and permitted state carry dependably across the evidenced seams; only minor roughness, if any, remains |
| 4 | Context and permitted state carry dependably across relevant seams and entry points; expiry, security-driven reset, and recovery remain understandable and effective |

## Scoring rules

Goal and route checks supply evidence for the existing three disciplines. Attribute each cause once. Use **Orientation** for misleading route cues, **Path Economy** for an unusable required path or avoidable detour, and **Continuity** for context lost during a switch or handoff. A second Compass deduction needs an independent failure that survives the first fix. For example, a misleading route label may cause extra hops. Count that once under Orientation unless unnecessary work remains after the label is fixed.

If a supported audience has no viable way to complete its core job, record P0 regardless of the total. A recoverable wrong turn is different. Use the anchors for numeric effects. If a confirmed failure falls outside the three rubrics, record its consequence and owner without a discipline tag or score deduction. Keep later results outside the product's responsibility separate from the release judgment.

Every discipline uses these shared integer anchors:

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

Score each evaluable discipline holistically against its local rubric. Do not use hidden sub scores, checklist subtraction, averaging, or half points; let one severe material failure determine the score when the rubric warrants it. A score row must show **evidence → consequence → rubric anchor → next-point change**. A `2` says what works and names the material weakness; a `3` names a supported remaining gap or says `None justified by the evidence` rather than inventing a change to earn `4`; a `4` explains why the discipline is exemplary and says `None—already exemplary` in the next point field. When more than one independent failure sits in a discipline, score the *worst* one, then list the others as separate issues.

For an N/E row, explain why the available evidence cannot support that rubric and name the fastest evidence check. Do not award credit, invent failure, or propose implementation for unseen behavior. A missing variant can remain in **Coverage** while the supported dimension is scored.

The three scores for Orientation, Path Economy and Continuity add up to a maximum of 12.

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

The Never Lost verdict is separate from the total. Use **Yes** only when every applicable, evidenced step passes; use **No** for an observed break; use **N/E** when the outcome or the relevant drop test cannot be judged from the evidence. A true dead end on the core path is a blocker. The rule remains: a blocker does not automatically rewrite a score to 0; a score of 0 does not automatically imply P0. Non-critical methodology failures belong in the local verdict, score, sequencing, or handoff—not in **Blocker**.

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

For each scored dimension state its evidence strength. Unknown or insufficient evidence for the core claim requires N/E. Only a complete in-scope scorecard earns the secondary Total row. Never put the total in the headline. Include a comparison only where the evidence allows one. Keep recommendations grounded in observed issues and omit unneeded example lines.

```text
**Verdict:** <No | Yes | N/E> · <the single biggest break or evidence gap, one phrase>
**Environment:** <device and viewport · input · preferences · source and limitations>

**Flow:** <name> · type: <linear | branching | hub-and-spoke | task-list | open-ended> · audience: <novice | mixed | expert>
**Goal:** <role, trigger, intended outcome and basis. Include a competing business aim or material alternative only when relevant.>
**Routes:** <relevant start and prerequisites → cue and expected destination → observed landing, alternative, change of course, deliberate exit or gap>
**Outcome / anchor:** <promised vs confirmed result, remaining work, owner and status check, or exploration intent and home>
**Screen:** <source and destination screens or exact seam reviewed>
**State:** <states and transitions actually reviewed>
**Lifecycle:** <exact journey moment(s) reviewed>
**Context:** <the user's state in a few words> · bar: <relevant supplied convention or comparator, or not provided>
**Coverage:** <journey states and lifecycle paths actually reviewed> · gaps: <material paths not shown or tested, or "none">
**Basis:** <observed from a screenshot or artifact | inferred from code | tested in a prototype or live product | walked from a description | measured from product data> · confirm with: <the fastest validating check>
**Blocker:** <affected device and path, none observed or unverified>

**Effort:** cognitive · physical and input switching · waiting · recovery · accessibility. Name the costliest evidenced transition and any unsupported checks.

## Scorecard

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Discipline | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Orientation | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <smallest concrete change, `None—already exemplary`, or next evidence check; no implementation for unseen behavior> |
| Path Economy | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <smallest concrete change, `None—already exemplary`, or next evidence check; no implementation for unseen behavior> |
| Continuity | <_/4 or N/E—insufficient evidence> | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or N/E reason> | <smallest concrete change, `None—already exemplary`, or next evidence check; no implementation for unseen behavior> |
| **Total** | **<_/12 · _._/4>** | — | **<final band and exact sum>** | <deciding criterion or ceiling in one short phrase> |

**Comparison:** <strength to preserve · device-specific cost or gap · comparable before → after by device with reason, or validation needed>

## Issues (most severe first)
- **[P0 · Orientation · <device scope> · <evidence strength>]** **At:** screen: <source/destination screen or seam> · flow: <named flow and transition> · state: <exact state> · lifecycle: <exact journey moment>. <Name>—<observation>. <impact>. **Fix:** <specific change supported by the evidence>.
- **[P1 · Path Economy · <device scope> · <evidence strength>]** **At:** screen: <source/destination screen or seam> · flow: <named flow and transition> · state: <exact state> · lifecycle: <exact journey moment>. <Name>—<observation>. <impact>. **Fix:** <specific change supported by the evidence>.

## Top moves (up to 3)
1. **At:** screen: <source/destination screen or seam> · flow: <named flow and transition> · state: <exact state> · lifecycle: <exact journey moment> · <highest-leverage evidenced change>
2. **At:** screen: <source/destination screen or seam> · flow: <named flow and transition> · state: <exact state> · lifecycle: <exact journey moment> · <next evidenced change>
3. **At:** screen: <source/destination screen or seam> · flow: <named flow and transition> · state: <exact state> · lifecycle: <exact journey moment> · <next evidenced change>

## Next
- **Structural** (do first): **At:** screen: <source/destination screen or seam or `not shown`> · flow: <named flow or `not shown`> · state: <exact state or `not shown`> · lifecycle: <exact journey moment or `not shown`> · <evidenced structural change, or the next evidence check when unseen>
- **Executional** (after): **At:** screen: <source/destination screen or seam or `not shown`> · flow: <named flow or `not shown`> · state: <exact state or `not shown`> · lifecycle: <exact journey moment or `not shown`> · <evidenced presentation change, or the next evidence check when unseen>
- **Hand off**: **At:** screen: <source/destination screen or seam or `not shown`> · flow: <named flow or `not shown`> · state: <exact state or `not shown`> · lifecycle: <exact journey moment or `not shown`> · <isolated screen hierarchy → Focal; isolated relationship leak → Flywheel; isolated expressive treatment → Soul; one cross-owner decision → Shape; `None` if all of it is Compass's>
```

Use `None.` under **Issues**, **Top moves**, or a **Next** item when no evidenced item is warranted; do not add filler. For a single-screen hierarchy problem, route it to [Focal](https://github.com/kvncnls/product-judgement/blob/main/focal/reference/review.md). Re-run after an evidenced fix when the user requests a follow-up audit.
