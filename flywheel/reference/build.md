# Flywheel Build—the Stage Spec

Read this reference only for a `build` request or when turning a reviewed relationship stage into a proposal. It owns the build workflow, the Stage Spec, state applicability, and unscored gates. A build is a proposal: supplied facts are evidence, while unspecified behavior is a proposal assumption or an evidence check. A finite or infrequent service may be designed to complete, hand off, and exit; do not add a recurring habit, upgrade, share, or retention objective without an intended product outcome.

## The workflow

1. **Frame the relationship.** Start with the person, their job or question, current alternative, stakes and the useful change relative to the effort, cost or risk. Separate first benefit, final success and any business objective. Match success to the cadence. On a marketing page, in documentation or in a lesson, specify what someone should be able to explain, decide or apply even if they leave immediately.
2. **Name one stage and its leak.** Choose Trust, Activation, Value Realization, or Relationship. State what is lost there today, or what would be lost if the stage shipped poorly. Give a diagnostic hypothesis when evidence supports one, and label assumptions.
3. **Run one play.** Read that play's reference and apply its checks deeply. A stage build is focused; it does not redesign the other three plays.
4. **Design the stage.** Show what people can do or learn at the actual entry, why it matters, evidence, where to begin and what it requires. Propose an unprompted check. Use the value distinctions in [Flywheel](../SKILL.md) to show what the stage promises or demonstrates, how the relevant result reaches the person and how they can recognize and use it. Name dependencies outside this stage without redesigning them. Hand screen structure to Focal, route mechanics to Compass and expressive treatment to Soul.
5. **Place or refuse the ask.** If the stage contains an upgrade, invite, share, rating, subscription, or other commercial or social ask, put it after the related value. State what declining preserves and any real foregone benefit. If the product has no justified ask, write `None—no ask on this stage`; do not invent one.
6. **Inventory applicable states and exits.** Select only the states this stage can enter from completion, partial completion or failure, permission, recovery or retry, cancellation or abandonment, decline, and no ask. For each selected state specify what is visible, what remains available, what context is retained, and how the user exits or recovers. Give `N/A—<reason>` for a named state or gate that cannot apply. Do not turn an unknown behavior into an implementation claim.
7. **Test the outcome.** For recurring use, name the next real need, why someone would choose this product again, what remains useful and what counts as a second benefit. Reliable fresh utility can suffice. For finite use, show how someone can verify completion, act independently, hand off or leave. For unknown cadence, specify how to find out. Keep these links brief and conditional when they sit outside the selected stage.

## Output format: use this exact structure

Return this template in order. Mark `[x]` only when the proposal actually satisfies a gate; keep `[ ]` with a short reason otherwise. Gates are unscored. Use `N/A—<reason>` for an inapplicable state or gate; a justified N/A is not a failed gate. Repeat design and state bullets when needed, but do not add a universal state checklist to a stage that does not need it.

```text
**Stage:** <name>—the <Trust | Activation | Value Realization | Relationship> play, for <who>.
**User goal:** <job or question, current alternative and improvement relative to cost, effort or risk>
**First value:** <the event that changes the user's situation>   ·   **Success outcome:** <the outcome that defines success for this product>   ·   **Cadence:** finite | one-off | infrequent | recurring | unknown
**Stakes:** low | medium | high

## Evidence / assumptions
- Evidence: <supplied facts, artifact observations, or `None.`>
- Proposal assumptions: <assumptions required to make the design concrete, or `None.`>

## The leak
- Today: <what is lost here, and the evidence—measured, diagnosed from an artifact, or `not shown`>
- Hypothesis: <the mechanism that may explain the loss, or `None—insufficient evidence`>
- Alternative: <another explanation and what would distinguish it>
- Confirm with: <specific behavior or eligible cohort, unique event, window, comparison and downstream outcome per starter>
- Reconsider if: <harm to watch and a result that would change the choice>

## The design
- First encounter: <opportunity, benefit, proof, starting point and cost. How to check understanding without prompting>
- <what the user encounters in order and how it serves the job>
- Value: <distinguish a sample or promise from a delivered result, how the person recognizes it and how to verify application>
- Return or exit: <next need, retained or renewed benefit and evidence of a second outcome, or a successful ending>

## State / applicability inventory
- Applicable states: <only the relevant states selected from completion, partial completion/failure, permission, recovery/retry, cancellation/abandonment, decline, and no ask>
- <state>: <visible status, available action, retained work/context, and recovery or exit>
- N/A states or gates: <candidate states or gates that do not apply, each with a reason, or `None.`>
- Unknown behavior: <the next evidence check or explicit proposal assumption, never an invented implementation>

## Conversion assessment

- <device and whether this is a measurement plan or observed results>
- <user outcome and check, business outcome and qualifying conversion only where intended>
- <unique eligible population, start, time to first value, window, attribution and baseline>
- <when recurring, time from first to second benefit and share of eligible first-value recipients achieving it within a full window. Exclude duplicate attempts and distinguish unknown outcomes>
- <downstream quality check, potential harm and what would reverse the recommendation>

## Friction kept
- <any effort deliberately preserved—protective or productive—and why removing it would cost more than it saves>
- None, if nothing here protects the user.

## The ask
- Ask: <the commercial or social ask on this stage, or `None—no ask on this stage`>
- Lands after: <the value the user has just received, or `N/A—no ask`>
- Declining changes: <what already-earned value remains, plus any explicit foregone benefit or real consequence, or `N/A—no ask`>

## Gates
- [ ] The person can discover what they can do or learn and assess the commitment
- [ ] The plan distinguishes demonstrating the benefit, delivering it and verifying its use
- [ ] First value and success fit the cadence, including a reason for repeat use or a confident exit
- [ ] The leak and diagnostic hypothesis are grounded in evidence or labeled as assumptions, and the confirming metric or behavior is named
- [ ] Every required step has a purpose the user could be told
- [ ] Applicable states and exits are inventoried only where relevant; N/A reasons and unknown behavior are explicit
- [ ] Protective and productive friction preserved
- [ ] Any ask lands after the value it extends; declining preserves value already earned and any foregone benefit is explicit and noncoercive; a no-ask path is stated when relevant
- [ ] Nothing here hides cost, consequence, permission, reversibility, cancellation, or recovery
```
