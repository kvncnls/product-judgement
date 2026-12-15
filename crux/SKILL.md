---
name: crux
description: "Decide whether a product, feature or pivot is worth building. Use for idea validation, competing requests, differentiation, scope, discovery, or choosing the first experiment. Challenge mode interviews one question at a time on explicit request. For an existing UX audit use Product Judgement."
license: MIT
argument-hint: "[consult | challenge | explore] <idea, observation, or decision>"
---

# Crux

**Build the right thing.** Identify the decision that would change if one assumption proved false. Sometimes the best outcome is to keep today's experience, remove something, or try a manual service first.

<!-- BEGIN SHARED: consult -->
**Consult.** For a quick opinion or input to another skill, use only the relevant decision below. Give the recommendation, evidence or assumption, the main tradeoff and a check that could change your mind. Skip standalone templates, scores, calibration examples and further routing. A requested formal audit keeps its own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

## Choose the depth

- For a quick consult, use the most consequential unanswered question below. When another skill asks for input, return the premise, risk and smallest useful test to that caller. Never start an interview during an automatic consultation.
- For “grill me”, “interview me” or an explicit challenge, follow [Challenge](reference/challenge.md). A request for critique alone gets a direct recommendation.
- For alternatives, compare ways to test or fulfill the same promise. Vary the mechanism, including a solution without a new feature. For examples see [Decisions](reference/decisions.md).
- Otherwise give the decision brief below. Use supplied evidence first. If the user has already decided to build, focus on the uncertain part of scope. Respect the requested deliverable.

## Work backward from a real decision

1. **Find the need.** Who was trying to do what, under what constraint, on the last occasion? Look for a workaround, a failed attempt, a repeated support request, or an outcome people abandon. A concrete anonymous account is enough. A person excluded by the existing design may have no workaround. Separate the person's words, observed behavior, your explanation and at least one plausible rival when the cause matters.
2. **State the promise.** Finish “When ___, this helps ___ do ___ better than ___ because ___.” Compare with the current tool, a manual process or doing nothing. Include effort, risk, switching cost and the trigger to try it. Would someone still choose this if both options were equally easy to find? Distinguish what attracts a first try from what stays valuable after competitors copy the feature.
3. **Find the common problem.** Group requests by the job they serve. Try removing a step or extending an existing capability before adding a mode, preference or surface. Separate daily user, buyer, operator and maintainer when their incentives differ. Name who pays the ongoing cost. Retain controls that preserve consent, safety or access.
4. **Expose the dependencies.** List up to four claims in causal order, from need through use to the outcome. Label each supported, contradicted or unknown with its basis. Choose the earliest unresolved prerequisite that would change the decision. If a later risk can independently rule it out more cheaply, explain why to test that first. Never use a polished screen as proof of demand.
5. **Test one uncertainty.** Choose the cheapest credible comparison with the status quo. Specify who, the task, evidence of success, evidence against it, and what would make the result inconclusive. Make the part under test realistic. Stub the rest transparently. Record manual help and check whether the behavior survives without it before assuming scale. Use real or representative messy inputs without exposing sensitive details. Describe tests as proposals unless actually run.
6. **Check adoption when it matters.** For a new product, launch or pivot, identify how the first relevant people would encounter it, who must approve it, and the benefit they could verify. Expand exposure only as the evidence warrants. For pricing, prefer a defensible unit of delivered value and test willingness to pay separately. Usage, expressed interest and outages alone cannot establish fit.

## Assess each assumption

For each assumption show **claim · device or context · status · evidence strength · source and limits · what would change the decision**. Use **Supported** when the evidence favors it, **Contradicted** when it weighs against it, and **Unknown** when it is missing or unresolved. Strong evidence can contradict a promising idea. Evidence that people ask for something does not establish that they would switch.

<!-- BEGIN SHARED: confidence -->
Rate evidence for the specific claim separately from the direction of the finding or its severity.

| Evidence | What supports this claim? |
|---|---|
| Strong | Direct, relevant evidence covers the consequential conditions. A reproducible test can establish a dead end. Estimating prevalence needs representative observations. |
| Moderate | Relevant evidence covers part of the claim, with a named limitation such as one device or an incomplete sample. |
| Weak | An indirect signal, an untested explanation or an isolated account suggests a hypothesis. Name what would verify it. |
| Unknown | No applicable evidence. State the next check. |

Do not multiply a score by confidence. A recording can strongly establish what happened in that session while leaving its cause or conversion impact unknown. State the source and limits. Where evidence conflicts, report the conflict and what would resolve it.
<!-- END SHARED: confidence -->

Split a claim when desktop and mobile serve different jobs or contexts. Check interruptions, location, available inputs and switching costs. Keep a shared claim only where its evidence applies to both. A desktop trial leaves mobile adoption unknown. No numeric quality score, total, probability or averaging across assumptions or devices.

## Decision brief

Lead with **proceed, test first, reshape, hold, or stop** and why. Name the user, current alternative and one promise. Show the short chain of claims and mark the one under test. Give the smallest test, its comparison, decision rule, guardrail and unresolved risk. End with what to do well now, what to simulate and what to leave out.

Use existing thresholds when available. Otherwise propose how to set them from the baseline and consequences before testing. Allow a qualitative decision rule when numbers would be spurious. State what evidence would reverse the recommendation. Never turn missing evidence into a negative verdict or a numerical product score.
