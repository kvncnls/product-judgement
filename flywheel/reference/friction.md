# Activation — reaching first value

Start with the job and the person's current alternative, including waiting or doing nothing. Compare the outcome and the effort, risk, cost and dependencies required on each path. Identify any work transferred to a teammate, recipient or support team. Keep protective steps and effort that improves the result.

## The six kinds of friction

The whole play turns on telling these apart. Two are waste; four are not.

| Kind | What it is | Default action |
|---|---|---|
| **Accidental** | Effort from poor execution—duplicate fields, unclear labels, broken validation, lost progress, repeated auth, needless context switching | **Remove it.** It serves nobody. |
| **Cognitive** | Effort to understand options, terminology, state, or consequence—dense screens, jargon, ambiguous choices, too many simultaneous decisions | **Reduce, sequence, or explain it.** |
| **Procedural** | Steps a process genuinely requires—account setup, verification, data import, configuration | **Remove what is inherited, automate what is safe, explain what remains.** |
| **Commitment** | Effort that asks the user to invest or decide—choosing a plan, inviting a team, entering payment, publishing | **Move it after value and confidence.** |
| **Protective** | Effort that prevents harm—transaction preview, destructive-action confirmation, permission explanation, risk acknowledgment | **Preserve it.** Make it clear and proportionate, never smaller. |
| **Productive** | Effort that increases ownership, quality, or future value—naming a project, choosing a goal, reviewing an AI output | **Keep it when future value exceeds present cost.** |

**Removing protective friction is not a speed improvement.** It raises completion and transfers the cost to the user, where it returns as support load, refunds, and lost trust. In finance, health, identity, and anything irreversible, protective friction *is* the growth foundation.

## The friction decision test

For every step, field, screen, and decision, answer all seven. If you cannot name the purpose, remove or redesign it.

1. What user or business purpose does this serve?
2. What would fail if it were gone?
3. Can the product infer it or defer it?
4. Does the user understand why it is required?
5. Is this the right moment to ask?
6. Does it increase safety, confidence, or future value?
7. Is the effort proportional to the user's motivation *right now*?

Question 7 is the one teams skip. The same form is reasonable from someone who arrived ready to buy and fatal from someone still deciding whether the product is real.

For a new demand, apply the [relationship question](../SKILL.md#the-relationship-question). Compare it with the existing work and asks. Check the purpose, value already received, natural cadence and what declining preserves.

## Define activation before redesigning onboarding

Onboarding is not a set of introductory screens. It is the path from expectation to first credible value.

**Name the first-value event as a change in the user's situation, not a completed setup step.**

| Weak activation | Strong activation |
|---|---|
| Created an account | Generated and used a meaningful output |
| Completed the tutorial | Completed the first successful transaction |
| Reached the dashboard | Imported data and received an actionable insight |
| Enabled notifications | Invited a collaborator who participated |
| Opened a documentation page | Used the example to resolve the error |
| Clicked “Check compatibility” | Identified a documented constraint that rules out the proposed migration |

Choose the earliest useful change for the specific job. A buyer may decide from a sample whether the tool is suitable. A practitioner seeking a diagnosis needs a result about their own data. When the benefit arrives later, identify any genuine intermediate benefit and follow the handoff separately. Treat a request, page view or generated file as a proxy until it establishes the intended outcome.

**Validate it.** If people who complete the proposed activation event do not reach the product's intended success outcome more often than comparable people who do not, the event is weak evidence of value and the definition should be revisited. For recurring products, that outcome may be return; for finite or infrequent services, it may be completion, handoff, or safe exit. The cohort comparison shows association, not causation; control for acquisition, intent, and survivorship, and use experiments or research before claiming the event caused retention or completion.

## Design backward from first value

1. **Name the first-value event.** What changes for the user?
2. **List true prerequisites.** What must exist before it can happen?
3. **Cut inherited steps.** Which requirements exist only because the process was built that way?
4. **Infer what is safe.** What can defaults, imports, or context supply?
5. **Defer secondary setup.** What can wait until after value?
6. **Explain what remains.** Why is each surviving step needed?
7. **Preserve progress.** Can they leave and resume?
8. **Make completion visible.** Do they recognize that value occurred?

At step 8, distinguish delivery from recognition. An automated check may prevent an error before anyone sees feedback. Verify the prevention separately from whether the person understands it.

## Progressive disclosure across the stage

Sequence setup so only prerequisites for the next value-bearing step are required now; reveal secondary configuration when it becomes useful. Flywheel owns whether the timing delays first value. Focal owns the disclosure and hierarchy inside any one screen, and Compass owns the route between screens.

**Never defer anything that materially affects consent, cost, risk, or expected outcome.** That is not disclosure, it is concealment, and it is a P0 under this skill's don'ts.

## Defaults, empty states, errors

**A good default** is safe, commonly useful, easy to understand, easy to change, and transparent when consequential. Defaults that benefit the business at the user's expense are a dark pattern wearing a convenience costume.

**An empty state is an activation surface**, not a notice that nothing exists. It should say what will appear here, why it will be useful, offer one primary path to create or import it, and reassure about effort or reversibility.

**Errors decide whether effort is lost.** An effective error says what happened, what was and was not completed, whether data or money is safe, what to do next, whose fault it is, and how to get help. Never blame the user for a system they could not reasonably understand.

## What to measure

Measure **time to first value** from a defined eligible start to the first verified benefit. Include waiting and handoff time. If only generation time is known, label it accordingly. Pair the distribution for successful starters with the share reaching value within the window. Separate pending cases from elapsed windows with no observed benefit. Use errors, backtracking, setup and support contact to investigate delays.

Compare the intended success outcome for comparable activated and non-activated cohorts as one validation signal: retention or meaningful return when recurring, completion, handoff, or safe exit when finite or infrequent. Report the result as association unless an experiment or stronger causal design isolates the activation event.

## Anti-patterns

- Optimizing the number of screens instead of the amount of understanding
- Removing information required for informed consent
- Treating every pause as a conversion problem
- Forcing setup before demonstrating value
- Long educational carousels disconnected from action
- Collecting information "for later" with no stated use
- Requiring notification permission before establishing relevance
- Showing expert complexity to beginners by default
- Hiding important detail in the name of simplicity
