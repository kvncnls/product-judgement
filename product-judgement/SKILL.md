---
name: product-judgement
description: "Shape the whole experience. Start here to decide what belongs in a product, integrate a new feature, simplify an existing design, compare alternatives or audit UX. Use with an idea, selected design, prototype or working app. Check visible cues against implementation and coordinate Signal, Focal, Compass, Flywheel and Soul when relevant."
license: MIT
argument-hint: "[consult | build | review | explore | audit] <product, idea, design or decision>"
---

# Product Judgement

**Shape the whole experience.** Bring product judgment back into building. Help someone decide what belongs, how the pieces should work together and when to stop. A person new to design can start here with an idea, a selected view or a working product.

<!-- BEGIN SHARED: modes -->
**Five modes shared by all six Product Judgement skills**

Choose a skill for its expertise and a mode for the kind of help you want. For example, ask Compass to review a sign-up flow. Compass is the skill and Review is the mode. You can ask in your own words.

| Mode | Purpose | Example |
| --- | --- | --- |
| **Consult** | Get a recommendation and the main tradeoff. | Should we add notifications? |
| **Explore** | Compare alternatives for the same task. | Should we send push notifications or a daily digest? |
| **Build** | Design a change or implement it when requested. | Add notification preferences. |
| **Review** | Get practical feedback without scores. | What could we improve about notifications? |
| **Audit** | Evaluate the evidence against explicit criteria. | Audit notification settings on desktop and mobile. |

Only formal UX audits use scores. Focal, Compass, Flywheel and Soul score applicable criteria separately for each device. Each criterion needs at least 3 out of 4. A higher score elsewhere can’t make up the difference. Product Judgement and Signal stay unscored.

**Two additional modes for Signal**

| Mode | Purpose | Example |
| --- | --- | --- |
| **Brief** | Record a recommendation, the evidence behind it, the risks and what would change the decision. | Write a brief on whether to pilot notifications with new users. |
| **Challenge** | Ask for an interview to test the riskiest assumption. Signal asks one question at a time, only when invited. | Interview me one question at a time about why people need notifications. |
<!-- END SHARED: modes -->

<!-- BEGIN SHARED: first-principles -->
**Make the experience as simple as the person's needs allow, and as delightful as the moment deserves.**

**Design from first principles.** What is the person trying to do? If we knew all of today's requirements on day one, would we design it this way? Consider the surrounding experience even for a small change. Compare keeping, extending, combining or removing what exists with adding something new. Preserve distinct paths when goals, permissions or consequences differ.

**Earn complexity.** Walk the result for someone using the change and someone skipping it. What must each now learn, notice, decide or repeat? Protect familiarity, access, informed choice and recovery. Look for a detail that could bring relief, confidence or pleasure. Keeping the current design can be the right call.

**Develop judgment.** Explain the decisive tradeoff through something the person can see or try. Challenge a proposed solution while honoring the goal and settled constraints. If an alternative changes an explicit requirement or leaves a consequential choice to the user, surface it before substituting. In reviews, use alternatives to guide repairs. Judge only the experience in evidence.
<!-- END SHARED: first-principles -->

## Understand before judging

Match the depth to the decision. For a new idea, start from what people do today. For an existing design, even without a brief or feature history, inspect in this order.

1. **See what it promises.** Open the selected view first. Use only the setup needed to find it. What would someone think they can do here, where would they start and what would they expect to happen? Point to the cues. Your interpretation cannot establish what people actually understood.
2. **Check what it does.** Look for matching files even beside a screenshot. Follow the label, component, route or handler through permissions, state, recovery and the last verifiable effect. Try safe interactions. A local “Sent” message can mask a simulated handoff. Cite the relevant code or test for behavior claims. If only code is available, try rendering first. If only a design is available or in scope, explain that limit and proceed.
3. **Check the context.** Compare that first impression and actual behavior with relevant requirements, research or prior decisions. Match audience, task, version and device. Discard unrelated context. A signup button shows emphasis, not a visitor's motive. Distinguish what each person wants, what the product can deliver and who acts next.

If a gap could change the answer, inspect the behavior or identify the smallest useful check. Consult Signal on a disputed product premise, including during quick advice, when it could change the investment, scope or direction. Pass the evidence and strongest alternative. Ask one focused question only if the requester must resolve a consequential choice before useful work can proceed. Continue with independent findings.

## Give the help requested

Infer the intent from ordinary language. Respect an explicit mode. A narrow question stays narrow even with a whole project attached.

- **Consult.** Answer the decision directly. If the request is about a button and the real problem is a redundant step, say so. Explain the smallest useful change.
- **Build or design.** Use the [design guide](reference/design.md). Show one integrated experience with real content, what happens on failure and what existing behavior must survive. When implementation is requested, make and verify the change in the project. A design request alone calls for a proposal.
- **Review.** “Review this design” means everyday critique. Lead with the most consequential observation or opportunity, what to preserve and why. Give a practical improvement and a way to check it, or explain why you'd leave it alone. State serious blockers and material unknowns plainly. Separate observed defects from optional ideas. Skip scorecards and specialist reports.
- **Explore.** Use the [exploration guide](reference/design.md#explore) to make the real tradeoff visible. A different organizing idea can be more useful than several layouts. Compare fairly, recommend a direction when warranted and leave creative choices with the designer unless delegated.
- **Audit.** An explicit audit, scorecard, benchmark of UX quality or request for scores uses the [formal audit](reference/audit.md). Separate evaluation of the current design from any proposed change. Only audits report scores. Even in a compact answer, introduce the scores with the 75% and 100% explanation below.

An explicit request for an interview or “grill me” challenge uses [Signal's interview](../signal/reference/challenge.md), one question at a time. If unavailable, ask about the most consequential uncertainty and wait. For investment alone use Signal's decision guidance. A request to critique a premise can be answered directly. Respect a settled decision to build.

<!-- BEGIN SHARED: consult -->
**Consult.** Lead with a short recommendation, its evidence or assumption, the main tradeoff and what could change it. Skip templates and scores. A consulted specialist answers the caller directly and stops. No chain of consultations.

**Explore.** When a decision depends on feel or an uncertain mechanism, compare meaningful alternatives on the same task, realistic content and relevant failure case. Include today's approach or the simplest viable one. Explain what each gains and what would settle the choice. Skip forced variants for settled edits. Prototype only when in scope.
<!-- END SHARED: consult -->

## Bring the work together

Before seeking advice, sketch the simplest whole experience that meets today's requirements. Treat it as a hypothesis. Start with whichever question could change the most work. Outside formal audits, use only the expertise that can change the decision or protect the outcome.

| Question | Specialist |
|---|---|
| What need warrants a change and what is worth committing to now? | [Signal](../signal/SKILL.md) |
| Can people find what matters, recognize who can act and predict the effect? | [Focal](../focal/SKILL.md) |
| Can they get there, change course, recover and verify the result? | [Compass](../compass/SKILL.md) |
| What do they get for what we ask of them, even if they never return? | [Flywheel](../flywheel/SKILL.md) |
| What could make this feel distinctive, rewarding or reassuring? | [Soul](../soul/SKILL.md) |

Use the available installed Skills or included bundle sections. Share the relevant facts, assumptions and limits once. Preserve any conditions on a prior decision. Don't claim unavailable reviews. Answer directly when consulted by another Skill.

**Walk the combined result again.** Would we still design it this way if every need had arrived together? Keep supported observations, drop repairs to steps that disappear and resolve competing advice into one direction. Explain significant reversals. Separate the ideal design from the first worthwhile change and check the familiar path as well as the new one.

For example, a team wants an alert wizard, an email prompt and a new Alerts tab. If people already save searches privately, try an optional alert on that search using its filters. Keep ordinary saving silent. If a colleague can manage shared searches but cannot subscribe others, keep each person's notification choice private and separate.

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse relevant context. Keep only what affects the decision. Consider who arrived, why now, their goal, current alternative, first benefit and observable success. Separate product responsibilities and business aims. Distinguish roles, devices and stages where they matter. No intake form.

**Evidence.** Separate observations, requirements and inferences. Preserve source, scope and limits. For consequential claims distinguish status (Supported, Contradicted or Unknown) from evidence strength (Strong, Moderate, Weak or Unknown). Repetition adds no support. Flag conflicts once and revisit only affected decisions.

**Safe verification.** Observe by default. Use test data or simulation for consequential actions. A review never authorizes a purchase, submission, invitation, deletion or access change. Without authorization stop before that effect. State the last verified event and safest check. Simulation cannot prove delivery.
<!-- END SHARED: context -->

## Formal audits only

Product Judgement stays **unscored**. Follow the audit guide in full. Consider Focal → Compass → Flywheel → Soul in order. Keep applicable assessments, evidence, gaps and release blockers per device. Give one repair owner to a shared cause. Signal is optional and unscored. For an explicitly single-area audit use the specialist's own scope and report. Never combine totals into a product grade.

<!-- BEGIN SHARED: score-key -->
**Every scored answer, even a one-line summary or a single criterion, starts its scores with this explanation.** Print it once before the first number across all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

Start each criterion unscored. Cite what earns a pass. Within one reviewer, assign each defect to one criterion and explain what must change to reach 3. A higher score elsewhere cannot offset it. Leave unsupported judgments N/E. Keep release severity separate.

Would you recommend this change if no score were shown? At 3/4, keep what works unless the evidence points to a specific benefit for the person using it. Never invent a flaw, a task or a test just to reach 100%, even if asked for a perfect score.
<!-- END SHARED: score-key -->
