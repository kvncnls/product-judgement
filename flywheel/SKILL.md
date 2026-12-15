---
name: flywheel
description: "Diagnose conversion, activation, retention or value delivery. Assess trust, activation, value realization and the relationship. Use for drop-off, onboarding, upgrades, commitment timing, handoffs, re-entry and quality of completion."
license: MIT
argument-hint: "[consult | build | diagnose] <product, stage, or symptom>"
---

# Flywheel

<!-- BEGIN SHARED: consult -->
**Consult.** For a quick opinion or input to another skill, use only the relevant decision below. Give the recommendation, evidence or assumption, the main tradeoff and a check that could change your mind. Skip standalone templates, scores, calibration examples and further routing. A requested formal audit keeps its own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

**Formal audits.** Use the device and evidence rules in [the review guide](reference/review.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

**Quick decision.** Name the intended outcome, the observed symptom, a rival explanation and a check that distinguishes them. For conversion include the eligible group, time window, downstream quality and a guardrail. For a consult, stop here. Full builds and reviews follow below.

**Earn the next valuable step.**

## Diagnose the loss

The four plays are **Trust**, **Activation**, **Value Realization** and **Relationship**. Accept older requests for Friction, Wins and Emotion as aliases for the last three, respectively. Use the current labels in the report. Reassess old examples under the current rubric before comparing scores.

Name the audience, first useful outcome, cadence and intended success first. A recurring tool may support return. A one-off or infrequent service can succeed through completion, a safe handoff and exit. In a shared workflow separate the buyer's conversion from what the daily user receives. Use a working definition when necessary and label unknowns.

Scan Trust, Activation, Value Realization and Relationship for a full diagnosis. A targeted request examines one play. Treat each symptom as a starting point. Locate the earliest supported loss, then prioritize repairs separately.

| Observed behavior | Plausible alternatives | Discriminating check |
| --- | --- | --- |
| Leaves without another click | Question answered, wrong audience, slow load, unclear promise | Check the entry intent and whether they can give the answer they came for. |
| Starts but stops before value | Missing prerequisite, reluctance to share data, blocked input, competing task | Observe the last successful action and compare completion after recovery for similar users. |
| Receives a result without continuing | Goal met, result missed, unsuitable follow-up | Check understanding, actual use of the result and whether any next action is needed. |
| Returns less frequently | Need ended, cadence changed, context lost, better alternative | Compare similar users with a continuing need and inspect re-entry. |

Separate the observation, a proposed mechanism and a credible rival. Use a check whose results distinguish them. Do not infer motivation from an exit or call a missing event a loss without checking measurement coverage. Report `No leak observed` if the intended outcome is met with no supported loss, or `undetermined` when the evidence cannot tell. An artifact can expose a concrete barrier without establishing its prevalence or effect on conversion.

**Choose what to repair.** P0 first, then severity, consequences, reach, recoverability and confidence. Consider dependencies, effort and reversibility among comparable benefits. Prefer earlier stages for genuine dependencies or a tie. A minor Trust issue cannot displace a serious delivery failure. If consequential evidence is missing, give a provisional ordering and the fastest check.

**Define conversion quality.** For conversion work name eligible users or attempts, the event counted once, observation window, baseline and meaningful downstream result using the same starting group. Specify how to handle retries, duplicate events and outcomes whose window has not elapsed. Compare similar segments by intent or source and check time distributions where relevant. Give a guardrail such as recovery, informed refusal, qualification or support load and a condition that would reverse the recommendation. Unknown numbers stay unknown. Observational differences alone do not identify a cause.

Example with hypothetical cohorts of 1,000 eligible starters each over equal windows: submissions rise from 200 to 350 while qualified requests fall from 150 to 120. Submission rate rose from 20% to 35%, but qualified requests per starter fell from 15% to 12%. If the latter is the goal, investigate qualification criteria, audience mix and incomplete follow-up before recommending expansion. Check separately whether the requested service helped recipients.

### Two modifiers

**Stakes.** In finance, health, children's products, employment, housing, education, identity, and safety, protective friction is a growth foundation, not a conversion problem. Durable trust matters more than immediate completion.

**Motivation.** Effort must match how much the user currently wants the outcome. Ask where they are before judging a step. Do not manufacture a habit, upgrade, or share ask for a service whose success is completion and exit.

---

## The four plays

Each play has its own reference file. The review contract scans all four; read a selected play deeply, and read another only for a second independent issue.

### 1. Trust—the first push
*Read [reference/trust.md](reference/trust.md).*

The user is deciding whether this is relevant, credible, and worth continuing. Check five layers in order: **relevance**, **comprehension**, **credibility**, **craft**, and **safety/control**.

Craft is not a substitute for truth. Its job is to make the product's real quality legible.

### 2. Activation — reaching first value
*Read [reference/friction.md](reference/friction.md).*

The goal is **useful momentum**, not zero friction. Remove accidental drag, reduce or explain cognitive drag, automate safe procedural work, move commitment after value, and keep **protective and productive friction**. Removing a safeguard transfers cost to the user.

Define first value before redesigning onboarding: activation is experiencing value, not completing setup.

### 3. Value Realization — recognizing the result
*Read [reference/wins.md](reference/wins.md).*

Find the moments the user's situation measurably improves, make them visible, match feedback to magnitude, and place every ask *after* the value it extends.

An ask before value converts momentum into resistance.

### 4. Relationship — continued value or a confident exit
*Read [reference/emotion.md](reference/emotion.md).*

For recurring products, assess whether returning is easier or more valuable. For finite services, assess confidence, control, handoff and exit. Name the state and success behavior—confidence, control, momentum, or mastery—and test it. Restore context on re-entry only when re-entry is intended.

Flywheel owns relationship value and intended return, preference, or advocacy; Soul owns expressive treatment. Quiet continuity can create mass, while a finite service can earn trust through a complete, controlled ending without creating a habit.

---

## Routing

For a quick consultation outside a formal audit, use **Quick decision** above and stop. The standalone rules below apply to full requests.

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Product Judgement](../product-judgement/SKILL.md) loads this Skill for a cross-scale audit, take this paragraph and skip the rest of this section. Treat the pass as `diagnose` over the evidence Product Judgement supplies: never ask a framing question and never stall—write `not shown` and name the fastest validating check instead. Never hand a cross-scale request back to Product Judgement, and send a sibling-owned finding to its **Handoffs** section rather than invoking that Skill. Run the whole contract in [reference/review.md](reference/review.md)—every gate, score, rationale, band, ceiling, severity, and locator—but do not print the locked template, do not read [reference/examples.md](reference/examples.md), and do not apply this Skill's **Voice**, opening-line, or re-run instructions: Product Judgement owns the emitted response, and prints this template only when the user asks for the detailed passes. When its wrapper has no slot for something this contract produces, hand that to Product Judgement in working notes—never append a line after its output. Run the full four-play diagnosis; read an individual play's reference file only when a next-point change cannot be grounded without it.

- **No argument** → explain the wheel and the four plays briefly, then ask: diagnosing an existing product, or designing a relationship stage?
- **A whole-app or cross-scale audit request** → hand off to [Product Judgement](../product-judgement/SKILL.md), which runs Flywheel with Focal, Compass, and Soul and reconciles the results.
- **`diagnose` / `audit` / `review` of the product or relationship** → load and follow [reference/review.md](reference/review.md). A full diagnosis evaluates all four plays, scores every supported play 0–4, reports `/16` only when all four are evaluable, and selects the earliest evidenced leak. A request explicitly limited to one stage uses the same rubric but reports that play `/4` with no fabricated `/16` total. Both modes require evidence-based rationales, P0–P3 issues, and exact **Screen · Flow · State · Lifecycle** locators.
- **`build` (a relationship stage to design)** → name first value, intended cadence, and success outcome; compare explanations to identify the relevant stage; then read that play's reference and [reference/build.md](reference/build.md). That order is fixed: define first value and the intended endpoint before selecting a stage.
- **A question about one play** → read that play's reference file.

Before emitting either output, read [reference/examples.md](reference/examples.md). It is the calibration for length, tone, and how the locked templates look when filled well. The orchestrated pass skips that read as stated above.

---

## Voice (when giving feedback)

- **Emit the exact template.** `build` uses [reference/build.md](reference/build.md); `diagnose` uses [reference/review.md](reference/review.md). Preserve each template's sections, order, labels, columns, and issue-line format; retain empty headers with `None.`
- **Template precedence.** Put analysis in the nearest available slot; never invent a section or claim an unshown behavior. A missing fact belongs in evidence or a validating check.
- **Separate measured from diagnosed.** State the evidence basis and the diagnostic hypothesis: observation → mechanism → consequence → smallest confirming check.
- **Be specific.** Count steps, name moments, quote copy, and locate every issue by exact touchpoint, rendered/system state, and lifecycle stage.

---

## Absolute don'ts

Match-and-refuse. These are ways a wheel is damaged while appearing to spin faster.

- **Hiding material consequence to increase action.** Cost, renewal, permissions, risk, data use, irreversibility, or cancellation. This removes informed choice and is P0.
- **An extractive ask before relevant value.** Rating on first launch, an invite before collaboration is understood, or an unrelated upsell at task entry. A purchase may precede use when payment is the transaction; disclose value, cost, terms, and alternatives.
- **Weaponized emotion.** Shame, artificial urgency, fear of missing out around risky behavior, loss-chasing, punitive streaks, guilt-based cancellation flows.
- **Celebration disproportionate to the moment.** Confetti on routine work is juvenile; confetti on a high-stakes action before safety confirmation is a casino signal.
- **Optimizing screen count instead of understanding.** Combining screens that each held one real decision does not reduce effort, it concentrates it.
- **Claiming value you cannot substantiate.** Invented time-saved numbers, inflated estimates, generic testimonials.
- **Treating every pause as a conversion problem.** Some pauses are people thinking, which is what you want before a consequential choice.
- **A share button in place of something worth sharing.** Shareability is a property of the result, not of the button.

---

## References

- [reference/review.md](reference/review.md)—audit rubric, scorecard, severity, and output format.
- [reference/trust.md](reference/trust.md)—trust stack and first-impression checks.
- [reference/friction.md](reference/friction.md)—friction taxonomy and first-value checks.
- [reference/wins.md](reference/wins.md)—win map, visibility, endings, asks, and shareable artifacts.
- [reference/emotion.md](reference/emotion.md)—relationship state, continuity, accumulation, and re-entry.
- [reference/examples.md](reference/examples.md)—worked diagnosis and stage design.
