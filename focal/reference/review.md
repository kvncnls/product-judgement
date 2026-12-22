# Focal Audit—the three-discipline formal review

Use this guide only for an explicit `audit`, scorecard, comparison with a prior score,
or Product Judgement's orchestrated audit. Review the screen from the
person's task. Check the requested concern, then look for a more consequential
obstacle to the same outcome. A request about visual clutter can expose a
missing action or a misleading choice. Lead with what the evidence shows
someone could miss or do by mistake. Explain the first repair through its
effect on that task and name what should keep working. When the design works,
explain why. Ordinary `review` is unscored and should not use this contract.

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

- **Screenshot / image**—read it, critique what you see. The common mode for design review.
- **File path (JSX/TSX/HTML/Vue/Svelte)**—read it, mentally render the layout, critique structure and prescribed styles. You can't see pixels, so qualify visual claims.
- **Live URL**—if browser automation is available, open the page; otherwise fetch markup. If the request names several screens, return one complete scorecard per screen, and say plainly that the path between them is Compass's.
- **A description**—walk the stated screen and its states. Label the source and name the fastest check for consequential claims. Treat details omitted from a partial account as unknown. Only claim an element is missing if the evidence covers where and when it should appear.

## Step 0—Notice, frame, and name the intent

Before taking cues from the layout, describe the outcome a person needs in this situation and the observable sign of success. Separate the user's job, the screen's contribution and any stated business goal. Identify what the brief requires, what people actually did and what you inferred. A supplied task sets scope. It cannot establish usage frequency, motivation or comprehension. If sources disagree, preserve the conflict and say what would resolve it.

Derive the necessary information and actions, including consequential exceptions, from that goal. Then inspect what the interface offers. Read labels verbatim and describe only observable presentation. Skip decorative regions unless they interfere with the task.

Then frame, in one or two sentences each:
- **What is this?** App type, screen purpose, target user.
- **What's the user's state?** Anxious, rushed, casual, distracted, one-handed? A checkout under time pressure demands different care than a Sunday-morning feed scroll. Label it as a hypothesis when the context is inferred.
- **Which app state and lifecycle moment is this?** Name the rendered state—default/full, loading, empty, partial data or failure, error, success, expanded, permission-denied, interruption, or recovery—and when it occurs—first run, setup, recurring use, re-entry, or post-action. If the artifact shows several variants, inventory them. If it does not, mark material states `not shown` rather than assuming them.
- **What's the bar?** Use an evidenced, relevant comparator when available and name the specific advantage. Otherwise compare with the user’s existing way of doing the task. A notes screen is judged against Apple Notes and Bear; a dashboard against Linear, Stripe, and Vercel; a checkout against Stripe and Shop Pay. Ask: *what would the best-in-class product in this category do here?*
- **The register.** Classify it by walking the decision tree in **Scope and register** in [SKILL.md](../SKILL.md)—take the first match, and don't re-derive the categories here. This sets how the gates should be read; see *Adjust for register* below.
- **The methodology lens.** State the screen's apparent **organizing intent** in one sentence, then name its apparent **action model**: one primary action, an inherent co-equal set, ranked routes, or content-led exploration. On a task screen, an "and" fails only when it joins independently completable outcomes; multiple primary-weight actions fail only when they compete rather than form an inherent binary or dual-mode set. For a hub, the intent is *routing*; for exploration, *browsing one coherent content space*.

## Locate every finding

Before scoring or suggesting a change, build a four-part implementation locator. Every issue, Top move, Next item, and handoff must carry the same locator:

1. **Screen**—the exact screen, region, or control.
2. **Flow**—the named journey or transition that reaches it, or `screen-local` when no cross-screen path is involved.
3. **State**—the rendered UI or system condition, not the user's emotion.
4. **Lifecycle**—the moment in use or relationship: first run, setup, recurring use, re-entry, post-action, or another specific moment.

Use the narrowest defensible locator. `Contact detail · screen-local · empty state · first visit after contact creation` is actionable; `CRM screen` is not. If any locator field is not evidenced, write `not shown` and name the fastest validating check in **Coverage** or **Basis**—do not invent behavior.

## Adjust for register

Read the gates through the register you classified in Step 0. The disciplines still apply; their targets move. Scoring a hub or feed by task-screen rules produces false failures.

- **Task**: score exactly as the gates describe.
- **Hub**: the organizing intent is *routing*. Do **not** penalize many destinations under Gate 1 or Gate 2. Apply the chunk diagnostic *per group and per row*, not to the total destination count. Score IA on whether destinations form a coherent, grouped space, and VH on whether the likely next route or leading group is easy to find. A hub flattened to one action scores *worse*, not better.
- **Exploration**: abundance is the point. Do **not** penalize many items under Gate 1 or Gate 2. Apply the chunk diagnostic *per item*—to the facts or decisions inside a row or card, not to item count. Score VH on whether one coherent content field dominates and chrome recedes; a single primary action is not expected.
- **Task-overloaded**: score by task rules and flag the overload as the leading Gate 1 issue.
- **Audience:** weigh expertise. The working-memory budget is ~4 *chunks*, and experts read dense displays as a few learned groups. Don't score a pro tool's dense panel as overload if its users chunk it; do score a novice or first-run screen strictly. Density is a function of who's reading it.

**Section intent.** Connect each meaningful section's local job, facts and actions to the screen's purpose. An activity log can support exploration inside an approval task. Judge its density by the facts needed together. Label inferred intent. If a plausible alternative changes the judgment, state what would change, give the quickest check and withhold only the unsupported judgment.

**Changes in role or state.** When the job, authority or affected scope changes, reassess what leads, which actions are available and how the change is conveyed. For instance, after a partial import, the goal may shift to retrying only the failed rows. Compare before and after where evidenced. Describe differences alongside the original finding, keeping one screen scorecard per device.

## Decision clarity across the three gates

Run an **unscored comprehension check** per device. Can a first-time user explain what this is, identify what to do and predict what will happen? Record Pass, Fail or N/E independently for each question with evidence. If only the person's prediction was tested, leave purpose and action N/E. With only design or implementation evidence, mark all three N/E. A contradiction between a label and its effect still supports a design finding.

Check density, keyboard focus and reading order on desktop. Check stacking, truncation, reach and disclosure on mobile. If a consequential mismatch is evidenced, the band cannot exceed **Solid** even with strong presentation scores. Keep the raw dimensions and any stricter ceiling. Unknown comprehension goes in coverage and carries no automatic penalty.

Trace a consequential decision in depth. When testing with a person, give them a realistic goal without naming the control. Observe what they try first, ask what they expect to change and for whom, then compare the prediction with the actual result and receipt in a safe test. Otherwise propose the check. For example, “Get report” could suggest immediate delivery where “Request report” describes a handoff. Distinguish one person's expectation from a pattern across users. Try a long translated label, missing value or keyboard-only path when relevant.

## Compare affordances with signifiers

**Start from the need.** For each required outcome, find a usable route for this role, state and input. Consider alternatives and automatic behavior. A missing button alone proves little. Report a missing capability only when the requirement and absence of a suitable route are both verified in scope. Distinguish a supported action with no perceptible cue, a route that fails on one input, and an intentional restriction. For a restriction, check whether the person understands the limit and can take any appropriate next step.

**Work back from the interface.** Which goal does each relevant control serve? Include secondary actions and static elements that look actionable. Compare repeated controls' labels, styling, icons and state cues before grouping them. Locate exceptions.

**Check ownership when contexts overlap.** Read the control in its surrounding group. Whose action does it appear to be, and how far does it reach? In a preview, distinguish what the viewer can change from what the person shown can do. If authority is unknown, say what to check.

Weigh local cues as well as the outer frame. When a distinct group already identifies the tool and its scope, keep it there unless another cue or observed behavior contradicts it. Nesting alone is no defect. Without a user trial, describe what the design communicates and leave comprehension unverified.

Compare the required scope, the scope suggested by the design and the verified effect. If the action works as needed but looks misleading, name the cue and the mistaken conclusion it could invite. If the cue fits the task but the action changes too much, correct the behavior. Preserve any independent choices the person needs. Test that what should stay unchanged actually does.

Keep three kinds of evidence distinct.

- **Signifier.** What suggests an action, its availability and its target? Compare the visible label with the accessible name and state.
- **Perceived affordance.** What did a person say or try? Label a likely interpretation as a hypothesis when untested. A failed attempt alone cannot establish why it failed.
- **Actual affordance.** What could that person activate and complete? Compare the apparent hit area with the active area. Verify which item, account, selection or set changed, including offscreen items. Compare the resulting state and feedback with the intended outcome. A success message alone cannot verify persistence.

**Check interaction where relevant.** For each supported input, test discovery and operation, including alternative ways to drag, resize or reach scrollable content. With pointer or touch, check adjacent targets, accidental activation, cancellation and recovery. Check keyboard order, visible focus, opening and dismissal, and focus after a reveal, error or return. Check states such as selected or disabled without relying on color alone. Inspect accessible role, name, value, state and relationships. Verify status and error announcements with the relevant assistive technology before claiming they work. A hover cue or accessible name alone cannot establish operability.

Separate **visible** cues from **verified** behavior. A screenshot can show inconsistent styling or a missing visible cue. It cannot prove activation, focus, scrolling, persistence, success, failure or what people understood. Mark unknown behavior `unverified` or `not shown`, name the quickest check in the affected state and input, and keep it out of defect counts and scores. Report actual gaps in coverage even if the visible cues look clear.

**Score only a supported rubric cause.** Use **Information Architecture** for what choices belong together and how their meaning, scope or grouping is conveyed, **Progressive Disclosure** for a relevant option or decision context that is hidden or deferred, and **Visual Hierarchy** for the weight, order or actionability of choices already on the screen. Apply at most one row per cause. No section scores, affordance points or checklist deductions.

A verified failure can fall outside all three rubrics. For example, a clearly labeled, correctly ranked button may ignore keyboard activation. Record the issue and severity, identify any blocked path and apply the existing release rules. When no rubric anchor fits, omit the discipline tag on that issue and leave the three scores unchanged. A verified inability to complete the core job on a supported input is a P0 even with a strong scorecard.

An archive button promises to affect selected rows but its handler archives every row. If correcting the handler resolves the mismatch, report an interaction failure. A misleading label belongs under IA. A serious consequence can change severity, comprehension or readiness without another deduction.

## The three gates

Run each gate in turn, in the order the disciplines apply. Each produces a 0–4 score when its rubric is supported, with the specific findings behind it; use `N/E—insufficient evidence` when the artifact cannot support that dimension.

### Gate 1—Information Architecture

*What belongs on this screen, and how is it organized?*

- Apply the **one-sentence test** to the actual content. Write *"This screen exists so the user can ___."* Look for independently completable outcomes competing on a task screen. Approving a valid invoice and returning a disputed one can serve the same decision.
- Apply the [day-one question](../SKILL.md#information-architecture) even without feature history. Look for duplicated decisions, repeated input or related actions scattered across sections. Explain the material difference in the **Information Architecture** row. A simpler alternative alone establishes no defect. Check the proposed fix against both the familiar task and the new capability, including shortcuts, accessibility and recovery.
- Identify the **action model** and test it against the register. On a task screen, multiple primary-weight actions usually signal competing intents unless they form an inherent binary or dual-mode set. On a hub, ranked routes are expected; in exploration, the content field leads.
- Check **grouping and labeling**: are related things together? Are labels in the user's words or in system jargon?
- Check whether the screen **infers recognizable input before asking for classification**. Does it show the interpretation, allow correction, and retain a fallback when ambiguity remains?
- Check whether **decision-critical context stays at the decision surface**: history, status, price, and consequence should not require a context jump or memory bridge.
- Check for the **memory bridge**: does any decision require a fact only shown on an earlier screen?
- Check for **orphan content** and **data-model-shaped structure** (organized for the database, not the user's intent).

| Score | Criteria |
|-------|----------|
| 0 | No discernible organizing intent—a dumping ground of unrelated content |
| 1 | Multiple competing intents; structure mirrors the data model; jargon labels |
| 2 | One intent is identifiable but an independent outcome muddies it; weak grouping or a memory bridge |
| 3 | Clear organizing intent, suitable action model, sensible grouping and labels; only minor structural noise, if any, remains |
| 4 | Exemplary organization makes a demonstrably difficult set of related decisions unusually easy to navigate; explain the specific structural choice and its benefit beyond ordinary clear intent, grouping, and labels |

### Gate 2—Progressive Disclosure *(anti-overload)*

*Of what belongs, is the right amount shown now?*

- At the busiest decision point, **count independent chunks in working memory** as a diagnostic starting point. About four unfamiliar chunks can be a useful task-screen probe, but it is not a universal pass/fail line, and no row or card count is one either. Judge familiarity, stakes, grouping, device, content length, and whether each item changes the decision before calling the screen overloaded.
- Check whether the screen **minimizes decisions without withholding evidence**. Technical detail can remain available for trust, verification, or expert use without making every user interpret it before proceeding.
- Check the **disclosure triage**: is anything shown that should be deferred (rare options, advanced settings)? Is anything deferred that should be shown *now* (price, required fields, consequences, the task's primary action, or a control required by the register's action model)?
- Check that deferral signals **what's hidden** (a count, a clear "More") rather than reading as absence. Name the cue for each deferred thing; if you cannot find one, the content is hidden rather than deferred. A function reachable only by an uncued gesture is the worst case.

| Score | Criteria |
|-------|----------|
| 0 | Fundamentally broken—severe overload blocks the core task, or essential information is concealed in a way that removes informed choice or creates material harm |
| 1 | Major failure—a wall of options or a dark-pattern reveal hides price, a required field, or a consequence, but the core task remains technically possible |
| 2 | Some layering, but a key decision point creates material cognitive overload for its audience; or content is deferred behind no perceptible cue |
| 3 | Appropriate layering for the audience and stakes; decision-critical facts stay available and deferred content has a clear cue; only minor gaps, if any, remain |
| 4 | An unusually effective disclosure strategy resolves a demonstrated complexity or competing information need without withholding essential evidence; explain what exceeds ordinary appropriate layering |

A **buried essential** is a blocker only when it prevents the core outcome, removes informed choice, or hides material cost, consequence, permission, or risk. Otherwise assign severity from consequence, reach, and recoverability. Do not infer blocker status from the Progressive Disclosure score alone or force the dimension to `0` unless its rubric supports `0`.

### Gate 3—Visual Hierarchy

*Does weight match importance?*

Before scoring this gate, establish rendered layout or concrete style/order evidence that supports the weight ranking and control signifiers. A description that merely names a “primary action” and a details affordance establishes their intended roles, not their visual prominence. Without evidence of presentation, use `N/E—insufficient evidence` for Visual Hierarchy, describe the supported action model under IA, and omit the aggregate total. A sufficiently concrete description of layout and styles can support a score; a screenshot is not the only valid evidence source.

- Run the **squint test** on the screenshot (or describe the weight order from the code). Name #1, #2, and the groupings.
- Run the **quick-orientation probe**: on a task screen, can a first-timer identify the read-first region or next action within the first few seconds? Three seconds can be a useful test prompt, but it is not a stopwatch threshold or an automatic scoring failure. For hubs and exploration surfaces, look for a leading group or content field rather than one CTA.
- Check **weight against importance**. Do repeated treatments help people compare peers, or do they give unequal priorities the same weight? Consider the combined effect of type, icons, badges, borders and other cues. Identify what competes for attention and the consequence for the task. A familiar pattern, stylistic preference or suspected AI authorship alone never justifies a deduction.
- **When cues compete, start the fix with what to reduce.** Name the specific treatment to remove or quiet, the signal to preserve and how to check what leads afterward. If subtraction would cost someone essential context or control, explain why and choose another way to clarify priority.
- Check whether the **consequence is visible** when a decision depends on a relationship, tradeoff, or process state. A summary, comparison, preview, or visualization should clarify raw values without replacing the supporting evidence.
- Check **rank and actionability** separately. Identify what makes the main and supporting actions recognizable. Compare apparently interactive elements with available behavior evidence before calling a cue false.

| Score | Criteria |
|-------|----------|
| 0 | Flat—everything equal weight, no ranking survives a squint |
| 1 | Weak or inverted hierarchy; decoration beats function; no entry point; false signifiers competing with real controls |
| 2 | Hierarchy present but muddy; some elements miscalibrated; or a dominant action ranks first but carries nothing that reads as actionable |
| 3 | Clear hierarchy, weight mostly matches importance |
| 4 | Unusually effective ranking under a demonstrated constraint, such as competing data or a narrow layout. Explain the choice that preserves the right action and evidence beyond ordinary clarity. |

## Scoring rules

Every discipline uses the same integer anchors:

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

Score each discipline as a whole. Apply its stated caps and prerequisites. One serious failure can determine the score. Do not subtract checklist items or use hidden sub-scores, averages or half-points.

Use the observed grouping and labels for **Information Architecture**, the contents visible or deferred at the decision for **Progressive Disclosure**, and the actual ranking and action cues for **Visual Hierarchy**. Successful navigation alone leaves these questions open.

When a layer hides a needed instruction until dismissal, charge Disclosure once. If the revealed instruction is also indistinguishable from a footnote, the observed ranking warrants a separate Hierarchy deduction. If the layout beneath is unshown, leave that judgment N/E. Likewise, merging duplicate choices can resolve both their confusing labels and their competition for attention. Charge IA once unless a separate ranking problem remains.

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

The three scores for Information Architecture, Progressive Disclosure and Visual Hierarchy add up to a maximum of 12.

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

A verified consequential comprehension failure caps the Focal band at **Solid**. Keep a lower band when the component scores require it.

- If more than one independent failure sits in a discipline, score the *worst* one, then list the others as separate issues.

Dimension score, overall quality band, issue severity, critical blocker, and the **One Screen, One Clear Intent** verdict are separate. The verdict is Yes or No when the organizing intent is evidenced; use `N/E—insufficient evidence` when the artifact cannot support that verdict, with the fastest intent check. A screen can be Solid and still receive No if its organizing intent or action model is structurally unresolved. Every P0 is a blocker, but a blocker does not automatically rewrite a score to 0; a score of 0 does not automatically imply P0. Non-critical methodology failures belong in the local verdict, score, sequencing, or handoff—not in **Blocker**.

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

Lead with the highest-impact outcome and release implications across supported paths. Answer **One Screen, One Clear Intent** independently in Verdict. A screen can have a clear purpose and still be blocked. Repeat the verdict, environment and scorecard for each evaluated device. A compact side-by-side table is fine when it preserves independent rationales and coverage. Give supported but wholly untested devices one N/E row and a specific next check. Consolidate shared issues and next actions once with their device tags.

For each scored dimension state its evidence strength. Unknown or insufficient evidence for the core claim requires N/E. Only a complete in-scope scorecard earns the secondary Total row. Never put the total in the headline. Include a comparison only where the evidence allows one. Keep recommendations grounded in observed issues and omit unneeded example lines.

```
**Verdict:** <Yes | No | N/E—insufficient evidence> for One Screen, One Clear Intent · <the biggest consequence for the person using this screen, or the decisive unknown>
**Environment:** <device and viewport · input · preferences · source and limitations>

**Screen:** <what it does and how actions are organized> · register: <task | hub | exploration | task-overloaded> · audience: <novice | mixed | expert>
**Goal:** <role, situation, desired outcome, observable success and basis. Distinguish any conflicting business aim or material alternative and the quickest check.>
**Sections:** <meaningful groups, local jobs, required facts and actions, and connection to screen intent. Label material inferences and checks. Omit when the screen line suffices.>
**Flow:** <named journey or `screen-local`; if not evidenced, `not shown`>
**State:** <exact rendered or system state(s) reviewed>
**Lifecycle:** <exact user/product moment(s) reviewed>
**Context:** <the user's state in a few words> · bar: <the best-in-class comparator you judged against>
**Coverage:** <roles, inputs, states and lifecycle moments reviewed> · gaps: <material unknowns and checks, or "none">
**Basis:** <observed from a screenshot or artifact | inferred from code | tested in a prototype or live product | walked from a description | measured from product data> · confirm with: <the fastest validating check>
**Blocker:** <affected device and path, none observed or unverified>

**Comprehension:** purpose <Pass/Fail/N/E> · action <Pass/Fail/N/E> · predicted result <Pass/Fail/N/E> · evidence and any consequential mismatch

## Scorecard

**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

| Discipline | Quality | Evidence strength | Why this score | Recommended change, if any |
|---|---:|---|---|---|
| Information Architecture | _/4 or N/E—insufficient evidence | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| Progressive Disclosure | _/4 or N/E—insufficient evidence | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| Visual Hierarchy | _/4 or N/E—insufficient evidence | <Strong/Moderate/Weak/Unknown> | <evidence → consequence → rubric anchor, or evidence gap> | <supported change, no change justified, already exemplary or N/E with reason> |
| **Total** | **<_/12 · _._/4>** | — | **<final band and exact sum>** | <deciding criterion or ceiling in one short phrase> |

**Comparison:** <strength to preserve · device-specific cost or gap · comparable before → after by device with reason, or validation needed>

## Affordances
- <device · required action, even if no control exists> · <cue and scope, observed or inferred interpretation, verified result or gap for the affected role, state and input> → <fix, issue reference or quickest check>

## Issues (most severe first)
- **[P0 · <device scope> · <evidence strength>]** **At:** screen: <region> · flow: <journey> · state: <state> · lifecycle: <moment>. <Verified failure outside the score rubrics and its impact>. **Fix:** <fix>.
- **[P0 · IA · <device scope> · <evidence strength>]** **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment>. <Name>—<observation>. <impact>. **Fix:** <fix>.
- **[P1 · Disclosure · <device scope> · <evidence strength>]** **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment>. <Name>—<observation>. <impact>. **Fix:** <fix>.

## Top moves (up to 3)
1. **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment> · <highest-leverage change>
2. **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment> · <next>
3. **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment> · <next>

## Next
- **Structural** (do first): **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment> · <what changes what the screen *is*—split or merge, regroup, relabel, re-triage>
- **Executional** (after): **At:** screen: <exact screen/region> · flow: <named flow or `screen-local`> · state: <exact state> · lifecycle: <exact moment> · <what changes how it *looks*—weight, color, type, spacing, motion>
- **Hand off**: **At:** screen: <exact screen/region or `not shown`> · flow: <named flow or `not shown`> · state: <exact state or `not shown`> · lifecycle: <exact moment or `not shown`> · <isolated path issue → Compass; isolated value/return leak → Flywheel; isolated treatment → Soul; one cross-owner decision → Product Judgement; "None" if all of it is Focal's>
```

Filling it:
- **Affordances** belongs only in a full standalone audit. Report material differences and unmet needs. Group equivalent controls and call out exceptions. A short all-clear is enough for verified scope. Name consequential unknowns and the quickest check. Reference a ranked issue by name or ID for its full locator and fix. Verification gaps stay out of Issues. Under Product Judgement, use its existing findings and coverage format.
- **Coverage**—name only states and lifecycle moments the evidence actually exposes. Use `gaps` for consequential variants such as loading, error, first-run, re-entry, worst-case data, success, partial failure, permission, or recovery that were not shown or tested. If a dimension has no support for its rubric, mark that row `N/E—insufficient evidence`; a missing variant by itself does not make the dimension N/E.
- **Issues and suggestions**—repeat the issue line once per issue, and give every issue, Top move, Next item, and handoff a complete **Screen · Flow · State · Lifecycle** locator. Emit one to three Top moves, only when each names a real change; never invent filler to reach three. If no move is warranted, write `None.` Keep each locator specific enough that a designer or engineer can reproduce the state without rereading the diagnosis. `<observation>` may run two or three sentences when specificity requires it. If behavior is unknown, the next step is an evidence check; do not prescribe an implementation for the unknown condition. If nothing ranks above P3, write "None above P3." under the Issues header and keep the header.
- **Next**—structural before executional, always: polishing a screen with an unresolved organizing intent only organizes the clutter. Resolve structural items with the five-move build workflow in [build.md](build.md). Single-screen work is Focal's; if the real problem is the path between screens, hand off to Compass; if it is a lifecycle leak in activation, value recognition, or return, hand off to Flywheel. If the decision spans owners, make one Product Judgement handoff rather than several sibling calls.
- On a follow-up review, verify the original problem and check for regressions on the familiar task.
