# Focal Examples

Three worked examples, shown in the locked output templates: a **review**, a **build**, and a review with an unevaluable dimension. The first two share a narrative: the review finds a CRM contact screen carrying four jobs, and the build designs one of the task screens it recommends splitting out. The third shows how to preserve supported findings without inventing a score or implementation when evidence is incomplete. These set the bar for length, specificity, and tone; the templates set the shape.

---

## Example 1—Review: a CRM contact detail screen

**Input:** Desktop · 1440 × 900 · pointer · described layout. Sales wants more conversions. The supplied workflow says reps check recent activity and the open deal during calls and prospect in search. The contact record shows a name, photo and title, six editable fields, 40 ungrouped activity entries without filters, open “Log a call” and “Send email” composers, Deals, Notes and Files panels, and eight similar contacts in a right rail. Save, Convert to Deal and Delete are identical filled buttons. Every panel header has equal weight. One rep predicted Delete would remove the open deal. No activation, empty state, autosave, confirmation or responsive behavior is supplied.

**Focal's output:**

```text
**Verdict:** No for One Screen, One Clear Intent · the record’s read-first purpose competes with two open composers
**Environment:** Desktop · 1440 × 900 · pointer · described layout. Preferences unverified. Mobile N/E. Check the same task there.

**Screen:** CRM Contact detail mixes record review with composing and prospecting · register: task-overloaded · audience: mixed
**Goal:** During a call, a rep needs to identify the last interaction and current deal before responding. The supplied workflow establishes this job. Sales' conversion target alone gives no reason to prioritize Convert here.
**Sections:** Reps scan activity entries for the last interaction and check the open deal before responding. The call and email composers support follow-up. The supplied workflow puts prospecting in search.
**Flow:** screen-local
**State:** full/default only
**Lifecycle:** recurring record review during calls
**Context:** rep checking recent activity and the open deal · bar: the supplied workflow
**Coverage:** described full/default composition and action styling · gaps: empty, save, destructive-action, responsive, and permission behavior not shown
**Basis:** walked from a description · confirm with: observe a rep locating the last interaction and open deal, then inspect save and Delete behavior
**Blocker:** None observed. Delete’s consequence and reversibility are not shown.

**Comprehension:** Purpose N/E · Action N/E · Predicted result N/E. One rep expected Delete to remove the deal. Its actual target is unverified.

## Scorecard
**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Discipline | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Information Architecture | 1/4 | Moderate | The supplied read-first job competes with two open composers and a prospecting rail. Those independent tasks distract from reviewing the record. | Make the record a hub for follow-up actions and move prospecting to search. |
| Progressive Disclosure | 2/4 | Moderate | Even after moving the unrelated work, the full activity history appears as one undifferentiated list. Finding the last relevant interaction during a call requires scanning unrelated events. | Group recent activity by date or event and give the full history a visible link. Keep the open deal in view. |
| Visual Hierarchy | 1/4 | Moderate | Equal panel headers and three equally filled actions give no dependable read-first region or action ranking. | Give recent activity and the open deal clear precedence; differentiate actions after confirming their role and consequence. |
| **Total** | **4/12 · 1.3/4** | — | **Broken** | All three scores fall below 3/4 and the average is below 1.5. |

## Affordances
- Desktop · Find the latest interaction · All 40 entries are exposed. See Activity timeline below.
- Desktop · Save, Convert to Deal and Delete · Identical styling suggests equal priority. See the action bar issue below. Compare the rep's prediction with what Delete actually removes on a disposable contact and linked deal before judging the label.

## Issues (most severe first)
- **[P1 · IA · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review. Open composers and prospecting content compete with the supplied activity-and-deal task. **Fix:** use a record hub with explicitly selected call/email composers and move prospecting to search. Keep editing available; verify save semantics before changing persistence or retiring Save.
- **[P1 · Hierarchy · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Contact detail body and action bar · flow: screen-local · state: full/default · lifecycle: recurring record review. Equal headers and identical filled buttons obscure the intended read-first region and action roles. **Fix:** rank activity and the open deal; visually distinguish routine and potentially destructive actions. Check Delete’s consequence before prescribing confirmation or undo.
- **[P2 · Disclosure · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Activity timeline · flow: screen-local · state: full/default · lifecycle: recurring record review. The expanded history makes the last relevant interaction hard to find. **Fix:** group activity by time or event and provide a visible history or filter control. Use actual call tasks to choose what to show first.

## Top moves (up to 3)
1. **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review · Make the record a hub with activity and the open deal leading; launch composers on selection.
2. **At:** screen: Contact detail action bar · flow: screen-local · state: full/default · lifecycle: recurring record review · Rank action roles and verify save/Delete semantics before changing behavior.

## Next
- **Structural** (do first): **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review · Prototype the hub and check whether reps find the last interaction and open deal without losing useful context.
- **Executional** (after): **At:** screen: Contact detail body and controls · flow: screen-local · state: full/default · lifecycle: recurring record review · Apply the product’s hierarchy and control conventions, then inspect realistic content and viewport sizes.
- **Hand off**: **At:** screen: selected composer → record · flow: call/email completion · state: not shown · lifecycle: after composing · Compass can verify the return and state transition once a route is available.
```

---

## Example 2—Build: the "Log a call" screen

**Input:** "Build the Log a call screen launched from the contact record. Sales wants more follow-ups."

**Proposal assumptions:** a dialer can supply call context; authorized users may access an existing recording; follow-up scheduling and deal association are optional. Confirm these capabilities before implementation. The state handling below specifies intended behavior rather than claiming it already exists.

**Focal's output:**

```
**Goal:** After a call, the rep can verify a saved outcome on the right contact. Sales wants more follow-ups, but a wrong number can be logged successfully without scheduling one.
**Screen:** Log a call captures a call and its outcome. **Action model:** one primary action, Log call.
**Register:** task   ·   **Audience:** mixed

## Information
- The call context identifies the right record. The rep records the outcome and notes, then uses the optional follow-up section to schedule a task tied to this call.
- Call context strip (contact name, photo, number dialed, timestamp, prefilled)—co-locates the decision with its inputs so the rep never has to remember who they called or when; read-only, no fields to re-enter.
- Outcome selector: propose Connected / Voicemail / No answer / Wrong number as a single choice. Confirm the categories and labels with reps.
- Duration—prefilled from the dialer, editable. Sits beside Outcome because the two are read together as one "what happened" chunk.
- Notes—the reason the rep is on this screen thirty seconds after hanging up. Given the most vertical space of anything on the screen.
- “Schedule follow-up” checkbox. After a connected call, a rep may want to plan the next contact. Check how often this happens with reps.
- “Choose deal (3)” opens three available deals. A rep can link the call to one deal or leave it unlinked.
- Last call line ("Last call: Jul 2, voicemail")—one ambient line, so the rep knows whether this is a first attempt or a fifth without leaving for the timeline.
- Moved off: the six editable contact fields → Contact detail hub, edited using the record’s verified save model.
- Moved off: the full 40+ activity timeline → Contact detail hub, grouped and filterable; only the relevant last-call summary stays here.
- Moved off: Send email composer → its own compose screen, launched from the Contact detail header.
- Moved off: Deals, Notes, and Files panels → Contact detail hub. The picker here only links this call to a deal.
- Moved off: the 8 similar contacts → search and list views, where comparing people is the actual job.

## Disclosure
- Now: call context strip, Outcome (4 options), Duration, Notes, last-call line, "Log call". Busiest decision point holds 4 chunks—context, outcome, duration, notes.
- On-demand: follow-up date and task title → shown when the rep checks “Schedule follow-up”.
- On-demand: deal picker → “Choose deal (3)” shows how many are available.
- On-demand: call recording and transcript → behind a "Recording" link in the context strip, present for the rare dispute, absent from the fast path.
- Cut: lifecycle stage and lead source editors—a call log is not where a rep re-classifies a contact, and offering it invites a wrong edit under time pressure.
- Cut: the similar-contacts rail. Nobody logging a call needs eight other people.
- Exit: Discard names that unsaved notes will be lost; offer the safe draft option when supported. No extra confirmation is needed when there is no unsaved work.

## Decision
- Controls: “Schedule follow-up” uses a native checkbox with a visible checkmark and focus ring. Space or a click or tap on the box or label reveals the related date and title fields next in focus order. Expose the checked state and associate validation errors with their fields.
- Controls: the deal picker shows one radio group. Selecting a deal stages a link for this call. Cancel or Escape leaves the prior choice intact and returns focus to the trigger. Keep Discard outside the Log call hit area.
- Before acting: show the contact, optional selected deal and whether logging will also create a follow-up.
- After acting: display and announce the saved call and follow-up results separately. Name the affected contact and linked deal.
- Stress case: ask a rep to log a call against one of three deals without naming the picker. Check their prediction, keyboard selection, cancellation and the saved record. Try a long follow-up title at a narrow width and verify the error is announced.

## Hierarchy
- Primary: "Log call"—the only filled button on the screen, at the form’s completion point, with placement tested against the viewport, keyboard, and product conventions.
- Secondary: the Outcome selector (four clearly labeled targets; focus follows the supported input method), the Notes field (largest area, quiet-bordered), Duration.
- Ambient: call context and last-call line (muted, read-only), “Schedule follow-up”, “Choose deal (3)”, “Recording” and the quiet “Discard” button. Reserve the strongest accent for “Log call”.

## States
- Empty: a first-ever call shows "First call with Ana" in place of the last-call line.
- Loading: allow notes while the dialer record resolves. Explain why logging is unavailable until the rep can verify the contact.
- Partial: if the dialer returns the contact but not duration or timestamp, show the available context, mark missing values as unavailable, and let the rep edit them before logging.
- Permission denied: reps without playback rights see “Recording restricted” in place of the link. They can still log the call. Do not request microphone access to play a stored recording.
- Partial success: if the call saves but scheduling fails, keep the saved call receipt and proposed date. Announce the failure. “Retry follow-up” becomes primary and retries only that task.
- Error: a save failure states the verified result and retains the current input while the screen is open. Say “Saved locally” only if that storage succeeded and the service permits it.
- Recovery: retry preserves the entered notes and avoids duplicate call logs. Specify draft storage, expiry, appropriate access control, and revalidation only if the service safely supports return; otherwise explain the loss before exit.
- Success: after "Log call," show the new last-call line. Confirm a scheduled follow-up separately or offer "Schedule follow-up" if none was requested.
- Full (worst case): 900-character notes scroll inside the field without pushing "Log call" off-screen; a 40-character company name truncates in the strip rather than wrapping to three lines.

Scope note: all listed variants apply because dialer data, recording access, save completion, and interruption are part of this task’s possible states.

## Gates
- [x] A rep can record a call without having to schedule a follow-up
- [x] Action model matches the register; any co-equal actions are inherent to the same intent
- [x] Grouped + labeled; no orphans; no memory bridge
- [x] Decision load fits the audience and stakes; nothing essential deferred
- [x] One element or region is materially heaviest and expresses the action model; any primary action reads as actionable
- [x] The named controls identify the affected contact and deal. The proposal covers selection, cancellation and separate accessible feedback for each result.
- [x] Every applicable state is specified, including success, partial, permission, and recovery modes when relevant; irrelevant modes have a reason
```

---

## Example 3—Review with incomplete visual evidence

**Input:** A text-only inventory of an import preview: one labeled source picker, a preview table with the source’s three fields needed to verify records, an optional mapping control behind a visible “Edit mapping” label, and Import. The stated goal is to verify this source and import it. No screenshot, style definitions, visual ordering, or interaction tests are available.

**Focal’s output:**

```text
**Verdict:** Yes for One Screen, One Clear Intent · the described local intent is clear. Visual hierarchy is unevaluable.
**Environment:** Unverified · content inventory only. Desktop and mobile layouts are N/E. Inspect the rendered preview on each.

**Screen:** Import preview leads from source verification to import · register: task · audience: mixed
**Goal:** The brief requires checking the source and importing it. Success means the intended records arrive with the verified field values.
**Sections:** Choose the source, then compare rows against the three required fields. “Edit mapping” suggests a way to correct a mismatch. Test the reveal.
**Flow:** screen-local
**State:** described default contents only
**Lifecycle:** before import
**Context:** user verifying records before committing · bar: supplied task requirements
**Coverage:** content inventory, required context, and disclosure label · gaps: rendered hierarchy, interaction, long-file, partial-result, permission, and recovery states
**Basis:** walked from a text inventory · confirm with: render the screen with realistic records, inspect the mapping reveal, and exercise import outcomes
**Blocker:** None observed.
**Comprehension:** Purpose N/E · Action N/E · Result N/E. The inventory describes the intended task. Check a first-time user's prediction against the result.

## Scorecard
**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Discipline | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Information Architecture | 3/4 | Moderate | Source, verification data, and Import support the stated job; this is a coherent structure in the supplied inventory. Label comprehension has not been tested. | Check the source and column labels with intended users. |
| Progressive Disclosure | 3/4 | Moderate | Verification fields remain visible and optional mapping has a named cue. The described default layering is strong; interaction and long-file behavior remain coverage gaps. | Inspect the reveal and representative data sizes before changing the design. |
| Visual Hierarchy | N/E—insufficient evidence | Unknown | The inventory contains no rendered order, weight, spacing, or control styling, so it cannot support this rubric. | Obtain a rendered view or the relevant styles before scoring. |

## Affordances
- Unverified device · Correct mismapped columns · “Edit mapping” is named. Open it and check the expanded state, fields and keyboard access.
- Unverified device · Import the intended records · Scope and completion are unverified. Ask which rows will import, then compare the prediction and receipt with the saved sample records, including rows outside the preview.

## Issues (most severe first)
None observed in the supplied inventory.

## Top moves (up to 3)
None. The next step is to inspect the missing evidence.

## Next
- **Structural** (do first): **At:** screen: Import preview · flow: screen-local · state: default and mapping reveal · lifecycle: before import · Verify the described content and reveal against the rendered behavior.
- **Executional** (after): **At:** screen: Import preview · flow: screen-local · state: not shown · lifecycle: before import · Inspect visual order and control signifiers at supported viewports.
- **Hand off**: **At:** screen: import outcome · flow: import completion · state: not shown · lifecycle: after commit · Compass can assess recovery and continuity when the relevant transition evidence is available.
```

Missing visual evidence prevents a hierarchy score. Missing interaction variants
remain coverage gaps for otherwise supported dimensions. No native total,
average, band, or weakest-dimension ceiling is reported.

**How additional evidence changes this case.** Consider these independently.

- If operators must exclude invalid rows before importing, the inventory alone leaves that capability unknown. Check validation, automatic exclusions and alternative routes. If a complete test and the implementation confirm that every route imports invalid rows, report the unmet requirement even without a control to point to. The fix must let operators import only valid rows. A checkbox is one option.
- If the editor opens by pointer but a keyboard test confirms there is no way to correct a required mismatch, record a blocker for that supported path. With no evidence of a labeling, disclosure or hierarchy failure, the issue takes no discipline tag. Preserve the supported scores.
