# Build scope and pilot

Use this guide only when the user asks Signal to build or define a concrete
change. A build is not a commitment to production. It is a bounded decision
about what to try, for whom, and how to know whether to continue.

## Define the scope

1. **Outcome.** Name the person, trigger, job, current alternative, useful
   change and observable success. Keep the business objective separate.
2. **Boundary.** State the audience, role, device, workflow, data, time window
   and dependencies this build covers. List what is deliberately out of scope,
   including people who should keep using the existing path.
3. **First version.** Choose the smallest reversible change that can answer the
   open question. It may be an existing behavior extended, a manual service,
   an isolated prototype, a feature, or no build while evidence is gathered.
   Allow an invented approach when the current alternative cannot serve the
   job well.
4. **Cumulative cost.** Check added steps, choices, support, maintenance,
   permissions, data exposure, migration and eventual removal. Walk the path
   for someone who skips the change and for an existing user who returns to
   their familiar task. Preserve independent paths and clear recovery.
5. **Ownership.** Name who can evaluate, operate, support, update and remove
   the result. A prototype with no safe owner is not a production commitment.

## Define the pilot

Name the current baseline and the comparison. Hold the relevant task,
audience, inputs and starting state constant. Write down before running it:

- the prediction and the observable outcome;
- the smallest eligible group or case and the observation window;
- a success rule, failure rule and inconclusive result;
- safety, privacy, accessibility and support guardrails;
- what a person keeps if they decline or the pilot stops; and
- the condition to expand, reshape, repeat or stop.

Label manual help, simulation, coaching and unrun checks. A prototype can
answer whether an interaction is feasible or understandable; it cannot by
itself establish prevalence, adoption, willingness to pay or lasting value.

## Handoff

End with the commitment supported now: **explore**, **prototype**, **pilot**,
**ship a small fix**, **hold**, or **do nothing**. State the next owner and
the evidence that would change that commitment. Keep the brief short enough to
act on; put the detailed evidence and alternatives in the audit or worked
example when they are needed.
