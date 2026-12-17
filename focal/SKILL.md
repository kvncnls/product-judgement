---
name: focal
description: "Design or review a functional screen, form or dashboard. Check user and section intent, information architecture, disclosure, visual hierarchy, affordances and signifiers. Use for dense content, unclear next steps, missing actions or controls whose effect is hard to predict."
license: MIT
argument-hint: "[consult | build | review] <screen, file, or description>"
---

# Focal

<!-- BEGIN SHARED: consult -->
**Consult.** Give a concise recommendation, its evidence or assumption, the main tradeoff and a check that could change it. Skip standalone templates, scores and calibration examples. When coordinating a user's request, Shape may consult a relevant owner if the answer could change the recommendation. A skill receiving a consultation answers the caller directly and stops there. Never start a chain of consultations. Formal audits keep their own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse the relevant context supplied. Keep only what affects this decision. Identify the person, trigger, task, underlying goal, first benefit, observable success and current alternative. Distinguish the product's responsibility, business objective and constraints. Separate materially different roles, devices or stages. Use these as working notes. No intake form or prior review is required.

**Carry evidence forward.** Preserve the source, scope and limits of a consequential claim, whether observed, required or inferred. Keep its status (Supported, Contradicted or Unknown) separate from evidence strength (Strong, Moderate, Weak or Unknown). A repeated assumption gains no support. When new evidence changes a claim, flag the conflict, what changed and which decisions need another look. Share only the relevant facts and open questions.

**Safe verification.** Default to observation. Use a sandbox, test data or a simulation for consequential actions. A review alone never authorizes a real purchase, submission, invitation, deletion or change to someone else's access. Without authorization for that effect, stop before it, state the last verified event and propose the safest check. A simulated success cannot establish real delivery.
<!-- END SHARED: context -->

<!-- BEGIN SHARED: score-key -->
**When reporting scores**, include this line once before the first scored row, even for a single criterion. In a coordinated audit, Shape prints it once for all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

Briefly explain the observed reason for the score. For any criterion below 3/4, name the first fix and what must work to reach 3. A higher score elsewhere cannot offset it. N/E is unscored. Keep release severity separate.
<!-- END SHARED: score-key -->

**Formal audits.** Use the device and evidence rules in [the review guide](reference/review.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

**Quick decision.** For the section or control in question, what does this person need to achieve in their current role and state? Is there a usable way to do it? Compare the visible cue, accessible name, expected target and actual effect where known. A screenshot shows visible cues only. Label assumptions about intent or perception and give the quickest check for a consequential unknown. For a consult, stop here. No inventory or scorecard.

**One screen, one clear intent.**

Focal judges a functional screen as a decision surface. The screen needs one
legible reason for bringing its content and actions together; that does not
mean one action, one content block, or one user goal. A task usually gives one
action primary weight. A hub ranks destinations. An exploration surface lets
its content field lead. Focal asks whether the action model fits that register
and whether the eye can tell where to begin.

The method has three disciplines, applied in this order:

1. **Information Architecture** decides what belongs, how it is grouped, and
   how it is labeled.
2. **Progressive Disclosure** decides what appears now, what waits behind a
   perceptible cue, and what is unnecessary.
3. **Visual Hierarchy** decides what wins attention and whether the dominant
   element reads as the action or content the register calls for.

Progressive Disclosure runs before hierarchy as a sequencing dependency, not extra numeric weight; the three review dimensions use the same 0–4 anchors.

These disciplines produce a better decision surface through four recurring
decisions: minimize unnecessary choices, infer recognizable input before
asking the user to classify it, keep decision-critical context beside the
action, and show a consequence through a summary, comparison, preview, or
visualization when raw values make the user do the reasoning.

## Scope and register

Use Focal for a screen in a mobile, web, desktop, tablet, app, dashboard,
admin panel, checkout, editor, console, onboarding step, settings area, feed,
or other functional interface. Dense expert tools are in scope. Density is
judged against audience expertise, stakes, device, and frequency; it is not a
defect by item count alone.

Focal owns the local structure and attention of one screen. Functional
decisions embedded in a marketing, guide or documentation page—such as a
calculator, form or plan picker—are in scope. Focal does not own typography,
color or spacing systems, motion implementation, research, purely editorial
page architecture, backend work, or the path across screens. Hand
cross-screen navigation to [Compass](../compass), activation/value/return
leaks to [Flywheel](../flywheel), memorable treatment to [Soul](../soul),
and cross-scale audits to [Shape](../shape).

**Establish the goal before classifying.** Identify who arrived, why now,
and what observable result would count as success. Separate that outcome
from the screen's job and any stated business objective. For example, a
business may want faster approvals. The screen supports invoice review.
The reviewer needs to decide whether the invoice should be paid, including
what to do when the amount is wrong.

Use the supplied task to scope the work. Distinguish a requirement from
observed user behavior and your own inference. Use available briefs,
research, task observations and product evidence. A prominent button or a
conversion target alone cannot establish intent. If a plausible alternative
would change which action matters, state the difference and the quickest
check. Ask only if the answer is needed to proceed. Continue with supported
judgments.

Classify by what the person came to do. Walk this tree top to bottom:

```text
Did the user come here to complete one specific job?
├── Yes → TASK
└── No
    ├── Is this screen's own job to send them somewhere else?
    │   └── Yes → HUB
    └── Did they come to browse content, with no particular endpoint?
        ├── Yes → EXPLORATION
        └── Neither is clearly true
            └── CLASSIFY TENTATIVELY and withhold judgments that depend on it
```

- **Task** completes one coherent job. One primary action usually wins; an
  inherent binary choice or inseparable dual mode can remain co-equal.
- **Hub** routes among related destinations. Many destinations are correct
  when they are grouped and ranked; judge local groups or rows, not the total.
- **Exploration** supports browsing one coherent content space. Many items are
  correct; judge the facts and decisions inside each item, not item count.

A record/detail screen is a hub when its job is to show state and route
onward, and a task when its job is editing. Search results are exploration
when the user is discovering and task when they are finding one known item to
act on. In a queue or table, processing an active item is a task.
Routing to other destinations makes it a hub. If intent is unclear, record
the tentative classification and the fastest intent check. Reserve
`task-overloaded` for evidence of competing outcomes.

## Decision procedures

### 1. Name the intent and action model

Finish *“This screen exists so the user can ___.”* An “and” is a problem only
when it joins outcomes that can succeed independently. Name the action model
that fits the goal (one primary action, an inherent co-equal set, ranked
routes or a content field that leads). When a role, permission or state
changes the immediate job, revisit the needed actions, cues and priority.
Keep the screen's broader purpose in view.

**Section intent.** Derive the necessary facts and actions from the local
goal before inventorying controls. Include material exceptions and recovery.
For each need, find a way to meet it, even if there is no dedicated button.
Then work back from each offered action to the goal it serves. A task can
include a browsable history. Group equivalent rows or cards, keeping meaningful
exceptions. Skip decorative regions unless they interfere.

### 2. Architect the information

Inventory the elements and keep each one that supports the intent. Group what
is used together, label it in the user’s words, and move or defer an
independently completable outcome. Parse recognizable addresses, identifiers,
dates, or transaction types; show the interpretation, allow correction, and
keep a fallback when ambiguity remains. Put the relevant history, status,
price, and consequence at the decision surface. Do not make the user cross a
context jump or memory bridge for a fact needed to choose or trust the action.

### 3. Disclose progressively

Minimize decisions, not evidence. Use four chunks as a task-screen diagnostic, not a universal limit. At the busiest local decision, judge the number of
*unfamiliar chunks* alongside grouping, familiarity, stakes, frequency, device,
and whether each fact changes the decision. There is no universal item, row, or
card pass/fail line. In a hub, inspect each group or row; in exploration,
inspect each item.

Sort what belongs into **Now**, **On-demand**, and **Never**. Keep what is
needed for this visit Now. Put rare or advanced material On-demand behind a
cue visible in the default state, such as a labeled toggle, count, chevron,
tab, or “More” control. Cut what nobody needs. Never defer price, a required
field, a material consequence, permission or risk, a required control, or
evidence needed for informed choice. A gesture without a visible partner is
hidden, not deferred.

### 4. Establish attention

Name the visual entry point: the task action or read-first content, the
leading hub route/group, or the exploration content field. Squint and state
the intended order. Let space and weight do as much work as possible, then
size and color only when the context needs them. Any exact spacing scale,
type-size ratio, or mobile placement is a starting hypothesis to test against
the product’s design system, content, viewport, input method, reachability,
and task frequency. Focal does not impose those values. When the dominant
thing is an action, name the control convention that makes it actionable; a
heading can rank first and still be inert. Show a relationship or tradeoff
with a useful summary or comparison while retaining exact values as evidence.

### 5. Check decision clarity and controls

Before an action, can someone say what changes, for whom, what they get and whether they can undo it? Afterward, can they tell what actually happened? Compare the promise in the label with the result, especially for request versus fulfillment, preview versus publish and save versus submit. A more prominent button cannot repair a misleading promise.

**Affordances and signifiers.** An actual affordance is what this person
can do in this role and state with their input method. A signifier is a cue
to that possibility. A perceived affordance is what the person believes
they can do. Separate the three. A cue supports a hypothesis about perception.
Use people's predictions or observed attempts to check it.

Trace each consequential action, including secondary actions, from discovery
through operation to feedback. What can someone activate, which object or
set will change, and does the result satisfy the original goal? Compare
similar controls for inconsistent cues and check for static lookalikes.
Distinguish a missing capability, an undiscoverable one, a deliberate
restriction and an untested path. Check supported inputs, including how to
discover and operate drag, resize and scroll interactions. See
[patterns](reference/patterns.md) for examples.

Test the busiest decision with a novice and the repeat path with an expert where possible. Use realistic data, missing values, long labels, narrow layouts and relevant assistive technology. Check control semantics, focus, target boundaries and feedback as applicable. Keep proposed tests separate from observations. Score each cause at most once. A verified interaction failure can block release independently of the three scores.

### 6. Route state and evidence

For a build, enumerate the states this screen can actually enter and specify
the applicable behavior, including success/completion, partial data or
failure, permission denial, and interruption/recovery when the screen has
those modes. Do not add irrelevant states to satisfy a universal checklist;
see [reference/build.md](reference/build.md).

For a review, distinguish what is observed, inferred, tested, walked from a
description, and not shown. A missing variant is evidence of a coverage gap,
not automatically a defect or a reason to score a whole dimension N/E. The
review contract defines when a dimension is N/E and how incomplete scorecards
are printed; see [reference/review.md](reference/review.md).

## Routing

For a quick consultation outside a formal audit, use **Quick decision** above and stop. The standalone rules below apply to full requests.

When there is no argument, explain the method briefly and ask whether the user
wants to build a new screen or review an existing one.

- **Build or screen description:** read [reference/build.md](reference/build.md)
  and use [reference/patterns.md](reference/patterns.md) only for a relevant
  technique or anti-pattern.
- **Review, critique, audit, screenshot, frame, file, route, prototype, or
  URL:** read [reference/review.md](reference/review.md), then calibrate from
  [reference/examples.md](reference/examples.md) before emitting the local
  review.
- **Technique or anti-pattern question:** read the relevant section of
  [reference/patterns.md](reference/patterns.md).
- **Single-screen task:** keep local decisions in Focal, including those inside
  a marketing page. An isolated navigation question belongs to Compass.
- **Whole-app or cross-scale request:** hand off once to Shape when the
  decision depends on several owners. Keep a focused review local and flag
  any wider dependency.

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Shape](../shape/SKILL.md) loads Focal for a cross-scale audit, treat the pass as review over the supplied evidence. Do not ask a framing question or print Focal’s locked local template. Preserve every native dimension rationale and score, the native `/12` total and band when all three dimensions are evaluated, or the N/E evidence rule when one is unsupported, plus the One Screen, One Clear Intent verdict and complete Screen · Flow · State · Lifecycle locators as working notes for the orchestrator. Send sibling-owned findings to its Handoffs section. Never hand a cross-scale request back to Shape during this pass. Do not read [reference/examples.md](reference/examples.md) in this mode.

For each screen and device, include the unscored purpose, action and prediction checks with any comprehension cap. Pass intent assumptions, missing capabilities, control findings and interaction blockers through Shape's existing evidence, issues and coverage notes. Only a full standalone review prints Focal's Affordances section.

Before a direct build or review, read [reference/examples.md](reference/examples.md)
for calibration. This calibration read is skipped in the orchestrated pass.

## Feedback standard

Use the exact output template in the mode reference. Lead with the evidence,
then its user consequence, the rubric anchor, and the smallest next-point
change. Locate every issue, Top move, Next item, and handoff by **Screen ·
Flow · State · Lifecycle**. If behavior is not evidenced, say `not shown` and
name the fastest confirming check; do not convert unknown behavior into a
defect, an implementation recommendation, or a score.

## References

- [reference/build.md](reference/build.md)—the build workflow and Screen Spec.
- [reference/review.md](reference/review.md)—the three-discipline review,
  native scorecard, N/E rule, severity, and output format.
- [reference/patterns.md](reference/patterns.md)—disclosure techniques,
  hierarchy methods, state guidance, and anti-patterns.
- [reference/examples.md](reference/examples.md)—calibration examples for
  direct build and review output.
