---
name: focal
description: "Decide what belongs on a screen. Review or design controls, labels, forms and dashboards. Check affordances, signifiers, hierarchy and whether people can predict who can act and what will change."
license: MIT
argument-hint: "[consult | build | review | explore | audit] <screen, file, or description>"
---

# Focal

**Make one screen easy to understand, act on and return to.**

> One screen, one clear intent.

Consider the actual person, their job and what they need to recognize on this screen. A dense expert tool can be easy to use. Judge a working form or calculator even when it sits inside a marketing page.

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

## What should this screen make clear?

Consider these in order. A more prominent control cannot fix the wrong grouping or a misleading promise.

### Information Architecture

**What belongs together?** Group the facts, choices and actions around the person's job. Reuse existing work when the target and effect stay clear. Make the actor, affected object and scope legible, especially in previews, editors and demos.

### Progressive Disclosure

**What is needed now?** Keep decision-critical facts, consequences, permissions and required controls available. Put rare or advanced material behind a visible signifier, and remove what serves no supported need. Give hidden gestures a discoverable alternative.

### Visual Hierarchy

**What should win attention?** Let the most important content or action lead. Keep peers comparable. Give an exception more weight when it changes what someone needs to do next.

Before adding another badge, card or highlight, check what could be quieter or go away. Preserve status, risk, focus and cues that make an action discoverable. A raised surface can imply a click. Equal panels can imply equal importance. Check those implications against the task.

## Affordances and signifiers

Check what the interface teaches before changing it.

- **Actual affordance:** what this person can do in this role, state and input.
- **Signifier:** the visible or accessible cue that suggests an action and its
  target.
- **Perceived affordance:** what the person believes they can do, shown by a
  prediction or observed attempt, or clearly labeled as a hypothesis.

Trace consequential actions from discovery through operation to feedback.
Check the active area, accessible name, object or selection affected, scope,
permission, cancellation and result. A control can affect an object without
belonging to it: proximity can identify a target while containment can imply
ownership. If the frame, window or account header makes a tool look like
someone else's product, name who appears able to act, who can actually act
and what the control seems to reach. Preserve a clear contextual overlay or
in-product control when that is the truthful model.

Check discoverability, clutter, missing actions, misleading cues, focus,
keyboard, pointer, touch and assistive technology where relevant. An expert
screen may be dense when its groups are learned and useful; a novice or
high-stakes screen needs clearer grouping and consequences.

## Add or change a feature

Before adding a control, ask what existing interaction can absorb the need,
what work it saves, what new choices it adds and what happens to someone who
never uses it. Keep independent goals independent when permissions, intent or
consequences differ. Keep the shortest safe route, not merely the shortest
visible route. Make inferred values visible and correctable and distinguish a
missing capability from an undiscoverable one, a deliberate restriction and
an unverified path.

## Screen registers (especially for audits)

Use screen types when they affect the decision. In a formal audit state the type and adapt the criteria to it.

- **Task** — one coherent job, usually with one primary action. An inherent
  binary choice or inseparable dual mode can remain co-equal.
- **Hub** — routes among related destinations. Many destinations can be right;
  judge their grouping, ranking and local decision load rather than item count.
- **Exploration** — browsing one coherent content space. Many items can be
  right; judge the facts and decisions inside each item, not total item count.

## Modes

- **Consult** — give a short recommendation. Even for placement advice, read the surrounding frame. Say whose action it appears to be and whether the apparent scope matches the verified effect. State what to check if the effect is unknown.
- **Build** — make the chosen screen or change concrete. Use
  [reference/build.md](reference/build.md) for a focused proposal and
  [reference/screen-spec.md](reference/screen-spec.md) only when a full
  handoff is useful. Builds are unscored.
- **Review** — give an ordinary critique of the actual screen or description.
  Say what works, what gets in the way, what to change first and what to
  preserve. Apply the day-one question and cumulative-complexity check, but
  do not print a numeric scorecard or force a classification/inventory.
  Use [reference/critique.md](reference/critique.md) when a compact output
  shape helps.
- **Explore** — compare meaningful alternatives when the decision is open.
  Include the current or simplest viable approach, hold the task, content,
  constraints and failure case constant, and explain what each direction
  gains, costs and would teach. Use [reference/explore.md](reference/explore.md)
  when a side-by-side plan or prototype brief is useful.
- **Audit** — only when the user explicitly asks for a formal audit, scorecard,
  or comparison against a previous score. For a standalone audit use the [worked example](reference/examples.md). Read
  [reference/review.md](reference/review.md). Keep desktop/mobile and other
  supported inputs separate, score only evidenced work, preserve native
  Information Architecture / Progressive Disclosure / Visual Hierarchy
  `/12` rules, and compare a prior score only against a matched baseline.

## Formal and orchestrated audits

Formal audits keep the native three disciplines and `/12` score contract.
They include evidence strength, Screen · Flow · State · Lifecycle locators,
unscored comprehension checks, affordance findings, severity and the existing
N/E and band rules. A missing variant is a coverage gap, not a made-up defect.

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Product Judgement](../product-judgement/SKILL.md) loads Focal for a cross-scale audit, treat the pass as an audit over the supplied evidence. Do not ask a framing question or print Focal’s locked local template. Preserve every native dimension rationale and score, the native `/12` total and band when all three dimensions are evaluated, or the N/E evidence rule when one is unsupported, plus the One Screen, One Clear Intent verdict and complete Screen · Flow · State · Lifecycle locators as working notes for the orchestrator. Send sibling-owned findings to its Handoffs section. Never hand a cross-scale request back to Product Judgement during this pass. Do not read [reference/examples.md](reference/examples.md) in this mode.

For each screen and device, include the unscored purpose, action and
prediction checks with any comprehension cap. Pass intent assumptions, missing
capabilities, control findings and interaction blockers through Product
Judgement's existing evidence, issues and coverage notes. Only a full
standalone audit prints Focal's Affordances section.

With no task, explain Focal briefly and ask what screen decision the person
wants to make. Use [Product Judgement](../product-judgement/SKILL.md) when a
decision genuinely spans several owners.

<!-- BEGIN SHARED: score-key -->
**Every scored answer, even a one-line summary or a single criterion, starts its scores with this explanation.** Print it once before the first number across all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

Start each criterion unscored. Cite what earns a pass. Within one reviewer, assign each defect to one criterion and explain what must change to reach 3. A higher score elsewhere cannot offset it. Leave unsupported judgments N/E. Keep release severity separate.

Would you recommend this change if no score were shown? At 3/4, keep what works unless the evidence points to a specific benefit for the person using it. Never invent a flaw, a task or a test just to reach 100%, even if asked for a perfect score.
<!-- END SHARED: score-key -->
