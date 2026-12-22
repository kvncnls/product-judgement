---
name: compass
description: "Design or review a journey across screens and states. Use for quick questions about where a link leads or when to ask for a choice, adding flows to existing journeys, navigation, forms, search, task lists and handoffs. Check whether people can find the path, change course, recover and verify the result."
license: MIT
argument-hint: "[consult | build | review] <flow, journey, or description>"
---

# Compass

**Never lost.** In a consult, build or review, use the
[day-one question](#path-economy) even for a link or wording choice.
Work back from the promised result. What has to be true, when do people
find out and how much work have they done by then? Recommend a route
change when the sequence gets in the way. Keep sound routes intact.
Use the product’s words. Someone new to design may be building for experts.

For example, someone asks what to call the button on a class signup form.
Staff confirm places later, and full classes still accept long applications.

> Use “Request a place” because a spot needs staff confirmation. Show full
> classes before people fill in the form so they can choose another date.
> Try a full class and check that switching dates preserves their details.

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

**Formal audits.** Use the device and evidence rules in [the review guide](reference/review.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

## What makes the journey work?

Can people find their way and change course (**Orientation**), avoid needless work while making informed choices (**Path Economy**) and recover or verify the result (**Continuity**)? Use the drop test below for the Never Lost verdict. All three disciplines carry equal weight in a review, each scored `0–4` with a `/12` total only when all three are evaluable.

## When to use

Own the path across screens and states, including navigation, onboarding,
checkout and exploration. Keep a single journey here even when a repair
belongs to [Focal](https://github.com/kvncnls/product-judgement/blob/main/focal/SKILL.md) for one screen, [Flywheel](https://github.com/kvncnls/product-judgement/blob/main/flywheel/SKILL.md) for
relationship momentum or [Soul](https://github.com/kvncnls/product-judgement/blob/main/soul/SKILL.md) for expressive treatment. Leave
styling, backend implementation and speculative sitemaps outside scope.
Use [Product Judgement](https://github.com/kvncnls/product-judgement/blob/main/product-judgement/SKILL.md) for decisions spanning several owners.

## Methodology: Never Lost

**Establish the goal before tracing the route.** Who arrived, what prompted them and what would count as success for them? Distinguish the user's goal, the part this product promises to handle and any stated business target. Use the brief to set scope. Separate requirements, observations and inferences. A prominent route, click or exit alone cannot establish motivation. If a plausible competing goal changes the route, describe the difference and the quickest check. Withhold only judgments that depend on the answer.

**Outcome or anchor.** For a finite journey, name the starting situation and an observable result. Keep alternative resolutions of one decision together. Assess independently achievable jobs separately. For open-ended work, name the organizing intent and a stable home. Avoid inventing an endpoint for browsing.

**Check both directions.** For each required outcome, find a usable route from the relevant entries, including alternatives when the usual path is unavailable. Then ask what goal or protection each offered route serves. Distinguish an absent path, a hard-to-find path, a deliberate restriction and a path outside the evidence.

**Drop test.** At each evidenced screen or transition, keep the person's goal but remove memory of how they arrived. Can they tell where they are, which route advances that goal, what remains when bounded and how to change course, retreat, get home or leave? After a commitment, can they tell what happened and who acts next? Apply only the questions that fit.

### Orientation

- Check **information scent**, the clues people use to predict where a route leads. Start before the first click. Compare the label and surrounding choices with the destination, object and state reached. Check how someone recognizes and recovers from a wrong turn. Distinguish predicted meaning from an expectation a person actually expressed.
- Signpost the actual outcome and remaining work. A bounded journey may use named stages, task statuses, a checklist, a stable count, or another clear cue. A counter is optional: a named three stage stepper is valid without one. Open ended work needs position in the space and a route home, not completion progress.
- Show the branch when a choice changes the route; show the hub relationship when a detail screen returns to a center; show task status, available tasks, and the final completion condition in a finite task list.
- Give every owned flow a platform appropriate retreat and escape: in product Back, browser Back when history is meaningful and state safe, a breadcrumb or hub link, Cancel, Close, or Save and return as the service supports. Every screen has a next step or a way out.

### Path Economy

**If we had all of today’s requirements on day one, would we still design this journey this way?**

<!-- BEGIN SHARED: first-principles -->
**Design from first principles.** Start from the outcome, constraints and settled decisions. Compare the proposed solution with what works today, including for people who skip it. In a review, use alternatives to guide repairs and judge only the observed experience. In a Product Judgement review, each specialist uses the shared context and flags dependencies outside its scope.
<!-- END SHARED: first-principles -->

Trace the routes you would design together before accepting the current
sequence. Find the last shared step and the first genuine difference in
work, permissions or outcome. Compare the effort to finish, skip and
return. Flag wider dependencies without redesigning unrelated journeys.

- Compare materially different starts. A new visitor, a returning applicant and someone following a status link may have different knowledge, access and completed work. Check prerequisites and a usable fallback for each relevant role and input.
- Share steps where the work is the same. Eliminate unnecessary round trips and repeated choices. Preserve required authorization and revalidation.
- Find the first condition that could rule out the intended outcome or change the person's choice. Can they learn it before doing work, giving up an alternative or committing? Move the check as early as its prerequisites allow. Offer a branch before work unique to either route and show where each path resumes or ends.
- Keep or add a separate route when a different goal, permission, risk or starting point calls for it. Preserve useful direct entries and familiar ways back.
- Check a change of mind or interruption on each affected path using Continuity below. If the intended journey requires a larger change, identify the first useful repair.
- Count effort for the journey type. Offer safe defaults for common choices and defer setup until people have context. Preserve freedom to choose task order when tasks are independent.
- Infer only safe, useful values. Show the inferred value and its source or meaning, let the user correct it, and provide a manual route when confidence is low. Confirm financial, identity, permission, legal, security, destination, quantity, destructive, or otherwise consequential values before commit.
- Never shorten a path by hiding cost, risk, permission, consequence, or protective confirmation. That is a dark pattern, not economy.

### Interaction cost

Compare actual work on the same task, including decisions, typing, repeated entry, scrolling or reaching, input switching, blocking waits and the cost of recovery. Keep these observations separate. A five-step flow with useful defaults can be easier than one page with a demanding form. For multi-device journeys check the actual change of context. Use representative input and check keyboard-only completion, pointer and touch where relevant. Trace initial focus, nested dismissal, Back, validation, retry, confirmation and useful focus return. Report paths you could not test.

### Continuity

- Reassess the next step when the person learns a cost, changes a choice, loses access or decides to stop. Check what carries over, what must change and whether they can switch or leave without an unintended commitment. An informed exit can meet a decision goal. An unexplained departure alone proves neither success nor failure.
- Show required context at the point of use; do not make the user remember a code, choice, amount, or destination across screens. Within one process, avoid redundant entry while honoring essential, security, and invalid-data exceptions.
- Preserve state across Back when it is safe. Cross session save and return is conditional, not a universal requirement: retain only data the service may safely and permissibly store, with clear expiry, the authentication and authorization appropriate to the data and service at re entry, stale-data revalidation, and a recoverable route when access or retention changes. Explain what will be lost when it cannot be retained.
- Land deep links, notifications, and search results in context. Keep the mental model and focused object stable across the seam. Do not claim persistence, validation, permission, or re entry behavior that the artifact or requirements do not expose.

For consequential actions distinguish **pending**, **confirmed**, **known failure** and **unknown outcome**. A lost response may leave the original action in progress. State what is known, preserve permitted input and provide a way to verify status before another attempt might duplicate it. Do not promise a safe retry, cancellation or persistence without evidence. In a design specify the guarantee the interface needs from the service.

Compare the last verified result with the original goal. If another person or service must finish the work, identify what transferred, who owns the next step, how to check status and what to do if it stalls. A submitted application can satisfy the filing requirement while the decision is still pending. Keep later fulfillment outside the verdict when it is outside the reviewed journey.

## Registers: journey types

Take the first match for the journey as a whole. Revisit the immediate goal
when a branch, return or handoff changes what the person needs next.

| Question | Journey type | What people need |
|---|---|---|
| Can they explore freely without a required return loop? | Open-ended | Location, active refinements and a way home. |
| Can they complete independent tasks in their own order toward one final outcome? | Task-list | A hub with task status, dependencies and routes back from each task. Show when final review and submission become available. Account for saving, expiry, permission and revalidation when applicable. |
| Is the job a repeated trip from a center to details and back, with no further endpoint? | Hub-and-spoke | A stable home and an explicit way back. |
| Does a choice send them down a distinct route? | Branching | A recognizable branch, a viable path for each choice and a way to switch. |
| Otherwise | Linear | A clear outcome, remaining milestones and safe retreat. |

A wizard with optional steps that rejoin the same path can stay linear.
A drill-down alone does not make the whole journey a hub.

## Routing

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Product Judgement](https://github.com/kvncnls/product-judgement/blob/main/product-judgement/SKILL.md) orchestrates a cross-scale audit, treat Compass as a `review` over the evidence supplied. Do not ask a framing question, invent a state, or emit Compass's standalone template; return Compass findings through Product Judgement's wrapper and its Handoffs section. Never hand a cross-scale request back to Product Judgement; do not read [reference/examples.md](reference/examples.md) during this pass. Use [reference/review.md](reference/review.md) for the native contract and score only what the evidence supports.

For each independent journey, separate roles when their goals or outcomes differ. Pass unmet goals, route gaps, handoffs and unverified outcomes through Product Judgement's findings and coverage. Preserve Never Lost, each discipline's rationale and score, and the native total or N/E rule.

For standalone work, honor an explicit mode. Otherwise follow the request,
even when someone describes a whole journey to ask about one decision.

- **Consult** for a decision. Apply the day-one question to changes.
  For a late prerequisite, include both the immediate answer and when to
  check that specific condition. Explain the work at risk. Use the case
  where the prerequisite fails as the quick check. Skip full maps and scores.
- **Build** to design or change a journey. Use [reference/build.md](reference/build.md)
  for a focused proposal or full Flow Spec.
- **Review** to critique or audit an existing journey. Follow
  [reference/review.md](reference/review.md) and use the matching
  [review example](reference/examples.md) to calibrate the standalone report.
  Score only evidenced routes. Keep gaps and proposed fixes separate.

Consult [patterns](reference/patterns.md) only for a relevant technique.
With no task, explain Never Lost briefly and ask what the person wants to decide.
