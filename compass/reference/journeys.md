# Journey types and detailed checks

Use this when the route structure affects the design, for complex handoffs and in formal audits.

## Journey types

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

## Orientation

- Check **information scent**, the clues people use to predict where a route leads. Start before the first click. Compare the label and surrounding choices with the destination, object and state reached. Check how someone recognizes and recovers from a wrong turn. Distinguish predicted meaning from an expectation a person actually expressed.
- Signpost the actual outcome and remaining work. A bounded journey may use named stages, task statuses, a checklist, a stable count, or another clear cue. A counter is optional: a named three stage stepper is valid without one. Open ended work needs position in the space and a route home, not completion progress.
- Show the branch when a choice changes the route; show the hub relationship when a detail screen returns to a center; show task status, available tasks, and the final completion condition in a finite task list.
- Give every owned flow a platform appropriate retreat and escape: in product Back, browser Back when history is meaningful and state safe, a breadcrumb or hub link, Cancel, Close, or Save and return as the service supports. Every screen has a next step or a way out.

## Path Economy

**If we had all of today’s requirements on day one, would we still design this journey this way?**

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

## Interaction cost

Compare actual work on the same task, including decisions, typing, repeated entry, scrolling or reaching, input switching, blocking waits and the cost of recovery. Keep these observations separate. A five-step flow with useful defaults can be easier than one page with a demanding form. For multi-device journeys check the actual change of context. Use representative input and check keyboard-only completion, pointer and touch where relevant. Trace initial focus, nested dismissal, Back, validation, retry, confirmation and useful focus return. Report paths you could not test.

## Continuity

- Reassess the next step when the person learns a cost, changes a choice, loses access or decides to stop. Check what carries over, what must change and whether they can switch or leave without an unintended commitment. An informed exit can meet a decision goal. An unexplained departure alone proves neither success nor failure.
- Show required context at the point of use; do not make the user remember a code, choice, amount, or destination across screens. Within one process, avoid redundant entry while honoring essential, security, and invalid-data exceptions.
- Preserve state across Back when it is safe. Cross session save and return is conditional, not a universal requirement: retain only data the service may safely and permissibly store, with clear expiry, the authentication and authorization appropriate to the data and service at re entry, stale-data revalidation, and a recoverable route when access or retention changes. Explain what will be lost when it cannot be retained.
- Land deep links, notifications, and search results in context. Keep the mental model and focused object stable across the seam. Do not claim persistence, validation, permission, or re entry behavior that the artifact or requirements do not expose.

For consequential actions distinguish **pending**, **confirmed**, **known failure** and **unknown outcome**. A lost response may leave the original action in progress. State what is known, preserve permitted input and provide a way to verify status before another attempt might duplicate it. Do not promise a safe retry, cancellation or persistence without evidence. In a design specify the guarantee the interface needs from the service.

Compare the last verified result with the original goal. If another person or service must finish the work, identify what transferred, who owns the next step, how to check status and what to do if it stalls. A submitted application can satisfy the filing requirement while the decision is still pending. Keep later fulfillment outside the verdict when it is outside the reviewed journey.
