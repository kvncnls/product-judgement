# Formal Signal audit

Use this guide only for an explicit audit, investment review or decision brief
that needs the full evidence trail. Signal remains unscored in an audit. Do not
invent a rating, total, band or probability. The audit explains whether a
commitment is justified now and what would reverse it.

## Audit sequence

1. **Decision.** State the decision, the date or version, the scarce resource
   and the commitment under consideration.
2. **Person and alternative.** Name the affected person, trigger, task,
   underlying goal, current workaround and observable success. Separate user,
   buyer, operator and maintainer where their incentives differ.
3. **Opportunity.** Describe the real burden or opportunity, its reach,
   frequency, severity and urgency only where evidence supports them. Compare
   the proposal with the current alternative, a small extension, manual help,
   a credible new approach and doing nothing.
4. **Claims.** Trace the few claims that could change the decision. For each,
   record status (`Supported`, `Contradicted` or `Unknown`), evidence strength
   (`Strong`, `Moderate`, `Weak` or `Unknown`), source, scope, limits and what
   would change it. Keep evidence strength separate from the direction of the
   finding.
5. **Day-one check.** Ask whether the combined product would still be designed
   this way if today's requirements had been known at the beginning. Include
   cumulative complexity, maintenance, support and removal, and the paths for
   people who skip the proposed feature.
6. **Investment.** Separate the cost to explore, build, own and remove. Name
   the risk, dependency, owner and timing condition that could make waiting or
   acting safer.
7. **Learning plan.** Give the smallest credible comparison, baseline,
   prediction, outcome, decision rule, guardrail and stop condition. Label
   simulations and unrun work as proposals.

## Audit conclusion

End with one of these commitments: **Proceed**, **Test first**, **Reshape**,
**Hold** or **Stop**. Explain why now, what the commitment includes and what
it excludes. State what people keep if they decline, the remaining uncertainty,
the next owner and the evidence that would reverse the choice. Missing evidence
calls for a check; it is not itself proof that the opportunity is unsound.

## Compact evidence record

For a formal handoff, keep these fields together:

```text
Decision: <what is being decided, for whom, and when>
Recommendation: <Proceed | Test first | Reshape | Hold | Stop>
User outcome: <job and observable success>
Current alternative: <what works today and its cost>
Opportunity: <supported burden or opportunity and its limits>
Claims: <claim · status · evidence strength · source/limits · what changes it>
Scope: <included audience, task, device, data and time · deliberate exclusions>
Complexity: <added work, upkeep, support, removal and skip-feature path>
Commitment: <exploration, prototype, pilot, fix, production or none>
Check: <baseline · comparison · prediction · outcome · rule · guardrail>
Reversal: <result or condition that changes the recommendation>
```

This is an audit aid, not a routine response template. For ordinary work, use
the short mode guidance in [Signal](../SKILL.md) and load only the relevant
section.

## When the decision is consequential

When opportunities compete, compare user impact, evidence, risk, strategic fit and demands on the same scarce resource over the same period. Name the next-best use of that resource, what waiting costs, what waiting might improve and what each choice unlocks or delays. Explain why this one now and what would reverse the order. Where parallel work is credible, account for who can evaluate and maintain the results.

For a launch, new product or pivot, identify the trigger to try it, who would introduce it to the first users, why they would help and whose approval matters. What value survives if an incumbent copies the feature? For pricing, identify a defensible unit of delivered value and test willingness to pay separately. Usage, expressed interest and outages alone cannot establish fit.

Use supplied evidence first. Check recency, selection and leading questions. Distinguish follow-ups about one incident from recurring incidents and independent reports. Look for contrary cases and missing perspectives, including nonusers and people who left. Name the strongest rival explanation and the observation that could distinguish it when it matters.

Split a claim when desktop and mobile serve different jobs or contexts. Check interruptions, location, available inputs and switching costs. Keep a shared claim only where its evidence applies to both. A desktop trial leaves mobile adoption unknown. No numeric quality score, total, probability or averaging across assumptions or devices.
