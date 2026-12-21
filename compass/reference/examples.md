# Compass review examples

Use the license renewal for partial evidence or the member form for a comparison
across devices. Calibrate the relevant judgment and keep the report specific to
the evidence.

## Example 1 — Review: a task list with an unseen re entry seam

**Input:** Mobile · 390 × 844 · touch layout · selected frames. The city wants more renewals. The brief covers filing an application. The start page offers “Renew a license” and “Check an application”. The renewal hub lists “Applicant details,” “Supporting evidence,” and “Review and submit”. The first task is marked Completed and the others Incomplete. One task detail is shown. The description says applicants may choose their task order and return to the hub after each task. No frame or test shows the status route, Back, refresh, Save and return, expiry, permission changes, re-entry, validation or final submission.

**Compass's output:**

```text
**Verdict:** N/E · the frames stop before we can tell whether applicants can resume or verify that the city received their renewal
**Environment:** Mobile · 390 × 844 · touch layout · selected frames. Preferences unverified. Desktop N/E. Check the same task there.

**Flow:** Municipal license renewal · type: task-list · audience: mixed
**Goal:** An applicant starting a renewal needs to file once and know the city received it. Filing is in the brief. Verify the receipt expectation with applicants. The city's volume target cannot tell us why a returning visitor arrived.
**Routes:** Filing and checking an existing application need different starts. “Renew a license” leads to the task hub and one detail in the frames. “Check an application” suggests a direct way to check status. Try a test reference to see whether a returning applicant can reach the existing record without starting a second filing.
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

---

## Example 2 — Same outcome, divergent device results

A fictional before-and-after review follows a returning member through the same form on both versions. On desktop (1440 × 900, keyboard and pointer) and a physical phone (390 × 844, touch and soft keyboard), testers exercised corrections, submission and return with default preferences. Both versions label the same three steps, keep a visible Back route and show a receipt after Submit. Before the revision, desktop asks testers to retype a saved address. Afterward, it offers that value for confirmation. On mobile, Continue stays visible with the keyboard open before the revision but falls below it afterward until the tester dismisses the keyboard. In both versions, Back, validation and one safe retry preserve entered values and avoid duplicate submission. Screen reader use was not tested.

**Verdict.** Never Lost passes for both paths. Keep saved values and repair the new mobile detour. Release coverage is provisional pending the supported screen reader path.

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Dimension | Desktop before → after | Mobile before → after | Evidence and next check |
| --- | --- | --- | --- |
| Orientation | 3 → 3 | 3 → 3 | Strong. Steps, retreat and completion remain clear in both runs. Preserve them. |
| Path Economy | 2 → 3 | 3 → 2 | Strong. Saved details remove avoidable typing on desktop. A mobile layout change now requires dismissing the keyboard before Continue is visible. Retest with the keyboard open. |
| Continuity | 3 → 3 | 3 → 3 | Strong. Entries survive Back, validation and a safe retry. Keep the same protections. |
| Total | 8 → 9 / 12 · Significant rework → Solid | 9 → 8 / 12 · Solid → Significant rework | Path Economy now meets the minimum on desktop and falls below it on mobile. |

**P2 · Mobile only · Strong.** Member details · application → review · keyboard open · repeat submission. Continue is obscured on the phone. The matched desktop path remains reachable. Keep the action accessible during editing and verify that no field is covered. Measured conversion impact remains unknown.
