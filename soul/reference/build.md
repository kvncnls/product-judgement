# Soul Build — the Moment Spec

Design one moment on a working path. A build is unscored. If the underlying screen, transition or delivery of value fails, identify the repair and owner first. Keep any proposed treatment conditional on that repair.

## The five moves

1. **Frame the moment.** Name the person, job, promise, touchpoint, state and lifecycle. Look back at the effort and anticipation that led here. Name the change in feeling the treatment should support. Mark assumed intent and emotion as hypotheses. Write `not shown` with a check when evidence is missing.
2. **Check applicable states.** Use the inventory below. Say what must be true before the action, during processing and after the result. Keep an unknown outcome distinct from a failed one.
3. **Choose a target.** Use the [selection guide](moments.md). Start with frequency per person and significance. Resolve the range using the other considerations, stakes, access, repeat value and cost. Explain why this instant deserves attention or restraint. A Net-New proposal needs a reason to prefer it over excellent Elevated work and room in the journey's zero-to-three limit. If the rest of the journey is unknown, make the ranking provisional.
4. **Design through the target.** Specify a shippable Expected baseline. Give a credible Elevated treatment when justified, then a Net-New treatment only if eligible. State why any higher rung is unnecessary. For an open creative choice, use [treatments.md](treatments.md) to compare Refined, Unexpected and Distinctive mechanisms for the selected moment. The rungs describe levels of ambition. The directions explore options at the chosen level. Refer to a direction by name to avoid repeating it. Recommend one option, its cost and a condition for reverting to simpler behavior.
5. **Check the proposal.** For each unscored gate mark `[x]` when supported, `[ ]—<reason>` for a failure, `[N/A—<reason>]` when inapplicable or `[Not shown—<check>]` for a gap. Differentiate a design commitment from a result that requires observed use.

## Applicable state inventory

Use this inventory for the specific beat. It is a coverage tool, not a requirement to invent states. The reason column is required for `N/A` and `Not shown`.

| State or occurrence | Status | Applicability reason, evidence, or next check |
|---|---|---|
| Completion | `<Applicable; N/A—reason; Not shown—check>` | <what successful completion means here, or why this beat has no completion>
| Partial failure | `<Applicable; N/A—reason; Not shown—check>` | <how a mixed outcome can occur, or why the operation is atomic>
| Permission | `<Applicable; N/A—reason; Not shown—check>` | <permission boundary and user consequence, or why none exists>
| Recovery / retry | `<Applicable; N/A—reason; Not shown—check>` | <how interruption or failure can recover, or why no recovery exists>
| Cancel / exit | `<Applicable; N/A—reason; Not shown—check>` | <what leaving preserves or discards, or why cancellation is impossible>
| Repeated use | `<Applicable; N/A—reason; Not shown—check>` | <frequency and repeated-use behavior, or why the beat occurs only once>
| Reduced motion / low-motion | `<Applicable; N/A—reason; Not shown—check>` | <motion or sensory alternative, or why no motion treatment is proposed>

When a state is applicable, the build must say what the proposed treatment does in that state. Clear failure treatment states what happened, what was preserved, what remains uncertain, and the next action. It keeps tone plain and respectful; failure is a place for agency and recovery, not a celebration destination. A permission request states why access is needed, what it enables, and what happens when the user declines. Cancel and recovery preserve work where the product can, make loss explicit before it occurs, and leave a visible path back.

For a repeated beat, inspect both first and later occurrences where evidence exists. Compare utility, feedback latency, perceivability, comprehension, and control. If later behavior is not shown, keep the proposed repeat treatment conditional and name the check. For reduced motion or low-motion, provide a complete non-animated equivalent; meaning cannot depend on motion, color, sound, or a timing-sensitive effect.

## Boundaries between rungs

- **Expected** protects the polished familiar behavior. Specify the cue, consequence, timely feedback and recovery. A fast repeated action or a sensitive submission can finish here.
- **Elevated** tailors the same moment to the person's situation. Use their terms, name the progress, anticipate a reversible next step or give a transition special care. A technically complex detail can still be Elevated.
- **Net-New** gives the person a defining experience worth describing, revisiting or keeping. It can happen entirely within a familiar button. Specify what makes that possible here, how the experience survives repetition, what it costs to maintain and what remains available without optional effects. A new feature alone does not qualify.

## Output—the Moment Spec

Every standalone build returns this structure in this order. Fill the slots and keep fixed labels. The state inventory remains in the output even when several rows are `N/A`.

```markdown
**Moment:** <the beat>—for <who>, on <the first pass | every pass | the nth pass>.
**Feeling:** <before → intended, with basis> · **Frequency:** <cadence per person> · **Significance:** <low/moderate/high> · **Stakes:** <low/medium/high> · **Target:** <Expected/Elevated/Net-New>

## Why this moment
- On the path: <screen · flow · state · lifecycle, who reaches it and what led here>
- Budget decision: <why this beat earns treatment—or why Expected restraint is correct>
- Today: <what the moment does now—observed, inferred, or `not shown` with the check>

## Applicable states
| State or occurrence | Status | Applicability reason, evidence, or next check |
|---|---|---|
| Completion | <Applicable; N/A—reason; Not shown—check> | <...>
| Partial failure | <Applicable; N/A—reason; Not shown—check> | <...>
| Permission | <Applicable; N/A—reason; Not shown—check> | <...>
| Recovery / retry | <Applicable; N/A—reason; Not shown—check> | <...>
| Cancel / exit | <Applicable; N/A—reason; Not shown—check> | <...>
| Repeated use | <Applicable; N/A—reason; Not shown—check> | <...>
| Reduced motion / low-motion | <Applicable; N/A—reason; Not shown—check> | <...>

## Alternatives
- **Refined** — <trigger, experience, benefit, build and upkeep, check>
- **Unexpected** — <different mechanism, benefit, cost, check>
- **Distinctive** — <product-specific mechanism, benefit, cost, check>
- **Pick** — <recommendation, main tradeoff and what would reverse it>

## The rungs
- **Expected:** <shippable familiar behavior>
- **Elevated:** <recognition or useful craft, or reason to stop at Expected>
- **Net-New:** <defining experience and why it earns a place, or reason to stop earlier>

## Held constant
- <what no rung may damage—speed, comprehension, control, the primary action, reversibility>
- <the convention kept, if this beat is muscle-memory>

## Constraints for the pick
- <brand, technical, accessibility, frequency, stakes, and context limits every rung already respects>

## Gates
- [ ] On the default path—reached without hunting
- [ ] Intended change in feeling is specific
- [ ] Survives its frequency—repetition-proof only when evidence supports it
- [ ] Proportionate to the moment's magnitude
- [ ] Speed, comprehension, control, and the primary action untouched
- [ ] Honest without motion and without sound
```

For an Expected target, a settled direction or deferred investment, keep **Alternatives** brief. State what to keep, what to avoid and why. Give a validating check where relevant. Never fill out three creative proposals just to complete the template. The user can choose any justified rung.
