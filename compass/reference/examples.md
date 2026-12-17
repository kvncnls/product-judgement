# Compass Examples

These examples calibrate the native review and build shapes. The review demonstrates partial evidence and per dimension `N/E`; the build demonstrates a finite task list with user chosen order, Save and return, and final submit. They are examples, not universal requirements.

## Example 1 — Review: a task list with an unseen re entry seam

**Input:** Mobile · 390 × 844 · touch layout · selected frames. The city wants more renewals. The brief covers filing an application. The start page offers “Renew a license” and “Check an application”. The renewal hub lists “Applicant details,” “Supporting evidence,” and “Review and submit”. The first task is marked Completed and the others Incomplete. One task detail is shown. The description says applicants may choose their task order and return to the hub after each task. No frame or test shows the status route, Back, refresh, Save and return, expiry, permission changes, re-entry, validation or final submission.

**Compass's output:**

```text
**Verdict:** N/E · the final outcome and re entry seam are not shown
**Environment:** Mobile · 390 × 844 · touch layout · selected frames. Preferences unverified. Desktop N/E. Check the same task there.

**Flow:** Municipal license renewal · type: task-list · audience: mixed
**Goal:** An applicant starting a renewal needs to file once and know the city received it. Filing is in the brief. Verify the receipt expectation with applicants. The city's volume target cannot tell us why a returning visitor arrived.
**Routes:** “Renew a license” suggests a new filing. The supplied frames show the task hub and one detail. “Check an application” suggests status lookup. Follow that link with a test reference before judging its destination.
**Outcome / anchor:** Filing ends at confirmed receipt. Submission and receipt are unverified. The city's later decision is outside this review.
**Screen:** start page → task hub → Applicant details task
**State:** task hub default, one completed task, one incomplete task, and task detail default; Save and return and final submit not shown
**Lifecycle:** first-run application setup before submission
**Context:** applicant completing work across tasks · bar: a clear government service with task statuses and a visible final review
**Coverage:** start page, task hub, task order statement, task detail, and hub return · gaps: Back, refresh, validation, permission, expiry, Save and return, re entry, final review, and submit not shown
**Basis:** walked from a description and selected frames · confirm with: give a first-time applicant the filing task without naming the route. Observe their first choice, try different task orders, leave and re-enter, then simulate submission and verify receipt.
**Blocker:** None observed. The final submission and re-entry behavior are not shown.

**Effort:** Task choice avoids forced sequencing. Input switching, waits, recovery and assistive technology completion remain untested.

## Scorecard
**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Discipline | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Orientation | 3/4 | Moderate | The task hub names the finite application, shows Completed and Incomplete statuses, and the shown task returns to the hub; this is Strong for the evidenced route, while the final submit and error escape are not shown. | Walk final review and submit plus error and permission states; change only what that evidence warrants. |
| Path Economy | 3/4 | Moderate | The described task loop permits either starting task and one direct return to the hub. This is a practical way to work in the order evidence becomes available. Effort after the hub is unknown. | Confirm task dependencies and final review hops before proposing a cut. |
| Continuity | N/E—insufficient evidence | Unknown | The selected frames expose no Back, Save and return, refresh, expiry, permission, or re-entry seam, so this rubric cannot be judged without turning unknown behavior into a defect. | N/E—walk Save and return, expiry, permission, revalidation, and re-entry before proposing a change. |

## Issues (most severe first)
None above P3.

## Top moves (up to 3)
1. **At:** screen: task hub → task detail → task hub · flow: municipal license renewal · state: task order and return · lifecycle: first-run application setup · Walk the final review and submit path and the Save and return/re-entry seam before prescribing a change.

## Next
- **Structural** (do first): **At:** screen: final review and submit · flow: municipal license renewal · state: not shown · lifecycle: first-run application setup before submission · Confirm the finite completion event and required task dependencies.
- **Executional** (after): **At:** screen: task hub · flow: municipal license renewal · state: default task statuses · lifecycle: first-run application setup · None—no executional issue is evidenced.
- **Hand off**: **At:** screen: task hub rows · flow: municipal license renewal · state: default status labels · lifecycle: first-run application setup · None—single-screen hierarchy is not being judged here.
```

The missing variants do not erase the supported Orientation and Path Economy findings. Continuity is N/E because the available artifact contains no continuity seam to evaluate; the output names the next evidence check instead of inventing a persistence defect or implementation.

## Example 2 — Build: a finite task-list service

**Input:** “Design a license renewal service for mixed-expertise applicants. They must complete three tasks in whatever order works, may save a safe draft and return, and must review and submit the renewal. The licensing office decides later.”

**Compass's output:**

```text
**Flow:** License renewal—gets the user from the service start page to a submitted renewal.
**Type:** task-list   ·   **Audience:** mixed
**Goal:** Applicants with an expiring license need to file once, either now or after gathering their documents. The brief separates filing from the licensing office's later decision.
**Outcome / anchor:** The service confirms receipt with a reference and explains how to check the pending decision.
**Routes:** “Renew a license” opens requirements and the task hub. “Continue saved renewal” returns an authorized applicant to outstanding tasks. “Check an application” opens the existing record. Verify that the service can retrieve drafts and submission status separately.

## Steps
1. Task list hub—shows the three finite tasks, their Completed or Incomplete status, the task the user can choose next, and the final Review and submit condition. Users choose order and return here after each task.
2. Task detail—completes Applicant details, Supporting evidence, or Renewal dates, then offers Save and return when safe and permitted; Back returns to the hub with safe values intact. [repeat: one task at a time in user-chosen order]
3. Review and submit—shows the completed task summary, fee, effective date, and renewal consequence; the user corrects errors, confirms the consequential values, and submits.
4. Receipt—identify the submitted application, show the office's next step and offer a route to status or home.

## State / transition inventory
- States: hub with mixed statuses, task detail, loading, validation error, permission denied, saved or expired draft, review, submission in progress, unknown result and confirmed receipt with the decision pending.
- Transitions: start → hub → chosen task → hub. Resume after authentication or restart if the draft expired. Once tasks are complete, review → correct, defer or submit. If the fee changes the applicant's decision, offer Save and return or explain what leaving discards. Neither commits the application. After submission, show the receipt or a status check.

## Effort and recovery
- Compare: a returning applicant can resume the missing evidence task directly after sign-in, avoiding a second search through completed tasks. Keep identity and freshness checks.
- Input paths: on keyboard return focus to the updated task after each save. On validation failure, focus the error summary with links to fields. Keep correction, exit and status lookup reachable by keyboard and touch.
- Uncertain result: if the response is lost, check the original submission through the authenticated account before retrying. This needs a service lookup that works even without a receipt. Until confirmed, show the uncertainty and a support route.

## Cut
- Merged: task completion and return → one task detail → hub loop, so each task can be completed without a confirmation round trip.
- Removed: none established in the brief. Keep the choice of task order.
- Kept as protection: the final review and submit step, fee and effective-date disclosure, validation, permission checks, and confirmation of consequential values.

## Orientation
- Position/progress: the hub states “Renewal application” and the finite outcome. Task statuses show what is complete and actionable. A named three-stage cue—“Tasks → Review → Submit”—shows the journey without requiring a numeric counter.
- Retreat/home + exit: each task has Back to task list and Save and return where supported; the start page has Exit service; review has Back to task list and Cancel; success returns to the application home.

## Continuity
- Carries forward: the task name, entered values, evidence status, fee, and effective date appear where needed. Any inferred date or applicant detail is labeled with its source and can be corrected before review.
- Survives: Back keeps safe task values in the current activity. Save and return stores only permitted draft fields after the user chooses it, shows what was saved and the expiry date, requires authenticated and authorized re-entry, and revalidates permissions, dates, fee, and stale evidence before review or submit. An expired or revoked draft explains the limit and offers a recoverable new start; it does not promise that everything resumes tomorrow.
- Entry points: a signed resume link opens the authorized task hub or named task with status and expiry visible; an unauthorized or expired link explains the result and routes to the service start.
- Consequence checks: before submit, show the final task summary, fee, effective date, and permission to submit; ask for explicit confirmation and keep correction routes available.
- Result or handoff: on confirmed receipt show “Application received · Decision pending”, the reference and “Check status”. Confirm the office's escalation channel for a delayed decision before promising it.

## Gates
- [x] Filing has a named start and a route for returning applicants
- [x] The applicant can revise or defer before committing. Protective checks remain
- [ ] Confirm that status lookup after a lost response works without a receipt and that the office can resolve an unknown result
- [x] Where-am-I + journey-appropriate progress or location + retreat/home + exit throughout
- [x] No memory bridge; safe state handling; deep links land in context
- [x] Inferred defaults are visible and correctable; consequential values are confirmed
- [ ] Test recovery from an interrupted submission before ruling out a dead end
```

The task list remains finite without pretending that users follow one sequence. Its Save and return behavior is specified with safety, permission, expiry, revalidation, and recovery conditions; the W3C redundant-entry guidance is not used as a claim that every service must persist across sessions.

## Example 3 — Same outcome, divergent device results

A fictional before-and-after review follows a returning member through the same form on both versions. On desktop (1440 × 900, keyboard and pointer) and a physical phone (390 × 844, touch and soft keyboard), testers exercised corrections, submission and return with default preferences. Screen reader use was not tested.

**Verdict.** Never Lost passes for both paths. Keep saved values and repair the new mobile detour. Release coverage is provisional pending the supported screen reader path.

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Dimension | Desktop before → after | Mobile before → after | Evidence and next check |
| --- | --- | --- | --- |
| Orientation | 3 → 3 | 3 → 3 | Strong. Steps, retreat and completion remain clear in both runs. Preserve them. |
| Path Economy | 2 → 3 | 3 → 2 | Strong. Saved details remove avoidable typing on desktop. A mobile layout change now requires dismissing the keyboard before Continue is visible. Retest with the keyboard open. |
| Continuity | 3 → 3 | 3 → 3 | Strong. Entries survive Back, validation and a safe retry. Keep the same protections. |
| Total | 8 → 9 / 12 · Significant rework → Solid | 9 → 8 / 12 · Solid → Significant rework | Path Economy now meets the minimum on desktop and falls below it on mobile. |

**P2 · Mobile only · Strong.** Member details · application → review · keyboard open · repeat submission. Continue is obscured on the phone. The matched desktop path remains reachable. Keep the action accessible during editing and verify that no field is covered. Measured conversion impact remains unknown.
