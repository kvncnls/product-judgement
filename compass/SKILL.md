---
name: compass
description: "Design or audit journeys across screens and states. Check whether people can find a route to their goal, predict destinations, change course, recover and verify the outcome. Use for navigation, forms, search, task lists, missing paths and handoffs."
license: MIT
argument-hint: "[consult | build | review] <flow, journey, or description>"
---

# Compass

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

**Quick decision.** From this person's starting point, what are they trying to achieve? Check the costliest or most consequential transition, including how they find it, what they expect, where it leads and what survives. Count effort for their input method. If the goal or result is uncertain, give the quickest check and next safe action. For a consult, stop here. No inventory or scorecard.

**Never lost.**

Compass follows a person's goal across screens, from choosing where to start to confirming a result or leaving deliberately. Their immediate goal can change along the way. Focal owns the structure of one screen. Compass owns how people find, follow and adapt the route between screens.

Compass uses three equally weighted disciplines. **Orientation** makes destinations, position, progress and exits legible. **Path Economy** checks for a viable route and removes needless effort while protecting informed choice. **Continuity** carries permitted context through changes, interruptions and handoffs so the person can recover and verify the result.

Orientation is the load bearing promise for the Never Lost verdict, but it does not receive extra numeric weight. The native Compass score remains one `0–4` score for each discipline and a `/12` total only when all three are evaluable.

## When to use

Use Compass for onboarding, signup, checkout, setup, wizards, finite task-list services, hub-and-spoke work, drill downs, search and discovery, and any experience where people move between screens to complete or pursue something.

Do not use it for screen-local hierarchy or composition ([Focal](https://github.com/kvncnls/product-judgement/blob/main/focal/SKILL.md)), relationship momentum ([Flywheel](https://github.com/kvncnls/product-judgement/blob/main/flywheel/SKILL.md)), expressive treatment ([Soul](https://github.com/kvncnls/product-judgement/blob/main/soul/SKILL.md)), visual styling, backend behavior, or a speculative whole-app sitemap. A single journey stays in Compass even when another skill owns a repair on one screen. Use [Shape](https://github.com/kvncnls/product-judgement/blob/main/shape/SKILL.md) for a decision that crosses several scales or owners.

## Methodology: Never Lost

**Establish the goal before tracing the route.** Who arrived, what prompted them and what would count as success for them? Distinguish the user's goal, the part this product promises to handle and any stated business target. Use the brief to set scope. Separate requirements, observations and inferences. A prominent route, click or exit alone cannot establish motivation. If a plausible competing goal changes the route, describe the difference and the quickest check. Withhold only judgments that depend on the answer.

**Outcome or anchor.** For a finite journey, name the starting situation and an observable result. Keep alternative resolutions of one decision together. Assess independently achievable jobs separately. For open-ended work, name the organizing intent and a stable home. Avoid inventing an endpoint for browsing.

**Check both directions.** For each required outcome, find a usable route from the relevant entries, including alternatives when the usual path is unavailable. Then ask what goal or protection each offered route serves. Distinguish an absent path, a hard-to-find path, a deliberate restriction and a path outside the evidence.

**Drop test.** At each evidenced screen or transition, keep the person's goal but remove memory of how they arrived. Can they tell where they are, which route advances that goal, what remains when bounded and how to change course, retreat, get home or leave? After a commitment, can they tell what happened and who acts next? Apply only the questions that fit.

### Orientation

- Check **information scent**, the clues people use to predict where a route leads. Start before the first click. Compare the label and surrounding choices with the destination, object and state reached. Check how someone recognizes and recovers from a wrong turn. Distinguish predicted meaning from an expectation a person actually expressed.
- Signpost the actual outcome and remaining work. A bounded journey may use named stages, task statuses, a checklist, a stable count, or another clear cue. A counter is optional: a named three stage stepper is valid without one. Open ended work needs position in the space and a route home, not completion progress.
- Show the branch when a choice changes the route; show the hub relationship when a detail screen returns to a center; show task status, available tasks, and the final completion condition in a finite task list.
- Give every owned flow a platform appropriate retreat and escape: in product Back, browser Back when history is meaningful and state safe, a breadcrumb or hub link, Cancel, Close, or Save and return as the service supports. Every screen has a next step or a way out.

### Path Economy

- Compare materially different starts. A new visitor, a returning applicant and someone following a status link may already have different knowledge, access and completed work. Check prerequisites, detours and any usable fallback for the same role and input. Preserve necessary authorization and revalidation.
- Count the honest work for the journey shape. Merge redundant screens and round trips, default the common route, and defer setup until users have context. A task list may let users choose task order; do not call that freedom waste or force it into a linear count.
- Infer only safe, useful values. Show the inferred value and its source or meaning, let the user correct it, and provide a manual route when confidence is low. Confirm financial, identity, permission, legal, security, destination, quantity, destructive, or otherwise consequential values before commit.
- Never shorten a path by hiding cost, risk, permission, consequence, or protective confirmation. That is a dark pattern, not economy.

### Interaction cost

Compare actual work on the same task, including decisions, typing, repeated entry, scrolling or reaching, input switching, blocking waits and the cost of recovery. Keep these observations separate. A five-step flow with useful defaults can be easier than one page with a demanding form. For multi-device journeys check the actual change of context. Use representative input and check keyboard-only completion, pointer and touch where relevant. Trace initial focus, nested dismissal, Back, validation, retry, confirmation and useful focus return. Report paths you could not test.

### Continuity

- Reassess the next step when the person learns a cost, changes a choice, loses access or decides to stop. Check what carries over, what must change and whether they can switch or leave without an unintended commitment. An informed exit can meet a decision goal. An unexplained departure alone proves neither success nor failure.
- Show required context at the point of use; do not make the user remember a code, choice, amount, or destination across screens. Within one process, avoid redundant entry while honoring essential, security, and invalid-data exceptions.
- Preserve state across Back when it is safe. Cross session save and return is conditional, not a universal requirement: retain only data the service may safely and permissibly store, with clear expiry, the authentication and authorization appropriate to the data and service at re entry, stale-data revalidation, and a recoverable route when access or retention changes. Explain what will be lost when it cannot be retained.
- Land deep links, notifications, and search results in context. Keep the mental model and focused object stable across the seam. Do not claim persistence, validation, permission, or re entry behavior that the artifact or requirements do not expose.

For consequential actions distinguish **pending**, **confirmed**, **known failure** and **unknown outcome**. A lost response may leave the original action in progress. State what is known, preserve permitted input and provide a way to verify status before another attempt might duplicate it. Do not promise a safe retry, cancellation or persistence without evidence. In a design specify the guarantee the interface needs from the service.

Compare the last verified result with the original goal. If another person or service must finish the work, identify what transferred, who owns the next step, how to check status and what to do if it stalls. A submitted application can satisfy the filing requirement while the decision is still pending. Keep later fulfillment outside the verdict when it is outside the reviewed journey.

## Registers: journey types

Classify the dominant journey. Record a change in immediate intent, entry, branch, return loop or handoff where it changes the route or recovery. Take the first match for the dominant shape.

```
Is free exploration the goal, without a required return loop?
├── Yes → OPEN-ENDED
└── No → identify the outcome or return loop
    ├── Are several tasks independently completable in user-chosen order before one final outcome?
    │   └── Yes → TASK-LIST
    ├── Does the user leave a center and return to it repeatedly, with no endpoint beyond the loop?
    │   └── Yes → HUB-AND-SPOKE
    └── Does the path fork on a choice the user makes?
        ├── Yes → BRANCHING
        └── No → LINEAR
```

| Type | Shape | Compass emphasis |
|---|---|---|
| Linear | One path from entry to outcome | Make the outcome and remaining milestones legible; Back retreats with safe state. |
| Branching | A choice sends the user down a distinct route | Name each branch, show how to change it and verify that every required choice has a viable path. |
| Task-list | Finite task hub → independently completable task details → hub → final review and submit | Let users choose order; show task status and the finite outcome; represent Save and return, expiry, permission, revalidation, and final submit when applicable. |
| Hub-and-spoke | Center → detail → center loop | Keep the hub as home and make the return route explicit; no progress counter is required. |
| Open-ended | Explore a space with no fixed completion | Show location, active refinements, and home; do not invent progress. |

A wizard with optional steps remains linear when it rejoins the same path. A drill down remains part of the surrounding journey unless returning to the center is itself the complete loop. A task list is distinct because it has a finite outcome while allowing independently completed tasks in user chosen order.

## Routing

For a quick consultation outside a formal audit, use **Quick decision** above and stop. The standalone rules below apply to full requests.

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Shape](https://github.com/kvncnls/product-judgement/blob/main/shape/SKILL.md) orchestrates a cross-scale audit, treat Compass as a `review` over the evidence supplied. Do not ask a framing question, invent a state, or emit Compass's standalone template; return Compass findings through Shape's wrapper and its Handoffs section. Never hand a cross-scale request back to Shape; do not read [reference/examples.md](reference/examples.md) during this pass. Use [reference/review.md](reference/review.md) for the native contract and score only what the evidence supports.

For each independent journey, separate roles when their goals or outcomes differ. Pass unmet goals, route gaps, handoffs and unverified outcomes through Shape's findings and coverage. Preserve Never Lost, each discipline's rationale and score, and the native total or N/E rule.

- **No argument:** explain Never Lost and ask whether the user is building or reviewing a journey.
- **`build` or a flow description:** read [reference/build.md](reference/build.md), then return its Flow Spec. Use [reference/patterns.md](reference/patterns.md) for techniques.
- **`review` or `audit`:** read [reference/review.md](reference/review.md). It defines the native scorecard, N/E handling, severity, locators, and output.
- **A technique or anti pattern question:** read [reference/patterns.md](reference/patterns.md).

Before a standalone build, read [reference/build.md](reference/build.md) and the relevant patterns. Before a standalone review, read [reference/review.md](reference/review.md) and [reference/examples.md](reference/examples.md) for calibration. The orchestrated Shape pass follows its own evidence and output rules.

## References

- [reference/build.md](reference/build.md): conditional build workflow, state and transition inventory, and Flow Spec.
- [reference/review.md](reference/review.md): native three discipline audit, scoring, evidence gaps, severity, and output format.
- [reference/patterns.md](reference/patterns.md): orientation, task list, path, continuity, and anti pattern techniques.
- [reference/examples.md](reference/examples.md) covers a partial review, a finite task-list build and a device comparison.
