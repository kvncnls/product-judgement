# Shape

> **Design and improve the whole product experience.**

Use Shape to review an existing experience, design a new one or compare alternatives. Select a design or open a project and try this prompt.

```text
Review this design $shape
```

No brief or prior Signal session is required. Shape first looks at what the design communicates, then investigates how the relevant code works. It recommends what to change first and explains which assumptions could change its advice. **Shape stays unscored.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

## When to use it

Use Shape when a decision spans several areas or the source of a problem is unclear. Even one onboarding flow may involve screen clarity, navigation, first value and how to acknowledge success. For a focused question, go straight to its owner below.

Use **consult** for a short recommendation, **design** for one proposal, **explore** for side-by-side alternatives, or **audit** for a full review. A general request to review an existing design defaults to an audit. When you ask to build a design proposal, Shape uses Design. Ask for **challenge** to start a one-question-at-a-time interview.

> If we had all of today’s requirements on day one, would we still design this product experience this way?

Shape starts from the outcomes and constraints, then checks the combined advice after the specialist reviews. It can recommend keeping an existing path, integrating a feature elsewhere or retiring a redundant step. The first action should move toward that design without disrupting what already works. For example, when a team suggests a signup form, a reminder and a welcome screen for saved searches, Shape checks whether people can already save privately. An optional alert on the saved search could reuse their filters and leave ordinary saving alone.

## How the Skills work together

A full audit considers Focal → Compass → Flywheel → Soul in that order, using the same goal, constraints, evidence and open questions. It evaluates only the applicable areas. For other decisions Shape starts with the question that could change the most work and brings in only the reviewers needed. Shape can consult an owner even for quick advice. A consulted skill returns its answer directly.

| Question | Primary owner |
|---|---|
| Can someone tell what matters here, what they can do and what will happen? | [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal) |
| Can they find a route, complete the task, recover and verify the result? | [Compass](https://github.com/kvncnls/product-judgement/tree/main/compass) |
| Do they get the promised benefit and a useful reason to return or a successful exit? | [Flywheel](https://github.com/kvncnls/product-judgement/tree/main/flywheel) |
| Which working moments benefit from distinctive treatment or restraint? | [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul) |

On an informational landing page, Flywheel can check whether visitors can make an informed choice and Soul can assess the first impression. A plan picker brings Focal into scope. Compass applies when reaching the answer involves navigation or a handoff.

Shape asks which questions matter to the task, then what the evidence can answer. An unrelated area is outside scope. A relevant question with missing evidence stays open. A quiet confirmation can still give Soul evidence that people recognize a result.

Shape evaluates what people experience before assigning one owner to each repair. If an animation covers an instruction and people have to dismiss it, Soul can fix the interruption while Focal records the hidden instruction and Compass records the extra step. Shape recommends the repair once.

Shape revisits earlier recommendations when later evidence changes the premise. If account creation is needed only to save a public sample, making signup more prominent could make the sample harder to find. Shape can recommend showing the sample first and keeping sign-in at Save. Private data still needs protection.

## What it returns

A formal audit leads with a short overview of the opportunity when relevant, UX readiness, what can proceed now and what to improve first. A prototype can be ready for a test while production rollout remains undecided. A critical failure on any supported input blocks a positive release recommendation. Comparisons report gains and regressions within each device against a matched baseline.

- **Verdict**—the largest cross-scale issue and the kind of work the product needs.
- **First impression and working understanding**—what the design appears to offer, what investigation uncovered and which user and business goals are supported or inferred.
- **Coverage and Basis**—the exact Screen · Flow · State · Lifecycle reviewed, material gaps, evidence type, and a confirming check.
- **Native assessments per device**—Focal per screen, Compass per independent journey, Flywheel per audience and intended outcome, Soul per journey with individual moments identified. Focal, Compass and Soul retain `/12` and Flywheel retains `/16` for a complete assessment. Rationale and evidence accompany each score. Different screens, roles and tasks stay distinct when the findings change.
- **Cross-scale issue ledger**—deduplicated P0–P3 findings with one primary owner and exact implementation locators.
- **Priority changes**—up to four supported changes ranked by severity, consequence and dependency. A review can recommend keeping the current design.
- **Handoffs and validation**—who owns the remaining work, how to check the outcome against a baseline and what would reverse the recommendation.

**3/4 is the minimum for each criterion.** A lower score means poor design in that area. A 4/4 is exemplary. Shape explains the scale once and keeps each reviewer’s scores separate.

Every component score explains **evidence → consequence → rubric anchor → smallest next-point change**. A strong `3/4` may say `None justified by the evidence`. Shape keeps evidence strength, quality and severity separate. It never combines native totals into a product score.

An unsupported dimension receives `N/E—insufficient evidence`. A missing variant need not invalidate an otherwise supported dimension. An incomplete scorecard receives no total, average, common band or weakest-dimension ceiling. Unknown behavior becomes a validation check. Soul Readiness remains unscored.

## Use

With a Claude Code folder install, use `/shape`. With the plugin, use `/product-judgement:shape`. Other agents have their own picker or invocation.

```text
/shape audit the app
```

You can point the agent at a codebase, live product, prototype, Figma or Paper frames, screenshots, or a product description. A codebase is recommended because it can expose routes, state transitions, persistence, validation, copy, failure behavior, and re-entry that static frames cannot prove.

For Figma or Paper, select the relevant frames and any available loading, empty, error, success, permission, interruption and re-entry variants. Shape marks unsupported behavior `not shown`.

## How Shape finds context

1. **Read the design as a newcomer.** What does the entry suggest, who might benefit, where would they start and what would they expect to happen? Shape keeps this interpretation separate from any brief and from evidence of what real people understood.
2. **Trace the relevant implementation.** Shape checks the route, permissions, actions, state changes, recovery and actual result against that first impression. It checks available project documents, tests, research and any applicable Signal brief. A static design can still be reviewed. If only source is available, Shape tries to render it and flags any behavior or appearance it cannot verify.
3. **Decide what still matters.** Shape distinguishes the person's goal and observable success, what the product promises and the business objective. It considers a plausible alternative and asks whether it would change the advice. A verified problem can be addressed while other questions remain open.

Missing technical facts call for inspection or a focused test. Shape consults [Signal](../signal/SKILL.md) when a disputed assumption about need, value or investment could change a decision. It preserves the status of each material claim, its evidence and the limits of any investment recommendation. If only you can supply a consequential fact and the decision depends on it, Shape asks one focused question. Otherwise it proceeds with the evidence and names the assumptions that matter.

For a proposed change, Shape specifies what to compare, what could go wrong and what would change the recommendation. When prototyping is requested, Design Lab is optional. After a trial, Shape separates whether the interaction worked, whether people understood it and whether they got the intended result.

## Install and update

Install all four reviewers for full coverage. A reviewer with no relevant task is `Outside scope`. A missing applicable reviewer gets `N/E—Skill not installed` and makes the combined recommendation provisional. If a cross-area request has fewer than two applicable reviewers available, Shape offers the available local review. Use the complete plugin or installer in the [installation and update guide](https://github.com/kvncnls/product-judgement#install).

## Boundaries

Shape gives product and design advice. The host workflow handles implementation. A review defaults to observation. A live submission, purchase or other consequential action requires authorization for that effect. Shape identifies what it could verify safely and what remains simulated or unknown.

For detailed local design work, use Focal’s Screen Spec, Compass’s Flow Spec, Flywheel’s Stage Spec or Soul’s Moment Spec.

## What is inside

```text
shape/
├── SKILL.md
├── README.md
├── LICENSE
├── reference/
│   ├── audit.md
│   └── design.md
└── agents/
    └── openai.yaml
```

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
