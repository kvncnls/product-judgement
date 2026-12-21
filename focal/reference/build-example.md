# Full Screen Spec example — Log a call

A sales team wants more follow-ups. Reps already open the contact record
to log a call. They need a full screen design that also lets them schedule
the next conversation. The record holds contact details, a long activity
history, open deals, an email composer and similar contacts.

**Proposed design**

Offer “Schedule follow-up” while the rep records the outcome. The call
already identifies the contact, so scheduling can reuse those details.
Someone logging a wrong number can finish just as quickly as before.

```text
**Goal:** Reps can verify the saved outcome on the right contact and tell whether any requested follow-up was created. Confirm that the dialer can supply call details and that reps can schedule an optional task.
**Screen:** Log a call. **Action model:** one primary action, Log call.
**Register:** task · **Audience:** mixed

## Information
- Show the contact name, number dialed and time together. Include the last call so the rep can recognize a repeat attempt without leaving the form.
- Group the outcome, editable duration and notes. Offer Connected, Voicemail, No answer and Wrong number as alternatives. Check these choices with reps.
- Keep the optional follow-up with the outcome. Reuse the contact and call details instead of opening another task form.
- Leave contact editing, full history, email composition and deal management on the contact record. Keep similar contacts in search.

## Disclosure
- Show the call details, outcome, duration, notes, optional “Schedule follow-up” checkbox, “Choose deal (3)” and Log call.
- Reveal the date and title when scheduling is selected. Offer a recording link only if a recording exists and the rep can play it.
- Remove the duplicate contact fields. Changing a phone number during call logging could change the underlying record by mistake.

## Decision
- Use a labeled checkbox with visible focus. Space, click or tap reveals the date and title next in focus order. Link errors to the corresponding fields.
- “Choose deal (3)” opens a radio group. Cancel or Escape preserves the previous choice and returns focus to the trigger.
- Before saving, show which contact and deal the call will affect and whether a follow-up is included. Keep Discard away from Log call.
- Announce the call and follow-up results separately. Name the affected contact and deal.
- Stress case — Compare logging a wrong number with the current form. Then schedule a follow-up for one of three deals by keyboard. Try cancelling the picker and failing the follow-up save. Verify the selected deal and count the resulting calls and tasks.

## Hierarchy
- Primary — Log call is the only filled button. Keep it reachable with the keyboard open.
- Secondary — Group Outcome, Duration and Notes. Give Notes room for a long conversation.
- Ambient — Keep the last-call summary quiet. Avoid repeated panels around optional fields. Preserve visible focus, selection and error cues.

## States
- First call — Replace the last-call summary with “First call with Ana”.
- Loading or partial details — Allow notes immediately. Identify any missing duration or timestamp. Require a verified contact before saving.
- Playback denied — Explain restricted access and keep logging available.
- Validation or known save failure — Retain edits and focus the error. Warn before discarding unsaved notes.
- Partial success — Keep the call receipt and proposed date. Make “Retry follow-up” the primary action. Retry only the failed task.
- Interrupted save — Check the original result before another attempt. Verify whether the service supports this lookup. Avoid promising a saved draft.
- Success — Update the last call and confirm any scheduled task separately.

## Gates
- [x] Reps can log a call without scheduling a follow-up.
- [x] One action saves the call and any requested follow-up.
- [x] Contact and deal stay with the decision.
- [x] Only scheduling details wait for the rep's choice.
- [x] Log call leads until partial success makes recovery the next action.
- [x] The proposal specifies selection, cancellation and accessible feedback.
- [ ] Confirm how to check an interrupted save without risking a duplicate call.
```
