# Focal

> **One screen, one clear intent.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

Ask Focal about a button, a new feature or an entire screen. It checks what people need to do, spots problems with the proposed approach and explains what to change or keep in terms of the task. You can describe the problem in your own words.

Focal has five standalone modes: **consult** for one decision, **build** for
a concrete screen change, **review** for an ordinary unscored critique,
**explore** for meaningful alternatives and **audit** for an explicit formal
scorecard. Everyday help stays short; deeper references are available when
the decision needs them.

“One clear intent” does not mean one action, one content block, or one possible user goal. A task screen usually has one primary action. A hub can offer many ranked destinations. An exploration surface can foreground many items. Focal asks whether the screen has one legible reason for bringing those elements together and an action model that fits the kind of screen it is.

[Compare the five shared modes and see example prompts](./SKILL.md). Only Signal offers Brief and Challenge.

## The method

Focal treats a screen as a decision surface, not a container. Three disciplines support one local conclusion:

```text
                 ONE SCREEN, ONE CLEAR INTENT
                         /      |      \
            Information   Progressive   Visual
            Architecture   Disclosure    Hierarchy
            what belongs   what waits    what wins
```

- **Information Architecture** considers all the screen's requirements together to decide what belongs, which actions can share an interaction and which need a dedicated control.
- **Progressive Disclosure** sequences information and choices so the user can decide without unnecessary overload. It does not hide price, risk, requirements, or evidence needed now.
- **Visual Hierarchy** defines what should lead. Focal checks how cues work together, keeps repetition that helps comparison and looks for competing emphasis to remove before making the main action or content more prominent.

Progressive Disclosure is the main anti-overload lever, but it is not a universal item-count rule. Roughly four decision chunks is a useful diagnostic starting point for an unfamiliar task screen. Experts, high-stakes comparisons, hubs, and exploration surfaces can support more when the information is meaningfully grouped and necessary to the decision.

Focal also asks whether the interface can reduce unnecessary choices by recognizing input, keep decision-critical context beside the action, and show consequences through a useful summary, comparison, preview, or visualization instead of raw data alone. It specifies what the product should make clear; it does not implement parsers, chart systems, or visual styling.

### When a feature is added

> If we had all of today’s requirements on day one, would we still design this screen this way?

Focal asks this in consults, builds and reviews under [Information Architecture](./SKILL.md#information-architecture). A team adding follow-up scheduling to a call log might start with a separate task form. Designed together, the two capabilities can share the contact and call details. A rep who wants a reminder can choose a date while logging the call. A rep logging a wrong number can finish as before.

In a build, Focal explains how the feature fits and what existing work it saves. In a review, it checks what the current structure costs people and which familiar paths to protect. A dedicated control can be the right choice when it makes an action easier to find, safer or accessible.

## Screen registers

Use a register when it changes the judgment. Do not make someone classify a
focused question or complete an inventory.

- **Task**—one coherent job, usually with one primary action. An inherent binary choice or inseparable dual mode can remain co-equal.
- **Hub**—a routing surface where many ranked destinations may be correct. Decision load is judged within meaningful groups, not by counting every route as clutter.
- **Exploration**—a feed, search, grid, or canvas where browsing is the intent and content leads. Decision load is judged at the item or local-choice level.

Audience, expertise, stakes, device, and frequency change what “clear” requires. Density is not automatically a defect.

## Sections and controls

Focal starts with the person's goal and what success looks like. A business might want faster approvals. The screen supports invoice review. The analyst needs to decide whether to pay, including how to return an incorrect invoice. The brief can establish that requirement. A prominent Approve button alone cannot.

Focal derives the facts and actions each section needs, checks for a way to accomplish them, then asks which goal each existing control serves. It can flag a verified missing capability even when there's no control to point to. It distinguishes missing evidence from a deliberate permission boundary or an action that's hard to find. If a different interpretation would change a recommendation, Focal explains how to check it.

Consider a table with 20 visible invoices and 63 matches.

| Question | Example evidence |
|---|---|
| What suggests an action? **Signifier** | A header checkbox says “Select all”. |
| What does someone believe they can do? **Perceived affordance** | One analyst predicts it will select the 20 invoices on this page. |
| What can they do? **Actual affordance** | A keyboard test in the analyst role confirms that it selects all 63 matches. |

The mismatch matters before any bulk action. A screenshot establishes the visible cue alone. Focal checks the affected records, input methods, accessibility and feedback, revisiting the action when a role or state changes.

## When to use Focal

Reach for Focal when a screen feels crowded, unclear, over-explained, under-contextualized, or unable to show what matters now. Use it for both new designs and existing screens.

Focal does not own:

- the route across multiple screens—that is [Compass](https://github.com/kvncnls/product-judgement/tree/main/compass);
- activation, value recognition, return, or relationship momentum—that is [Flywheel](https://github.com/kvncnls/product-judgement/tree/main/flywheel);
- the placement of memorable or expressive moments—that is [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul);
- typography, color, spacing systems, animation implementation, purely editorial page architecture, or backend work. Functional decisions inside a marketing, guide or documentation page—such as a calculator, form or plan picker—remain in scope.

Use [Product Judgement](https://github.com/kvncnls/product-judgement/tree/main/product-judgement) when the question crosses several of those scales.

## Install and update

Use the collection’s [installation and update guide](https://github.com/kvncnls/product-judgement#install). It covers native plugins, protected folder installs, verified upload packages, and the Skills CLI with the project’s release-age policy.

## Use

The examples below use `/focal` for a Claude Code folder install. With the Claude Code plugin, use `/product-judgement:focal`. In other agents, use their own Skill picker or invocation syntax, or ask for Focal by name.

### Get a quick recommendation

“Where should we put the button for scheduling a follow-up?” is enough.
Focal can suggest an optional date beside the call outcome, explain whose
work it saves and suggest trying a call that needs no follow-up. A consult
stays brief and unscored.

### Build a screen

```text
/focal build a checkout screen for a food-delivery app
```

A [focused change](./reference/build.md) gets a concrete design, the reason
for it, the affected behavior and a way to check it. When implementation is
part of the request, Focal applies those decisions during the work.

For a whole screen, a complex handoff or an explicit request, the
[full Screen Spec](./reference/screen-spec.md) covers the following.

- **Goal** names the person, situation, desired outcome and evidence or assumptions.
- **Screen**—organizing intent, register, audience, and action model.
- **Information** connects each section's necessary facts and actions to a way to meet the need or a dependency to verify.
- **Disclosure**—what appears Now, On-demand, or Never.
- **Decision** describes how to discover and operate controls, what they affect and how to tell what happened.
- **Hierarchy**—the intended attention order and focusing mechanism.
- **States**—the variants this screen can actually enter, including success, partial, permission, and recovery behavior when relevant.
- **Gates**—an unscored check of the proposal, with a reason when a gate is not applicable.

See [an example with optional follow-up scheduling](./reference/build-example.md).

### Review a screen

```text
/focal review this import preview
```

An ordinary review says what works, what gets in the way, what to change first
and what to preserve. It applies the day-one question and checks the familiar
path for someone who skips the feature, but it does not print scores or force
a register or state inventory. See [the compact review guide](./reference/critique.md).

### Explore alternatives

```text
/focal explore whether this control belongs in the existing editor
```

Focal holds the same task, content, constraints and failure case steady while
comparing the current or simplest approach with meaningful alternatives. See
the [exploration guide](./reference/explore.md) for a small experiment plan.

### Audit a screen

```text
/focal audit this dashboard
```

Use `audit` only for a formal audit, scorecard or a
matched prior scored review. A plain request to review is unscored.

Point the agent at a frame, screenshot, component, route, prototype or running product. Focal leads with the biggest consequence for the user and explains what to fix first or preserve. It checks purpose, action and predicted result separately on each device. A consequential comprehension failure caps the band at Solid. Compare revisions within each device against a matched baseline.

- **Verdict**—Yes or No for One Screen, One Clear Intent when intent is evidenced; `N/E—insufficient evidence` when it cannot be assessed, plus the largest supported local problem.
- **Goal, Coverage and Basis** explain whose job is being assessed, the scope of the evidence, material gaps and a confirming check.
- **Comprehension** checks purpose, action and predicted result independently for each device.
- **Scorecard**—Information Architecture, Progressive Disclosure, and Visual Hierarchy scored `0–4`, with the native `/12` total only when all three dimensions are evaluable.
- **Affordances** groups unmet needs, cues, interpretations and verified outcomes in a standalone audit. Each cause affects at most one discipline. A verified interaction failure can block release even if it falls outside all three rubrics. Product Judgement uses its own combined report.
- **Issues**—P0–P3 findings with exact locators and concrete fixes.
- **Top moves**—up to three high-leverage changes; fewer when fewer are justified.
- **Next**—structural-before-executional sequencing and any Compass, Flywheel, or Soul handoff.

**3/4 (75%) in every criterion is solid design.** A high total cannot offset a weaker criterion. A 4/4 (100%) is exemplary and optional. Keep what works when a change would only raise the score.

Every score must explain **evidence → consequence → rubric anchor → recommended change, if any**; for a strong `3/4`, use `None justified by the evidence` when no supported change is warranted instead of inventing a gap. A `3/4` is the normal target for strong professional work. A `4/4` means above-and-beyond, unusually effective execution and is intentionally uncommon. A total without those row-level explanations is invalid.

Visual Hierarchy requires rendered layout or concrete style/order evidence. Naming a primary action establishes its role, not its visual prominence; when presentation evidence is absent, mark Visual Hierarchy `N/E—insufficient evidence` and omit the native total, average, band, and weakest-dimension ceiling.

See the [locked review output](./reference/review.md#output-format) and the collection’s [shared audit contract](https://github.com/kvncnls/product-judgement#shared-audit-contract).

## Give it context

The more Focal knows about the user, intent, business goal, constraints, stakes, device, frequency, and surrounding flow, the more useful its decisions become. Include a PRD, research, analytics, requirements, or codebase when available. If a state is not visible or verifiable, the audit marks it `not shown` rather than inventing behavior. A missing variant can be a coverage gap without making the entire dimension N/E; a dimension is `N/E—insufficient evidence` when the available evidence cannot support its rubric.

## What is inside

```text
focal/
├── SKILL.md
├── reference/
│   ├── build.md
│   ├── screen-spec.md
│   ├── build-example.md
│   ├── critique.md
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
INTENT     Whose goal, in what situation, with what evidence of success?
CONTROLS   required action → cue → interpretation → operation → affected scope and result
REGISTER   task: focused action · hub: ranked routes · exploration: content leads
IA         consider all requirements together · group meaningfully · label plainly
DISCLOSE   Now / On-demand / Never · fit decision load to audience and stakes
DECIDE     minimize unnecessary choices · infer before asking · keep context nearby
SHOW       make consequences legible; use a preview or visualization when it helps
STATE      specify only applicable variants, including success, partial, permission, and recovery
EVIDENCE   N/E only when a dimension's rubric lacks support; omit total, average, band, and weakest-dimension ceiling if any is N/E
HIERARCHY  one intended attention order · strongest treatment matches the action model
NEVER      hide price, requirements, consequences, or controls needed now
```

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
