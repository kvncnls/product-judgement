# Full Moment Spec

Use this for an explicit product interaction spec or a complex handoff.
Apply the [build decisions](build.md). Lead with the behavior and what it means for the person.
In **Why this moment**, explain how nearby feedback and repeated use
affected the choice. Keep the ranking provisional if the rest of the
journey is unknown.

Use the [selection guide](moments.md) to explain how far to take the
treatment. Give a simpler fallback and the condition that would favor it.
Use [creative directions](treatments.md) only for an open decision.

Keep gates unscored. Mark each one `[x]` when supported, `[ ]—<reason>` for
a failure, `[N/A—<reason>]` when inapplicable or `[Not shown—<check>]`
when verification is still needed. Separate intent from observed effects.

## Applicable state inventory

Use this inventory for the specific beat. It is a coverage tool, not a
requirement to invent states. The reason column is required for `N/A` and
`Not shown`.

| State or occurrence | Status | Applicability reason, evidence, or next check |
|---|---|---|
| Completion | `<Applicable; N/A—reason; Not shown—check>` | <what successful completion means here, or why this beat has no completion>
| Partial failure | `<Applicable; N/A—reason; Not shown—check>` | <how a mixed outcome can occur, or why the operation is atomic>
| Permission | `<Applicable; N/A—reason; Not shown—check>` | <permission boundary and user consequence, or why none exists>
| Recovery / retry | `<Applicable; N/A—reason; Not shown—check>` | <how interruption or failure can recover, or why no recovery exists>
| Cancel / exit | `<Applicable; N/A—reason; Not shown—check>` | <what leaving preserves or discards, or why cancellation is impossible>
| Repeated use | `<Applicable; N/A—reason; Not shown—check>` | <frequency and repeated-use behavior, or why the beat occurs only once>
| Reduced motion / low-motion | `<Applicable; N/A—reason; Not shown—check>` | <motion or sensory alternative, or why no motion treatment is proposed>

When a state is applicable, the build must say what the proposed treatment
does in that state. Clear failure treatment states what happened, what was
preserved, what remains uncertain and the next action. It keeps tone plain and
respectful. Failure is a place for agency and recovery. A permission request
states why access is needed, what it enables and what happens when the user
declines. Cancel and recovery preserve work where the product can, make loss
explicit before it occurs and leave a visible path back.

For a repeated beat, inspect both first and later occurrences where evidence
exists. Compare utility, feedback latency, perceivability, comprehension and
control. If later behavior is not shown, keep the proposed repeat treatment
conditional and name the check. For reduced motion or low-motion, provide a
complete non-animated equivalent. Meaning cannot depend on motion, color,
sound or a timing-sensitive effect.

## Boundaries between rungs

- **Expected** protects the polished familiar behavior. Specify the cue,
  consequence, timely feedback and recovery. A fast repeated action or a
  sensitive submission can finish here.
- **Elevated** tailors the same moment to the person's situation. Use their
  terms, name the progress, anticipate a reversible next step or give a
  transition special care. A technically complex detail can still be
  Elevated.
- **Net-New** gives the person a defining experience worth describing,
  revisiting or keeping. It can happen entirely within a familiar button.
  Specify what makes that possible here, how the experience survives
  repetition, what it costs to maintain and what remains available without
  optional effects. A new feature alone does not qualify.

## Output

Keep the state inventory so the handoff covers consequential states even
when several rows are `N/A`. Use the sections that help implement the
decision. The tier names are optional unless requested.

```markdown
**Moment:** <the beat>—for <who>, on <the first pass | every pass | the nth pass>.
**Feeling:** <before → intended, with basis> · **Frequency:** <cadence per person> · **Significance:** <low/moderate/high> · **Stakes:** <low/medium/high> · **Treatment:** <choice and reason>

## Why this moment
- On the path: <screen · flow · state · lifecycle, who reaches it and what led here>
- Why here: <what to keep, combine, replace, quiet or omit across nearby moments, and why this one earns attention>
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

## Treatment and fallback
- <chosen behavior, trigger and outcome>
- <simpler fallback and condition that would favor it>
- <any live alternative, cost and deciding comparison>

## Held constant
- <what the design protects—speed, comprehension, control, the primary action, reversibility>
- <the convention kept, if this beat is muscle-memory>

## Constraints for the pick
- <brand, technical, accessibility, frequency, stakes and context limits on this choice>

## Gates
- [ ] On the default path—reached without hunting
- [ ] Intended change in feeling is specific
- [ ] Survives its frequency—repetition-proof only when evidence supports it
- [ ] Proportionate to the moment's magnitude
- [ ] Speed, comprehension, control and the primary action untouched
- [ ] Honest without motion and without sound
```

For a settled direction or deferred investment, state what to keep, what to
avoid and why. Include the check that would reopen the decision.
