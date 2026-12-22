# Compass

> **Never lost.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

Ask Compass about a link, a new step or an entire journey. It follows the route far enough to spot a choice that comes too late, work people repeat or a result they cannot verify. It explains what to change or keep in terms of the task. You can describe the problem in your own words.

Compass has five standalone modes: **consult** for one route decision,
**build** for a concrete journey, **review** for an ordinary unscored critique,
**explore** for meaningful route alternatives and **audit** for an explicit
formal scorecard. Everyday guidance stays short; the detailed Flow Spec and
audit contract are available when the decision needs them.

Where [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal) owns structure inside one screen, Compass owns the path and seams between screens. [Flywheel](https://github.com/kvncnls/product-judgement/tree/main/flywheel) owns relationship momentum, and [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul) owns expressive treatment and memory.

[Compare the five shared modes and see example prompts](./SKILL.md). Only Signal offers Brief and Challenge.

## The method

Start with the person's goal. A team may want more renewals. Someone opening a reminder might need to apply, resume a draft or check an existing application. Compass distinguishes the business target from the person's job and the part the service can deliver. It labels inferred goals and suggests a check when a different interpretation would change the route.

| Discipline | What Compass checks |
|---|---|
| **Orientation** | Can people find the right starting point, predict the destination from the cues, tell where they are and find a way back, home or out? |
| **Path Economy** | Is there a usable route for this role, starting point and input? What effort could be saved while preserving informed choice and essential checks? |
| **Continuity** | When people change their minds, resume or move to another service, does the right context survive? Can they verify the result, see who acts next and recover? |

Compass checks the journey in both directions. It starts with each required outcome and looks for a route, then checks which goal or protection each step serves. A missing route, a route people struggle to find and a route outside the available evidence call for different responses.

A named three stage stepper can show “Tasks → Review → Submit” without a numeric counter. A finite task list can show task statuses and a final completion condition while letting users choose task order. Open ended exploration needs location and home, not a progress bar.

### When a flow is added

> If we had all of today’s requirements on day one, would we still design this journey this way?

Compass applies this question in consults, builds and reviews under [Path Economy](./SKILL.md#path-economy). For example, a store adding pickup can offer the choice before asking for a delivery address. Both routes can share the cart and final review. Someone who already placed an order needs a direct way to find pickup instructions.

Trace the familiar route and the new one. Check where people choose, what work they can reuse, what happens if they switch and how they verify the result. A separate route can protect a different goal, permission or commitment.

## Journey types

When the structure affects the recommendation, these [journey types](reference/journeys.md) can help.

| Type | Shape | Orientation cue |
|---|---|---|
| Linear | One path to one outcome | Outcome and meaningful milestones |
| Branching | A choice creates a distinct route | Branch identity and a way to change it |
| Task-list | Finite task hub → tasks in user chosen order → final review/submit | Task statuses, hub return, finite completion condition |
| Hub-and-spoke | Center → detail → center loop | Active location and route back to the hub |
| Open-ended | Explore with no fixed completion | Location, refinements, and home |

The shape determines the cue; no progress widget is mandatory by type. A task list is finite even though users can complete tasks in different orders.

## Install and invoke

Use the collection’s [installation and update guide](https://github.com/kvncnls/product-judgement#install) for native plugins, protected folder installs, verified uploads, and the Skills CLI with the project’s release-age policy.

The examples below use `/compass build <journey>`, `/compass explore <journey>`
or `/compass audit <journey>` for a Claude Code folder install. With the Claude
Code plugin, use `/product-judgement:compass`. In other agents, use their own
Skill picker or invocation syntax, or ask for Compass by name. When the
decisions span multiple scales, use [Product Judgement](https://github.com/kvncnls/product-judgement/tree/main/product-judgement).

## Get a quick recommendation

“Should the button below the address say Pick up instead?” is enough.
Compass can suggest wording and also point out that choosing pickup earlier
would spare customers the address form. A consult gives a short explanation
and a way to check the advice, without scoring the journey.

## Build a journey

```text
/compass build a license renewal journey for first-time and returning applicants. The city decides after submission.
```

Share the goal, starting points, constraints and known service capabilities when available. A [focused change](./reference/build.md) gets a proposed route, the reason for it, the affected behavior and a way to check it. When implementation is part of the request, Compass applies those decisions during the work.

For a whole journey, a complex handoff or an explicit request, the [full Flow Spec](./reference/flow-spec.md) covers routes, effort, alternatives, transitions, recovery and unscored checks. The [license renewal example](./reference/build-example.md) shows how to handle an interrupted application and distinguish a filing receipt from a later decision.

## Review a journey

```text
/compass review how people return to an unfinished application
```

An ordinary review says what works, what gets in the way, what to change first
and what to preserve. It applies the day-one and drop tests without forcing a
journey type, full map or state inventory. Reviews are unscored.

## Explore route alternatives

```text
/compass explore whether pickup should branch before address entry
```

Compass holds the same person, start, task, content and failure case steady,
then compares the current or simplest route with meaningful alternatives. See
the [exploration guide](./reference/explore.md) for a small experiment plan.

## Audit a journey

```text
/compass audit how applicants find out whether their renewal was received after a connection loss.
```

Provide the screens, routes or observations you have. Compass compares **information scent** (what the available choices suggest) with the actual landing. It separates a person's observed expectations from an interpretation of a screenshot. An unexplained exit alone cannot distinguish a failed journey from an informed choice to stop.

Compass leads with the biggest consequence for the person making the journey and explains what to fix first or preserve. Desktop and mobile receive separate assessments of decisions, typing, reach, input switching, waits, recovery and accessibility. A verified inability to complete a core task with a supported input blocks release even if another input works.

The audit returns a **Never Lost** verdict, exact Screen · Flow · State · Lifecycle coverage, a `0–4` score for each evaluable discipline, evidence based issues, and ranked next moves. A missing variant does not automatically make a dimension unevaluable. Use `N/E—insufficient evidence` when the artifact cannot support that rubric; report the next evidence check and do not invent an issue or implementation. If any dimension is N/E, the native total, average, band, and weakest dimension ceiling are omitted.

**3/4 (75%) in every criterion is solid design.** A high total cannot offset a weaker criterion. A 4/4 (100%) is exemplary and optional. Keep what works when a change would only raise the score.

Read the [audit format](./reference/review.md#output-format) and [worked examples](./reference/examples.md). The same three equally weighted disciplines add up to `/12` when all are evaluable. Goal and route checks provide evidence for those scores.

## Evidence anchors

[GOV.UK's task list guidance](https://design-system.service.gov.uk/components/task-list/) supports user chosen task order, multiple sessions, task statuses, and a final completion condition. [W3C's Redundant Entry guidance](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) addresses repeated information within one process and says it does not require cross session storage. These are evidence anchors, not universal compliance certification or automatic product requirements.

## Files

```text
compass/
├── SKILL.md
├── reference/
│   ├── build.md
│   ├── flow-spec.md
│   ├── build-example.md
│   ├── explore.md
│   ├── review.md
│   ├── patterns.md
│   └── examples.md
├── README.md
├── LICENSE
└── agents/
    └── openai.yaml
```

## Quick reference

```text
FRAME      person, trigger, goal and evidence · product responsibility or home anchor
ORIENT     entry cue → destination · position · remaining work when bounded · retreat/home/exit
ECONOMY    design routes together · viable alternatives · effort for each path · protection
CARRY      change of mind · permitted state · revalidation · result, handoff and recovery
NEVER      dead ends, traps, silent resets, hidden consequence, or invented behavior
```

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
