---
name: focal
description: "Help decide what belongs on a screen and how people will use it. Use for quick questions about controls, placement or wording, adding a feature, or designing and reviewing forms, dashboards and other screens. Check information architecture, progressive disclosure, visual hierarchy, missing actions and misleading cues."
license: MIT
argument-hint: "[consult | build | review] <screen, file, or description>"
---

# Focal

**One screen, one clear intent.** In a consult, build or review, use the
[day-one question](#2-information-architecture) even for a label or placement.
Answer within the stated constraints. Explain what someone can find, decide
or do and what to preserve. Use the product’s words. Someone new to design
may be building for experts.

**Read the frame before the control.** In a demo, preview or editor, look
for a depicted interface. Window bars, device frames and account headers
can make a panel read as someone else's app. When a control inside it
operates the surrounding experience, include a placement judgment even
in quick advice. Name who actually uses it, whose feature it looks like
and which visual cue gives that impression. Preserve clear overlays.
If it could be either an app or a diagram, explain how that changes
your recommendation. A clearer verb alone cannot resolve a misleading
grouping.

<!-- BEGIN SHARED: consult -->
**Consult.** Give a concise recommendation, its evidence or assumption, the main tradeoff and a check that could change it. Skip standalone templates, scores and calibration examples. When coordinating a user's request, Product Judgement may consult a relevant owner if the answer could change the recommendation. A skill receiving a consultation answers the caller directly and stops there. Never start a chain of consultations. Formal audits keep their own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse the relevant context supplied. Keep only what affects this decision. Identify the person, trigger, task, underlying goal, first benefit, observable success and current alternative. Distinguish the product's responsibility, business objective and constraints. Separate materially different roles, devices or stages. Use these as working notes. No intake form or prior review is required.

**Carry evidence forward.** Preserve the source, scope and limits of a consequential claim, whether observed, required or inferred. Keep its status (Supported, Contradicted or Unknown) separate from evidence strength (Strong, Moderate, Weak or Unknown). A repeated assumption gains no support. When new evidence changes a claim, flag the conflict, what changed and which decisions need another look. Share only the relevant facts and open questions.

**Safe verification.** Default to observation. Use a sandbox, test data or a simulation for consequential actions. A review alone never authorizes a real purchase, submission, invitation, deletion or change to someone else's access. Without authorization for that effect, stop before it, state the last verified event and propose the safest check. A simulated success cannot establish real delivery.
<!-- END SHARED: context -->

<!-- BEGIN SHARED: score-key -->
**When reporting scores**, include this line once before the first scored row, even for a single criterion. In a coordinated audit, Product Judgement prints it once for all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

Start each criterion unscored. Cite what earns a pass. Within one reviewer, assign each defect to one criterion and explain what must change to reach 3. A higher score elsewhere cannot offset it. Leave unsupported judgments N/E. Keep release severity separate.
<!-- END SHARED: score-key -->

**Formal audits.** Use the device and evidence rules in [the review guide](reference/review.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

## What should the screen make clear?

A screen needs one legible reason for bringing its content and actions
together. Several actions can serve that purpose.

The method has three disciplines, applied in this order:

1. **Information Architecture** decides what belongs, how it is grouped, and
   how it is labeled.
2. **Progressive Disclosure** decides what appears now, what waits behind a
   perceptible cue, and what is unnecessary.
3. **Visual Hierarchy** decides what wins attention and whether the dominant
   element reads as the action or content the register calls for.

Progressive Disclosure runs before hierarchy as a sequencing dependency, not extra numeric weight; the three review dimensions use the same 0–4 anchors.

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
and cross-scale audits to [Product Judgement](../product-judgement).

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

### 2. Information Architecture

**If we had all of today’s requirements on day one, would we still design this screen this way?**

<!-- BEGIN SHARED: first-principles -->
**Design from first principles.** Start from the outcome, constraints and settled decisions. Compare the proposed solution with what works today, including for people who skip it. In a review, use alternatives to guide repairs and judge only the observed experience. In a Product Judgement review, each specialist uses the shared context and flags dependencies outside its scope.
<!-- END SHARED: first-principles -->

Set the current layout aside. Which facts, choices and actions belong
together on this screen? Compare that grouping with today’s. If the
problem starts elsewhere, name the dependency and keep the screen advice
focused. Choose or combine the moves that best serve the task.

1. **Eliminate** a step or decision the person no longer needs to make.
2. **Integrate** the capability into an existing interaction when its target
   and effect stay clear.
3. **Replace** an overlapping control or group when one design can serve both
   needs without losing a useful path.
4. **Reveal** the capability where it becomes relevant, with a discoverable cue.
5. **Add** or keep a dedicated control when direct access, clarity, safety or
   accessibility warrants it.

Check what people must find, decide and do on both the familiar task and the
new one. Look for lost shortcuts, hidden consequences and harder recovery.
More visible information can save work. If the coherent design requires a
larger change, identify the smallest useful step toward it.

Group what people use together and label it in their words. Move a separate
job to its own screen or make it a clear destination on a hub. Parse
recognizable addresses, identifiers, dates or transaction types. Show the
interpretation, allow correction and keep a fallback for ambiguous input.
Keep relevant history, status, price and consequences beside the action so
nobody has to switch screens or rely on memory to make a decision.

**Control ownership and scope.** A control can affect an object without
belonging to it. Read the control in its visible group. Who appears able
to act and how far does the action seem to reach? If the cues conflict
with the supported capability, explain the mistaken conclusion they
invite. Clarify the grouping before adding emphasis or instructions.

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

### 4. Establish visual hierarchy

Name what should lead in this state. It may be the task action or read-first
content, the leading hub route or group, or the exploration content field.
On a rendered screen, squint and compare what stands out with that intent.

**Let content determine composition.** Equal-sized cards can imply equal priority. Separate panels can pull apart facts people need together. A raised surface can suggest an action. Check those implications against the task. Keep repetition when it helps people scan or compare peers. Give an exception more weight when it changes what someone needs to do next.

**Subtract before adding emphasis.** Look at icons, badges, captions, dividers and containers together. Even useful details can collectively draw attention away from a decision. Before making the main element more prominent, ask what becomes harder to find, understand or operate if a competing cue goes away. Remove or quiet unnecessary emphasis. Preserve cues for status, risk, keyboard focus and interaction. Recheck what leads after each change. A caption or divider may have lost its purpose along with the element it served.

Use space and weight first, then size and color when the context needs them.
Test any proposed spacing scale, type-size ratio or mobile placement against
the product’s design system, content, viewport, input method, reachability
and task frequency. When an action leads, name the control convention that
makes it recognizable. A heading can rank first and still be inert. Show a
relationship or tradeoff with a useful summary or comparison while retaining
exact values as evidence.

### 5. Check decision clarity and controls

Before an action, can someone say what changes, for whom, what they get and whether they can undo it? Afterward, can they tell what actually happened? Compare the promise in the label with the result, especially for request versus fulfillment, preview versus publish and save versus submit. A more prominent button cannot repair a misleading promise.

**Affordances and signifiers.** An actual affordance is what this person
can do in this role and state with their input method. A signifier is a cue
to that possibility. A perceived affordance is what the person believes
they can do. Separate the three. A cue supports a hypothesis about perception.
Use people's predictions or observed attempts to check it.

Trace each consequential action, including secondary actions, from discovery
through operation to feedback. What can someone activate, which object or
set will change, and does the result satisfy the original goal? Even if
the result is predictable, could the cues attribute that capability to
the wrong person or suggest a different scope? Compare
similar controls for inconsistent cues and check for static lookalikes.
Distinguish a missing capability, an undiscoverable one, a deliberate
restriction and an untested path. Check supported inputs, including how to
discover and operate drag, resize and scroll interactions. See
[patterns](reference/patterns.md) for examples.

Test the busiest decision with a novice and the repeat path with an expert where possible. Use realistic data, missing values, long labels, narrow layouts and relevant assistive technology. Check control semantics, focus, target boundaries and feedback as applicable. Keep proposed tests separate from observations. Score each cause at most once. A verified interaction failure can block release independently of the three scores.

## Routing

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Product Judgement](../product-judgement/SKILL.md) loads Focal for a cross-scale audit, treat the pass as review over the supplied evidence. Do not ask a framing question or print Focal’s locked local template. Preserve every native dimension rationale and score, the native `/12` total and band when all three dimensions are evaluated, or the N/E evidence rule when one is unsupported, plus the One Screen, One Clear Intent verdict and complete Screen · Flow · State · Lifecycle locators as working notes for the orchestrator. Send sibling-owned findings to its Handoffs section. Never hand a cross-scale request back to Product Judgement during this pass. Do not read [reference/examples.md](reference/examples.md) in this mode.

For each screen and device, include the unscored purpose, action and prediction checks with any comprehension cap. Pass intent assumptions, missing capabilities, control findings and interaction blockers through Product Judgement's existing evidence, issues and coverage notes. Only a full standalone review prints Focal's Affordances section.

For standalone work, honor an explicit mode. Otherwise follow the request,
even when a screenshot or code accompanies a narrow question.

- **Consult** for a decision. Apply the day-one question to changes.
  Compare visible cues and accessible names with the expected target and
  known effect. If the answer depends on an unknown role or capability,
  give a conditional recommendation and a way to verify it. What might
  someone discover only after acting? If it could change their choice,
  make it clear before commitment. A screenshot shows visible cues only.
  A few plain sentences with a tradeoff and a concrete check usually suffice.
  Skip inventories, templates and scores.
- **Build** to design or change a screen. Use [reference/build.md](reference/build.md)
  for a focused proposal or full Screen Spec.
- **Review** to critique or audit an existing screen. Follow
  [reference/review.md](reference/review.md) and use the matching
  [review example](reference/examples.md) to calibrate the standalone report.
  Score only the evidenced design. Keep gaps and proposed fixes separate.

Consult [patterns](reference/patterns.md) only for a relevant technique.
With no task, explain the method briefly and ask what the person wants to decide.
