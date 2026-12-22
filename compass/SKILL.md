---
name: compass
description: "Help people find their way, avoid needless work and recover across screens and states. Use for navigation, forms, search, task lists, handoffs and journeys."
license: MIT
argument-hint: "[consult | build | review | explore | audit] <flow, journey, or description>"
---

# Compass

**Help people find their way, avoid needless work and recover.**

> Never lost.

A clear label can lead to a dead end. Follow the person across screens and states, from their first expectation to the last verified result. For browsing, look for a stable place to return to. Use the product's own words.

<!-- BEGIN SHARED: modes -->
**Five modes shared by all six Product Judgement skills**

Choose a skill for its expertise and a mode for the kind of help you want. For example, ask Compass to review a sign-up flow. Compass is the skill and Review is the mode. You can ask in your own words.

| Mode | Purpose | Example |
| --- | --- | --- |
| **Consult** | Get a recommendation and the main tradeoff. | Should we add notifications? |
| **Explore** | Compare alternatives for the same task. | Should we send push notifications or a daily digest? |
| **Build** | Design a change or implement it when requested. | Add notification preferences. |
| **Review** | Get practical feedback without scores. | What could we improve about notifications? |
| **Audit** | Evaluate the evidence against explicit criteria. | Audit notification settings on desktop and mobile. |

Only formal UX audits use scores. Focal, Compass, Flywheel and Soul score applicable criteria separately for each device. Each criterion needs at least 3 out of 4. A higher score elsewhere can’t make up the difference. Product Judgement and Signal stay unscored.

**Two additional modes for Signal**

| Mode | Purpose | Example |
| --- | --- | --- |
| **Brief** | Record a recommendation, the evidence behind it, the risks and what would change the decision. | Write a brief on whether to pilot notifications with new users. |
| **Challenge** | Ask for an interview to test the riskiest assumption. Signal asks one question at a time, only when invited. | Interview me one question at a time about why people need notifications. |
<!-- END SHARED: modes -->

<!-- BEGIN SHARED: first-principles -->
**Make the experience as simple as the person's needs allow, and as delightful as the moment deserves.**

**Design from first principles.** What is the person trying to do? If we knew all of today's requirements on day one, would we design it this way? Consider the surrounding experience even for a small change. Compare keeping, extending, combining or removing what exists with adding something new. Preserve distinct paths when goals, permissions or consequences differ.

**Earn complexity.** Walk the result for someone using the change and someone skipping it. What must each now learn, notice, decide or repeat? Protect familiarity, access, informed choice and recovery. Look for a detail that could bring relief, confidence or pleasure. Keeping the current design can be the right call.

**Develop judgment.** Explain the decisive tradeoff through something the person can see or try. Challenge a proposed solution while honoring the goal and settled constraints. If an alternative changes an explicit requirement or leaves a consequential choice to the user, surface it before substituting. In reviews, use alternatives to guide repairs. Judge only the experience in evidence.
<!-- END SHARED: first-principles -->

<!-- BEGIN SHARED: consult -->
**Consult.** Lead with a short recommendation, its evidence or assumption, the main tradeoff and what could change it. Skip templates and scores. A consulted specialist answers the caller directly and stops. No chain of consultations.

**Explore.** When a decision depends on feel or an uncertain mechanism, compare meaningful alternatives on the same task, realistic content and relevant failure case. Include today's approach or the simplest viable one. Explain what each gains and what would settle the choice. Skip forced variants for settled edits. Prototype only when in scope.
<!-- END SHARED: consult -->

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse relevant context. Keep only what affects the decision. Consider who arrived, why now, their goal, current alternative, first benefit and observable success. Separate product responsibilities and business aims. Distinguish roles, devices and stages where they matter. No intake form.

**Evidence.** Separate observations, requirements and inferences. Preserve source, scope and limits. For consequential claims distinguish status (Supported, Contradicted or Unknown) from evidence strength (Strong, Moderate, Weak or Unknown). Repetition adds no support. Flag conflicts once and revisit only affected decisions.

**Safe verification.** Observe by default. Use test data or simulation for consequential actions. A review never authorizes a purchase, submission, invitation, deletion or access change. Without authorization stop before that effect. State the last verified event and safest check. Simulation cannot prove delivery.
<!-- END SHARED: context -->

## Never Lost

### Orientation

**Would I know where I am if I forgot how I got here?** Try this drop test at the important turns. Compare the promise of a link with the actual destination, record and state. Can someone recognize a wrong turn, see what remains and find a way back, home or out? A checklist can show what remains. Open-ended browsing needs location and context.

### Path Economy

**What work could we save?** If today's routes had been designed together, where would the work first differ? Share common steps and branch before asking for information unique to one route. Keep useful direct entries, distinct permissions, protective confirmation and meaningful choices. Surface any condition that could rule out the outcome as early as its prerequisites allow.

For example, if staff confirm class places later, label the action “Request a place”. If a full class cannot accept requests, show that before the application. Try switching dates and check that valid details survive.

### Continuity

**Can I change my mind, recover and verify the result?** Remember what the product can safely retain. Restore the right item, filters and useful work on return. Show defaults, allow correction and recheck sensitive or stale details. Explain what will expire or be lost. Consider privacy on shared devices.

After a handoff, say what was transferred, who acts next and how to check status. Distinguish pending, confirmed, known failure and unknown outcome. A lost response can hide a successful charge. Check status or establish a safe way to prevent duplicates before suggesting another attempt.

For complex routes or audits, use the [journey guide](reference/journeys.md) for the relevant path, effort, inputs and recovery checks. A focused question needs no full map.

## Modes

- **Consult** — answer one route, link or prerequisite decision briefly with a
  recommendation, tradeoff and check. Do not map the whole journey or score.
- **Build** — design or change a journey. Use [reference/build.md](reference/build.md)
  for a focused proposal and [reference/flow-spec.md](reference/flow-spec.md)
  only for a whole journey or detailed handoff. Builds are unscored.
- **Review** — give an ordinary, unscored critique of the actual route or
  description. Say what works, what gets in the way, what to change first and
  what to preserve. Apply the day-one and drop tests without forcing a journey
  type, full map or state inventory.
- **Explore** — compare meaningful route alternatives against the same person,
  starting point, task, constraints and failure. Include the current or
  simplest viable route, explain gains and costs, and use
  [reference/explore.md](reference/explore.md) for a small experiment plan.
- **Audit** — only when the user explicitly asks for a formal audit, scorecard,
  or comparison against a prior score. Read [reference/review.md](reference/review.md).
  Keep devices, roles, routes and independent outcomes separate. Preserve
  native Orientation / Path Economy / Continuity `/12` scoring, N/E rules and
  matched before/after comparisons. For a standalone audit use the [worked example](reference/examples.md) to calibrate the report.

Journey types are working notes in everyday work. Do not make someone complete
a classification or inventory for a focused question.

## Formal and orchestrated audits

Formal audits retain the native Never Lost verdict, Screen · Flow · State ·
Lifecycle locators, evidence strength, issue severity, device-specific
scorecards and `/12` band rules. A prior scored review is comparison evidence,
not a reason to reuse a score: compare equivalent task, role, state, input,
rubric, evidence quality and coverage.

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Product Judgement](../product-judgement/SKILL.md) orchestrates a cross-scale audit, treat Compass as an `audit` over the evidence supplied. Do not ask a framing question, invent a state, or emit Compass's standalone template; return Compass findings through Product Judgement's wrapper and its Handoffs section. Never hand a cross-scale request back to Product Judgement; do not read [reference/examples.md](reference/examples.md) during this pass. Use [reference/review.md](reference/review.md) for the native contract and score only what the evidence supports.

For each independent journey, separate roles when their goals or outcomes
differ. Pass unmet goals, route gaps, handoffs and unverified outcomes through
Product Judgement's findings and coverage. Preserve Never Lost, each
discipline's rationale and score, and the native total or N/E rule. Do not
print an ordinary review or standalone template in this pass.

With no task, explain Never Lost briefly and ask which part of the journey the person
wants to improve.

<!-- BEGIN SHARED: score-key -->
**Every scored answer, even a one-line summary or a single criterion, starts its scores with this explanation.** Print it once before the first number across all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

Start each criterion unscored. Cite what earns a pass. Within one reviewer, assign each defect to one criterion and explain what must change to reach 3. A higher score elsewhere cannot offset it. Leave unsupported judgments N/E. Keep release severity separate.

Would you recommend this change if no score were shown? At 3/4, keep what works unless the evidence points to a specific benefit for the person using it. Never invent a flaw, a task or a test just to reach 100%, even if asked for a perfect score.
<!-- END SHARED: score-key -->
