# Compass

> **Never lost.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

Compass designs and reviews journeys across screens. It checks whether someone can find a viable route to their goal, change course, recover and tell what actually happened. Use it for navigation, onboarding, checkout, forms, search, discovery and handoffs between services.

Where [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal) owns structure inside one screen, Compass owns the path and seams between screens. [Flywheel](https://github.com/kvncnls/product-judgement/tree/main/flywheel) owns relationship momentum, and [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul) owns expressive treatment and memory.

## The method

Start with the person's goal. A team may want more renewals. Someone opening a reminder might need to apply, resume a draft or check an existing application. Compass distinguishes the business target from the person's job and the part the service can deliver. It labels inferred goals and suggests a check when a different interpretation would change the route.

| Discipline | What Compass checks |
|---|---|
| **Orientation** | Can people find the right starting point, predict the destination from the cues, tell where they are and find a way back, home or out? |
| **Path Economy** | Is there a usable route for this role, starting point and input? What effort could be saved while preserving informed choice and essential checks? |
| **Continuity** | When people change their minds, resume or move to another service, does the right context survive? Can they verify the result, see who acts next and recover? |

Compass checks the journey in both directions. It starts with each required outcome and looks for a route, then checks which goal or protection each step serves. A missing route, a route people struggle to find and a route outside the available evidence call for different responses.

A named three stage stepper can show “Tasks → Review → Submit” without a numeric counter. A finite task list can show task statuses and a final completion condition while letting users choose task order. Open ended exploration needs location and home, not a progress bar.

## Journey types

Compass classifies the user's actual journey as one of these:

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

The examples below use `/compass build <journey>` or `/compass review <journey>` for a Claude Code folder install. With the Claude Code plugin, use `/product-judgement:compass`. In other agents, use their own Skill picker or invocation syntax, or ask for Compass by name. When the decisions span multiple scales, use [Shape](https://github.com/kvncnls/product-judgement/tree/main/shape).

## Build a journey

```text
/compass build a license renewal journey for first-time and returning applicants. The city decides after submission.
```

Share the user goal, starting points, constraints and known service capabilities when available. The unscored Flow Spec proposes routes, effort, alternatives, transitions and recovery. It distinguishes confirmed receipt from a later decision and flags dependencies to verify. Saving a draft depends on safe, permitted storage, expiry, authorized re-entry and revalidation.

Read the conditional [Flow Spec](./reference/build.md) and [build patterns](./reference/patterns.md).

## Audit a journey

```text
/compass review how applicants find out whether their renewal was received after a connection loss.
```

Provide the screens, routes or observations you have. Compass compares **information scent** (what the available choices suggest) with the actual landing. It separates a person's observed expectations from an interpretation of a screenshot. An unexplained exit alone cannot distinguish a failed journey from an informed choice to stop.

Desktop and mobile receive separate assessments. Compass compares decisions, typing, reach, input switching, waits, recovery and accessibility. A verified inability to complete a core task with a supported input blocks release even if another input works. For one question, request a quick consultation without a scorecard.

The audit returns a **Never Lost** verdict, exact Screen · Flow · State · Lifecycle coverage, a `0–4` score for each evaluable discipline, evidence based issues, and ranked next moves. A missing variant does not automatically make a dimension unevaluable. Use `N/E—insufficient evidence` when the artifact cannot support that rubric; report the next evidence check and do not invent an issue or implementation. If any dimension is N/E, the native total, average, band, and weakest dimension ceiling are omitted.

**3/4 is the minimum for each criterion.** A lower score means poor design in that area. A 4/4 is exemplary. A high total cannot offset a score below 3/4.

Read the [review format](./reference/review.md#output-format) and [worked examples](./reference/examples.md). The same three equally weighted disciplines add up to `/12` when all are evaluable. Goal and route checks provide evidence for those scores.

## Evidence anchors

[GOV.UK's task list guidance](https://design-system.service.gov.uk/components/task-list/) supports user chosen task order, multiple sessions, task statuses, and a final completion condition. [W3C's Redundant Entry guidance](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) addresses repeated information within one process and says it does not require cross session storage. These are evidence anchors, not universal compliance certification or automatic product requirements.

## Files

```text
compass/
├── SKILL.md
├── reference/
│   ├── build.md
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
ECONOMY    viable routes · prerequisites · effort for the same task · protection
CARRY      change of mind · permitted state · revalidation · result, handoff and recovery
NEVER      dead ends, traps, silent resets, hidden consequence, or invented behavior
```

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
