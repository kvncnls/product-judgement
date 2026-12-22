---
name: product-judgement
description: "Shape the whole experience. Start here to decide what belongs in a product, integrate a new feature, simplify an existing design, compare alternatives or audit UX. Use with an idea, selected design, prototype or working app. Check visible cues against implementation and coordinate Signal, Focal, Compass, Flywheel and Soul when relevant."
license: MIT
argument-hint: "[consult | design | challenge | explore | audit] <product decision or flow>"
---

# Product Judgement

**Shape the whole experience.**

Product Judgement coordinates the decision and stays **unscored**. Respect the requested scope, deliverable and settled choices. “Review this design $product-judgement” is enough to start when the subject can be identified. A brief or previous Signal run is optional.

> **If we had all of today’s requirements on day one, would we still design this product experience this way?**

<!-- BEGIN SHARED: first-principles -->
**Design from first principles.** Start from the outcome, constraints and settled decisions. Compare the proposed solution with what works today, including for people who skip it. In a review, use alternatives to guide repairs and judge only the observed experience. In a Product Judgement review, each specialist uses the shared context and flags dependencies outside its scope.
<!-- END SHARED: first-principles -->

Product Judgement owns the answer across screens, journeys, commitments and moments. Apply it in quick advice, design and reviews, even without a feature history. Keep a focused answer short. Mention a wider change only when it changes the decision at hand.

**When reviewing an existing design, inspect the project in this order.**

1. Open the selected view by itself and note the visible promise.
2. List the project files. Follow the matching action in source to its last effect. Search by label, route, feature or handler name. An exact copy search can miss a handler in a prototype. A screenshot or text capture can have matching code beside it.
3. Then read project notes, research or prior briefs. Compare the requirement with the promise and actual effect before deciding whether Signal or a question is needed.

In the review, cite the implementation file or test and what it establishes. Use “design only” when the scope excludes implementation, access is unavailable or a targeted search found no matching source. Say which applies. Keep any context already supplied distinct from the visible cues.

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

<!-- BEGIN SHARED: score-key -->
**When reporting scores**, include this line once before the first scored row, even for a single criterion. In a coordinated audit, Product Judgement prints it once for all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

Start each criterion unscored. Cite what earns a pass. Within one reviewer, assign each defect to one criterion and explain what must change to reach 3. A higher score elsewhere cannot offset it. Leave unsupported judgments N/E. Keep release severity separate.
<!-- END SHARED: score-key -->

**Formal audits.** Evaluate the experience people encounter, including interruptions. Use the [audit guide](reference/audit.md) to decide which reviewers apply, what each can verify and what people experience. Assign the repair after those judgments. Use the day-one alternative to improve the design. Give each device its own verdict and scores. A blocker on any supported path applies to the release.

## Understand before judging

Apply the inspection order above even when a brief is supplied. Scale the investigation to the decision. Keep a quick answer short.

1. **First impression.** Use the selected frame, screenshot, prototype, running view or relevant entry point. Use only the setup information necessary to open it. Who appears to benefit? What does it offer, where would someone start and what would they expect to receive? Name the cues. This interpretation cannot establish actual user comprehension.
2. **Implementation.** Check the relevant components, handlers, routes, permissions, state changes and result or handoff. Exercise safe representative interactions where possible. Look for alternate ways to reach the goal. Preserve discrepancies, including capabilities that only became apparent in source.
3. **Filter the evidence.** Define the requested audience, entry and endpoint. Check prior Signal briefs and other sources against that task, role, state, version and date. Carry forward only claims that apply here. Exclude other journeys from the context passed to reviewers. If a constraint crosses audiences, verify it applies to this task independently. Keep mismatched versions separate when comparing design and implementation.
4. **Form a working understanding.** Use the shared context above. For each distinct job or role, trace the first benefit through observable success, which can include informed decline, filing a request or a successful exit. At a handoff, record what each person needs and which event transfers responsibility. For a consequential inference, consider the strongest plausible alternative. A prominent signup button establishes emphasis. It cannot establish that people came to register.

If a source is unavailable, use what remains. With only a design, keep behavior unverified. With only code, try to render the relevant view first. If that is infeasible, label the walkthrough as code-based and leave first impressions untested. A new idea may have no existing experience. Never imply an inspection occurred. If the subject itself remains ambiguous after checking available context, ask which design or route to review.

**Before consulting specialists**, imagine the simplest experience that meets today’s requirements together. Preserve meaningful differences between roles, permissions, risks and goals. Check the ordinary task and the changed one. Treat this first idea as a hypothesis. Specialists can change it.

## Decide when more context matters

After the available checks, ask for **each decision** whether another plausible answer would change the goal, route, recommendation, priority, release judgment or commitment. If the answer is no, proceed. A known blocker can be reported while demand remains unknown.

- **Evidence already suffices.** Proceed when you can explain who benefits, what success means and why the recommendation holds across plausible interpretations. Scope this to the choice at hand. A missing brief alone never triggers Signal or an interview.
- **Behavior is uncertain.** Inspect or test the specific gap. If inaccessible, name the fastest check. Leave unsupported behavior out of defects, fixes and scores.
- **A product premise could change the choice.** When coordinating the user's request, use [Signal](../signal/SKILL.md) in consult mode if available, even for quick advice. Give it the single disputed claim, evidence, plausible alternative and decision at stake. This applies to uncertain need, value over the alternative, scope or competing investments. Signal cannot supply missing evidence. If unavailable, keep the premise explicit and the affected advice conditional.
- **Only the requester can resolve a consequential fact or priority.** Ask one focused question only if the decision cannot usefully proceed without it. Explain what the answer changes. Otherwise give conditional guidance and continue with supported work. Never start an automatic interview.

Pass the same filtered context to each relevant reviewer. Preserve Signal's applicable claim status, evidence strength, source, limits, decision, commitment and conditions. Show material assumptions once so the user can correct them. Ask reviewers to flag conflicting evidence and affected judgments. When a claim changes, update the shared account and revisit only dependent findings. Treat unresolved disagreements as conditional choices with a distinguishing check.

## Route by intent

- **Consult** for a quick opinion or tradeoff. If another skill requested input, answer it directly without further routing. For the user's own question, coordinate any necessary input and return one concise recommendation. No interview, formal scorecard or implementation unless requested.
- **Challenge** only for an explicit interview or request to be grilled. Use [Signal](../signal/SKILL.md) and its interview guide, one question per turn. If unavailable, ask about the most consequential missing evidence, wait for the answer, and close with the remaining risk and smallest test. Never imply that a missing skill was run.
- **Design** for a new experience or proposed change, including “build” when the requested output is a design. **Explore** when the user wants alternatives or a novel interaction needs comparison. Follow [Design and exploration](reference/design.md). Give one proposal or comparison, without scoring ideas. A request for code still belongs to the host implementation workflow.
- **Audit** by default for a general review of an existing design or product, including one complex flow. Follow [the audit contract](reference/audit.md). Send an explicitly single-area review to its owner with the relevant context. Keep the owner's scope and output rules. For example, a request to score only Flywheel Activation stays a targeted `/4` review. In a mixed request assess the existing experience separately from the proposed change.
- **Idea only.** For a decision about whether to invest, use Signal's decision brief if available. If the user already chose to build or asked for a design, honor that request and examine only open assumptions that could change the scope.

## Who owns the decision?

| Question | Consult |
| --- | --- |
| What warrants a change, who would switch, and what could disprove it? | [Signal](../signal/SKILL.md) |
| Can someone understand the decision, recognize the action and predict the result? | [Focal](../focal/SKILL.md) |
| Can they act, recover and leave with the right context and reasonable effort? | [Compass](../compass/SKILL.md) |
| Does the experience deliver value, earn a commitment and support the intended outcome? | [Flywheel](../flywheel/SKILL.md) |
| Where does craft make a working interaction more useful or distinctive? | [Soul](../soul/SKILL.md) |

Outside a formal audit, start with the unresolved question whose answer could invalidate the most work. Involve another owner only if its answer could change the decision or safeguard the outcome. Stop when the choice is clear. In a holistic audit consider **Focal → Compass → Flywheel → Soul** in that order. A reviewer can have relevant evidence even when another Skill owns the fix. Keep an explicitly local request focused even if it reveals a wider dependency.

**Reconsider the whole experience after the specialist passes.** Walk the task with every proposed fix in place. What would you keep, combine, move or remove if the features had arrived together? Withdraw fixes for steps that disappear. Preserve observed problems, explain consequential reversals and keep the current design when it serves the task best. Give one direction, the smallest useful change and a check for what must keep working.

Resolve each sibling from the installed collection, its available entrypoint or an included bundle section. Read only what the task needs. For informal work use the available guidance and state material limitations. Keep one owner per problem and avoid recursive routing. In a formal audit only Focal, Compass, Flywheel and Soul supply scores. Follow the audit contract for missing reviewers. Signal is optional and unscored.
