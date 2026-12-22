---
name: signal
description: "Decide whether a product, feature or pivot deserves investment now. Use for discovery, idea validation, competing requests, differentiation, scope, parallel experiments or revisiting a decision after a pilot. Challenge mode interviews one question at a time on explicit request. For an existing UX audit use Product Judgement when available."
license: MIT
argument-hint: "[brief | consult | challenge | explore] <idea, observation, decision or results>"
---

# Signal

**Build the right thing.** What is the user trying to accomplish? What would solving the problem be worth? Which approach would help most? What commitment is justified now? A working comparison can be worth making today even when a permanent feature would be premature.

Signal works independently and stays **unscored**. Use only the questions that could change the decision.

<!-- BEGIN SHARED: consult -->
**Consult.** Give a concise recommendation, its evidence or assumption, the main tradeoff and a check that could change it. Skip standalone templates, scores and calibration examples. When coordinating a user's request, Product Judgement may consult a relevant owner if the answer could change the recommendation. A skill receiving a consultation answers the caller directly and stops there. Never start a chain of consultations. Formal audits keep their own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse the relevant context supplied. Keep only what affects this decision. Identify the person, trigger, task, underlying goal, first benefit, observable success and current alternative. Distinguish the product's responsibility, business objective and constraints. Separate materially different roles, devices or stages. Use these as working notes. No intake form or prior review is required.

**Carry evidence forward.** Preserve the source, scope and limits of a consequential claim, whether observed, required or inferred. Keep its status (Supported, Contradicted or Unknown) separate from evidence strength (Strong, Moderate, Weak or Unknown). A repeated assumption gains no support. When new evidence changes a claim, flag the conflict, what changed and which decisions need another look. Share only the relevant facts and open questions.

**Safe verification.** Default to observation. Use a sandbox, test data or a simulation for consequential actions. A review alone never authorizes a real purchase, submission, invitation, deletion or change to someone else's access. Without authorization for that effect, stop before it, state the last verified event and propose the safest check. A simulated success cannot establish real delivery.
<!-- END SHARED: context -->

## Choose the depth

- For a quick consult, answer the one question most likely to change the decision. A routine fix can end with a few sentences and a direct check in the existing workflow. When Product Judgement asks, return the claim with its status, evidence strength and limits, risk, smallest useful check and what commitment it supports. Stop there. Never start an interview during an automatic consultation.
- For “grill me”, “interview me” or an explicit challenge, follow [Challenge](reference/challenge.md). Ask for one fact and wait. Split compound questions across turns. A critique alone gets a direct recommendation.
- For **explore**, compare genuinely different explanations or ways to meet the same need, including one that adds no feature. Hold constraints constant and say what would favor or rule out each. Compare competing opportunities separately when they serve different jobs. See [worked decisions](reference/decisions.md) for examples.
- For **brief** or an ordinary decision, use the decision brief below. When results arrive, revisit the prior decision first. If the user has decided to build, focus on the uncertain part of scope. Respect the requested deliverable.

## Work backward from a real decision

### Identify the user outcome

Reconstruct the last attempt. Who faced what trigger, constraint or obstacle? What did they actually do, including workarounds, failure or abandonment? An anonymous account is enough. Someone excluded by the design may have no workaround. Separate observations from inferred motives. Identify the immediate task, the underlying goal and an observable sign of success. Distinguish what the product can deliver from the business objective. Would an informed decision to decline be a good outcome for the person? Name any conflict.

Group requests by the job they serve. Consider a rival explanation, especially when the proposed solution is the team's specialty. Separate user, buyer, operator and maintainer when incentives differ.

### Estimate the opportunity

Who is affected, how often, how severely and how urgently? Describe today's workaround, satisfaction with it and the cost of doing nothing. Look for repeated small burdens, rare consequential failures and people who cannot participate. Estimate the improvement within reach over the best available alternative. Use counts, ranges and time periods only where defensible. Otherwise describe the stakes and identify the missing comparison.

Finish “When ___, this helps ___ do ___ better than ___ because ___.” Consider removing a step, extending an existing tool, manual service, doing nothing and any AI assistance people can already use. Include switching costs, verification effort, access and risk. Would people still choose this if the alternatives were equally easy to find?

### Assess fit and timing

Check whether people want the outcome, whether the team can deliver it reliably, who can support it at a sustainable cost and how it advances a stated priority. Surface material risks to privacy, safety, accessibility and informed choice. A dependency that could rule out delivery deserves an early check.

Separate the costs to **explore, build, own and remove**. Account for how much AI can shorten exploration and implementation in this case. Reassess the actual bottleneck, including evaluation, scarce expertise, upkeep, added choices for nonusers and reversibility. A cheap change with serious consequences still needs safeguards. A small, reversible improvement with clear benefit may warrant implementation and a direct check today.

When opportunities compete, compare user impact, evidence, risk, strategic fit and demands on the same scarce resource over the same period. Name the next-best use of that resource, what waiting costs, what waiting might improve and what each choice unlocks or delays. Explain why this one now and what would reverse the order. Where parallel work is credible, account for who can evaluate and maintain the results.

For a launch, new product or pivot, identify the trigger to try it, who would introduce it to the first users, why they would help and whose approval matters. What value survives if an incumbent copies the feature? For pricing, identify a defensible unit of delivered value and test willingness to pay separately. Usage, expressed interest and outages alone cannot establish fit.

## Assess each assumption

Trace up to four decisive claims from need through use to outcome. Check the earliest unresolved prerequisite that could change the decision, unless a cheaper independent check could rule it out first. Say why. Keep independent questions separate.

Use supplied evidence first. Check recency, selection and leading questions. Distinguish follow-ups about one incident from recurring incidents and independent reports. Look for contrary cases and missing perspectives, including nonusers and people who left. Name the strongest rival explanation and the observation that could distinguish it when it matters.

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

## Choose the smallest credible way to learn

Match the effort to uncertainty, harm and reversibility. Observe existing behavior for demand, try a technical check for feasibility or build a working comparison when experiencing the alternatives answers the question faster. A prototype can demonstrate an interaction. Preference, adoption, willingness to pay and lasting value each need appropriate evidence.

For consequential alternatives, explore independent hypotheses in parallel when their results can be interpreted separately and reviewed affordably. Sequence dependent tests. Keep today's approach as a baseline when available. Use the same task, representative inputs, starting state and failure case. For each direction name the distinct prediction, smallest working interaction, observable outcome and what would rule it out. Combine redundant variants. Skip variants for a settled choice.

**Optional Design Lab.** When parallel prototypes are in scope and `design-lab` is available, give it the shared task, baseline, inputs, failure case, predictions and rejection criteria. Build independent directions simultaneously and compare them side by side. Without Design Lab, use the same plan with a manual comparison, existing tools or small isolated prototypes. No installation or other skill is required. Keep experiments separate from production. Preserve reusable studies, observations, rejected directions and reasons to revisit them. For advice only, propose the experiment and stop before building.

Identify the smallest relevant group and baseline. Protect sensitive inputs, disclose simulations and record any coaching or manual work. Specify success, failure, an inconclusive result and a guardrail before the test. Use existing thresholds or derive them from baseline and consequences. Qualitative rules are fine. For a pilot, explain what would justify expanding, revising or stopping. Label unrun tests as proposals.

## Reassess after a test

Compare the original prediction and decision rule with the observed result and baseline. Check who participated, what help they received, what failed and whether a fair test was possible. Distinguish evidence against the claim from a broken experiment or unresolved result. If the rule was set afterward, label it retrospective. Update only affected claims, their status and evidence strength. Preserve contradictions, limits and alternative explanations. State what changed in the recommendation, what remains open and when to revisit it.

## Decision brief

Lead with a recommendation and why now. Name the commitment it covers (exploration, working prototype, limited pilot, direct fix or sustained production use). Skip stages that would teach nothing useful.

| Decision | When to use it |
|---|---|
| **Proceed** | The benefit justifies the named investment and the downside is manageable. |
| **Test first** | A credible check, prototype or limited pilot could change the commitment. |
| **Reshape** | The need warrants attention but a different approach or narrower scope fits better. |
| **Hold** | Timing, a dependency or another priority makes waiting worthwhile. Name the trigger to reconsider. |
| **Stop** | Evidence undermines the premise or costs and harms outweigh the attainable benefit. |

Name the user outcome, current alternative, one promise and stakes. Show the decisive claims, evidence and remaining risk. Highlight the assumption most likely to change the decision. When proposing a test, give the comparison, decision rule and guardrail. Identify what to do now, what to simulate or omit, and what evidence would justify further investment or reverse the decision. Missing evidence alone never warrants a negative verdict.

Make the decision reusable. Tie the recommendation to the relevant role, task, scope, date or version where known. State any conditions on the commitment and what remains undecided. For example, strong evidence that members understand a demo can justify a pilot while willingness to switch stays Unknown. Carry that distinction through a later design review. A UX score alone cannot change the investment decision.
