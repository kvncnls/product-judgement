# Flywheel

Does the result justify what people spend in time, money, effort and attention? Flywheel helps you decide when to ask for a commitment, how soon someone can get a useful result and whether another visit makes sense.

> **Earn the next valuable step.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

Flywheel finds where a product loses value and decides which relationship stage to fix first. Establish the intended cadence and success outcome before judging return, frequency, conversion or engagement. Recurring products may need return and advocacy. Finite or infrequent services may succeed through completion, safe handoff and exit. Flywheel does not buy attention or prescribe a growth channel.

[Compare the five shared modes and see example prompts](./SKILL.md). Only Signal offers Brief and Challenge.

## Modes

- **Consult** — a short, unscored recommendation with its tradeoff and check.
- **Build** — an unscored relationship change with scope, first value, earned
  asks, guardrails and a smallest pilot or validation check.
- **Review** — an ordinary, unscored critique of what works, what costs the
  person, what to preserve and what to repair first.
- **Explore** — meaningful alternatives against the same task and baseline,
  including a no-new-feature or no-new-ask direction where credible.
- **Audit** — an explicit formal diagnosis using the native four-play rubric
  and `/16` rules in [reference/review.md](reference/review.md).

Every mode applies the relationship question from day one. Check cumulative
complexity, maintenance, support, the path for people who skip the feature and
whether a finite service should end cleanly instead of manufacturing return.

Where [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal) owns decisions inside a screen and [Compass](https://github.com/kvncnls/product-judgement/tree/main/compass) owns movement through a journey, Flywheel owns whether those experiences build momentum across the relationship.

## The method

Start where someone actually lands. Compare what the product supports with what it communicates and what people can explain unprompted. Define the useful change relative to the person's current alternative, including effort, cost and risk. Apply the same four plays to an app, a marketing site, documentation or a lesson.

| Play | Relationship question | Typical loss |
|---|---|---|
| **Trust** | Can I tell what I can do or learn, why it matters, what supports it and where to begin? | The opportunity or commitment is unclear. |
| **Activation** | Can I reach a useful result at a reasonable cost? | Setup or a demonstration is mistaken for the first benefit. |
| **Value Realization** | Can I recognize and use the result? | The right answer arrives but the recipient cannot act on it. |
| **Relationship** | What makes another visit useful, or lets me finish with confidence? | People return to retry the same failure, or leave unsure of the outcome. |

Trace what was **promised, demonstrated, delivered, perceived and realized**. These distinctions carry no points. A sample can help a buyer decide whether a service fits. A practitioner may still need results from their own data. On a marketing page, a visitor who correctly rules out an incompatible product can succeed without clicking. An unexplained exit remains unknown.

For recurring work, connect the first benefit to what remains useful, the next need, the reason to return and a distinct second benefit. Dependable fresh answers can suffice without stored history. Measure time from eligible start to first benefit, then from first to second. The [repeat value rate](reference/emotion.md) counts unique repeat successes among eligible first-value recipients with a complete observation window. Show pending cases separately. A one-time service can earn full marks with a confident exit.

Scan upstream to downstream, distinguishing successful exits from lost value. Report the earliest supported loss separately from the highest-priority repair. Prioritize safety and severity, then compare consequences, reach, recovery, confidence, dependencies and cost. Stage order breaks ties.

A **relationship leak** is the first point where momentum materially drops against the intended outcome: before engagement, before first value, after value but before recognition or completion, or after repeat use when repeat use is intended. A finite or infrequent service is not defective merely because users do not return. The audit can identify evidence and association, but it does not prove causality without research or experiment data.

### When a product asks for more

> If we designed the relationship with the user from day one, would we still ask them to do this, at this moment?

Flywheel applies this question in consults, builds and reviews. An invitation
can help an author who needs a reviewer. The same invitation stacked with a
survey and an upgrade can make it hard to get back to the draft. Flywheel
explains what to keep, what can wait and what someone can still do if they
decline.

## Flywheel Relationship versus Soul

Flywheel’s Relationship play is about substantive relationship behavior: continuity without reconstruction, accumulated value, meaningful preference, and the product’s intended return or completion outcome. [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul) owns authored treatment and memory: which working moments deserve expressive craft and how much. A product can have a strong reason to return with quiet treatment, or a finite service can end with a clear, controlled handoff.

## What “build a stage” means

A stage is one relationship transition, not a screen and not the whole lifecycle. Building a stage means designing the product behavior that helps a defined audience move through one play—for example:

- from first encounter to willing engagement through **Trust**;
- from engagement to first value through **Activation**;
- from first value to recognized value and an earned next step through **Value Realization**;
- from repeat use to continuity, preference, or advocacy through **Relationship**, when recurring use is intended; otherwise, through a confident completion and exit.

The Stage Spec may touch several screens or states. Focal and Compass still own their local structure and path.

## When to use Flywheel

Reach for Flywheel when people arrive but do not trust, activate, recognize value, complete, return, convert after value, or develop a durable reason to stay, as those outcomes apply. Use a full diagnosis when the leaking stage is unknown; use a targeted stage review when the stage is already established and you need depth. If the intended outcome is met and no supported loss appears, report `No leak observed` and give a validation check instead of inventing a fix.

Flywheel does not own:

- screen composition—that is [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal);
- route clarity, step count, or state across one journey—that is [Compass](https://github.com/kvncnls/product-judgement/tree/main/compass);
- expressive treatment or memorable authorship—that is [Soul](https://github.com/kvncnls/product-judgement/tree/main/soul);
- paid acquisition, SEO, campaign planning, analytics instrumentation, experiment statistics, or manufacturing product-market fit.

Use [Product Judgement](https://github.com/kvncnls/product-judgement/tree/main/product-judgement) when the question crosses several scales.

## Install and update

See the collection’s [installation and update guide](https://github.com/kvncnls/product-judgement#install) for the Skills CLI, Claude Code, Codex, Cursor, manual folders, and generated single-file bundles.

## Use

The slash-command examples below use Claude Code folder installs. Invoke `/flywheel` explicitly, or ask an agent with the Skill installed. With the Claude Code plugin, use `/product-judgement:flywheel`; the coordinating Skill is `/product-judgement:product-judgement`. Other agents use their own picker or invocation, or the Skill name.

### Diagnose the relationship

```text
/flywheel diagnose why activated users do not come back
```

A full diagnosis returns:

- **Verdict**—the earliest evidenced relationship leak, `No leak observed`, or the evidence gap that prevents ordering, plus one stage to fix first when needed.
- **Coverage and Basis**—the exact Screen · Flow · State · Lifecycle reviewed, evidence gaps, and a confirming behavior or metric.
- **Value and return**—an unscored account of the first encounter, evidence of the benefit and the reason for another use or a successful exit.
- **Conversion assessment**—how to verify the user outcome and, where relevant, qualified conversion and repeat value.
- **Scorecard**—Trust, Activation, Value Realization, and Relationship scored `0–4` when supported, for a native total of `/16` only when all four are evaluable.
- **Issues**—P0–P3 findings ordered by severity and impact, with stage order breaking remaining ties, with exact locators and concrete fixes.
- **Fix this first**—one stage, or `None—no leak observed; validate <check>`, with no invented intervention.
- **Handoffs**—local screen, journey, or authored-treatment work owned by Focal, Compass, or Soul.

A targeted stage audit scores only the selected play `/4`. The other three rows are `N/E—outside targeted scope`; Flywheel does not turn a one-stage review into a synthetic `/16` total or common band. A full diagnosis evaluates all four plays, but any play whose rubric is unsupported is `N/E—insufficient evidence`; any `N/E` prevents a `/16` total, average, band, or weakest-play ceiling and makes ordering provisional where the missing evidence matters.

**3/4 (75%) in every criterion is solid design.** A high total cannot offset a weaker criterion. A 4/4 (100%) is exemplary and optional. Keep what works when a change would only raise the score.

Every evaluated score must explain **evidence → consequence → rubric anchor → recommended change, if any**. For a `3/4`, use `None justified by the evidence` when no supported change is warranted. A `4/4` means above-and-beyond, unusually effective execution and is intentionally uncommon.

See the [locked diagnosis output](./reference/review.md#output-format) and the collection’s [shared audit contract](https://github.com/kvncnls/product-judgement#shared-audit-contract).

### Get a quick recommendation

Try “Should we ask people to refer a colleague after their first import?”
Flywheel checks whether the person has received a useful result yet and
whether sharing would help anyone. A consult gives a short recommendation,
the main tradeoff and a check that could change it.

### Build a relationship stage

```text
/flywheel build the first-value stage for a budgeting app
```

For a [focused change](reference/build.md), Flywheel shows how the request
fits into the existing task, what people gain, what to preserve and how to
check the result.

For a whole stage, an explicit spec request or a complex handoff, the full
[Stage Spec](reference/stage-spec.md) covers the following decisions.

- **Stage**—one play, audience, first value, intended cadence, success outcome, stakes, and relationship transition; finite services may define success through completion, handoff, and safe exit.
- **Evidence / assumptions**—supplied facts separated from proposal assumptions.
- **The leak**—what is being lost, the diagnostic hypothesis, and the fastest confirming metric or behavior.
- **The design**—the first encounter, the useful change and a reason to return or finish, scoped to the selected play.
- **State / applicability inventory**—only relevant completion, partial completion/failure, permission, recovery/retry, cancellation/abandonment, decline, and no-ask states, with N/A reasons for inapplicable states or gates and unknown behavior labeled.
- **Conversion assessment**—how to check the user outcome, timing, repeat benefit where appropriate and potential harm.
- **Friction kept**—productive or protective effort retained deliberately.
- **The ask**—what value precedes a commercial or social request; declining preserves already-earned value, and any foregone benefit is explicit and noncoercive.
- **Gates**—binary, unscored checks marked pass, fail with a reason, or N/A with a reason.

See the [first report example](./reference/build-example.md).

## Give it context

Provide the audience, product promise, first value, business model, stakes, funnel or cohort evidence, lifecycle behavior, and known constraints. A PRD, analytics, research, support themes, experiment history, and codebase help separate a visible symptom from a plausible cause. Flywheel labels uncertain claims and names a confirming test instead of presenting correlation as proof.

## What is inside

```text
flywheel/
├── SKILL.md
├── reference/
│   ├── trust.md
│   ├── friction.md
│   ├── wins.md
│   ├── emotion.md
│   ├── diagnosis.md
│   ├── review.md
│   ├── build.md
│   ├── stage-spec.md
│   ├── build-example.md
│   └── examples.md
├── README.md
├── LICENSE
└── agents/
    └── openai.yaml
```

## Quick reference

```text
ENTRY     check what a newcomer can do or learn and what they understand without prompting
VALUE     compare promise, demonstration, receipt, recognition and actual use against the job
RETURN    trace the next need, reason to choose this product and second benefit, or verify exit
DIAGNOSE  define success, compare rival explanations and identify a distinguishing test
MEASURE   eligible starters, unique completion, window, baseline, downstream quality and guardrail
PRIORITY  repair by severity, then impact and feasibility, using stage order for ties
FRICTION  remove accidental and cognitive drag · keep protective and productive effort
ASKS      consider requests together · check timing · preserve earned value when declined
NEVER     hide cost, permission, risk, or reversibility to increase action
```

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
