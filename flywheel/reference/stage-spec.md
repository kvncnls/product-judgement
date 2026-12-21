# Full Stage Spec

Use the [build decisions](build.md) for a whole stage, an explicit spec or
a detailed handoff. Lead with the change and what it lets the person do.
See the [first report example](build-example.md).

Read the chosen play's reference. Work through that stage in detail and flag
dependencies on other stages. On a marketing page, in documentation or in a
lesson, say what someone should be able to explain, decide or apply even if
they leave immediately. For recurring work, identify the next real need,
why someone would return and how to recognize a second benefit. When the
cadence is uncertain, say how to find out.

In **The design**, show how the proposed change fits the existing requests.
Explain which ones stay, move or disappear and what someone can still do
after declining. Keep distinct choices separate when they carry different
permissions or consequences. Use **The ask** to record any justified
commercial or social request, including when there is none.

## Output format

Return this template in order. Mark `[x]` only when the proposal actually
satisfies a gate. Keep `[ ]` with a short reason otherwise. Gates are
unscored. Use `N/A—<reason>` for an inapplicable state or gate. A justified
N/A is not a failed gate. Repeat design and state bullets when needed, but do
not add a universal state checklist to a stage that does not need it.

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
- [ ] Applicable states and exits are inventoried only where relevant. N/A reasons and unknown behavior are explicit
- [ ] Protective and productive friction preserved
- [ ] Any ask lands after the value it extends. Declining preserves value already earned and any foregone benefit is explicit and noncoercive. A no-ask path is stated when relevant
- [ ] Nothing here hides cost, consequence, permission, reversibility, cancellation or recovery
```

The gates are unscored checks of the proposal. A state unknown at build time
gets a constraint or evidence check, not an invented implementation detail.
