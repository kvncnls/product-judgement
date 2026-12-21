# Full Flow Spec example — License renewal

Applicants currently file in one visit. The city wants to add Save and
return while keeping three tasks in any order, final review and submission,
and the licensing office’s later decision.

**Proposed design**

Bring returning applicants back to the same task list with unfinished
items identified. They can pick up where they left off without navigating
a second application process. People ready to file today can finish without
setting up a draft.

```text
**Flow:** License renewal from service entry to confirmed filing.
**Type:** task-list · **Audience:** mixed
**Goal:** Applicants can file once, either now or after gathering documents.
**Outcome / anchor:** Confirm receipt with a reference. Explain how to check the licensing office's pending decision.
**Routes:** “Renew a license” opens requirements and the task list. “Continue saved renewal” returns an authorized applicant to the same list. Both use one review and submission. “Check an application” opens a submitted record. Verify that the service distinguishes drafts from submitted records.

## Steps
1. Task list — Show Applicant details, Supporting evidence and Renewal dates with their status. Applicants choose the order.
2. Task detail — Complete a task and return to its updated row. Offer Save and return where safe. Repeat until all required tasks are complete.
3. Review and submit — Show the task summary, fee, effective date and consequence of filing. Support corrections and require confirmation before submission.
4. Receipt — Identify the application and the next step. Offer status lookup and a way home.

## State / transition inventory
- While loading, distinguish an unknown status from an incomplete task. On validation failure, keep permitted edits and link errors to fields.
- If the applicant changes their mind at the fee, offer Save and return or explain what leaving discards. Neither action submits the renewal.
- On permission loss or expiry, explain the limit without exposing protected information. Provide a safe way to regain access or start again.
- Separate submission in progress, known failure, unknown result and confirmed receipt.

## Effort and recovery
- Returning applicants can finish the missing evidence task without repeating valid work. Compare a one-visit filing and a resumed filing. Both should reach the same review and produce one receipt.
- Return keyboard focus to the updated task after saving. Check that correction, exit and status lookup work by keyboard and touch.
- After a lost response, check the original submission before retrying. This requires lookup without a receipt. Until confirmed, explain the uncertainty and provide a support route.

## Cut
- Merge task completion and return to the list so people can choose the next task immediately.
- Keep review, permission checks and explicit confirmation of the fee and effective date.

## Orientation
- Show the current stage with “Tasks → Review → Submit”. Task status shows what remains without imposing a sequence.
- Offer Back to task list, exit with an explanation of unsaved work, and a route home from the receipt.

## Continuity
- Preserve permitted values on Back. Show inferred values and their source and allow correction.
- When saving, identify retained fields and expiry. Confirm permitted storage, authenticate returning applicants, check access and revalidate stale dates, fees and evidence.
- A valid resume link returns to the authorized draft. An expired link offers a safe route back to the service.
- After confirmed receipt, show “Application received · Decision pending”, the reference and Check status. Verify the office's process for delayed decisions.

## Gates
- [x] New, returning and already-filed applicants have distinct starts.
- [x] People can change or defer choices before committing.
- [ ] Verify status lookup after a lost response without a receipt.
- [x] The task list identifies progress, remaining work and ways out.
- [x] Resume checks access and freshness before reusing saved details.
- [x] Consequential values stay visible and correctable before confirmation.
- [ ] Test whether someone entering from a resume link knows where they are and what to do next.
```
