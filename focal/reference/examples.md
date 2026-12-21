# Focal review examples

Use the contact record for a review with layout evidence or the import preview
when visual evidence is missing. Calibrate the relevant judgment and keep the
report specific to the evidence.

## Example 1—Review: a CRM contact detail screen

**Input:** Desktop · 1440 × 900 · pointer · described layout. Sales wants more conversions. The supplied workflow says reps check recent activity and the open deal during calls and prospect in search. The contact record shows a name, photo and title, six editable fields, 40 ungrouped activity entries without filters, open “Log a call” and “Send email” composers, Deals, Notes and Files panels, and eight similar contacts in a right rail. Save, Convert to Deal and Delete are identical filled buttons. Every panel header has equal weight. One rep predicted Delete would remove the open deal. No activation, empty state, autosave, confirmation or responsive behavior is supplied.

**Focal's output:**

```text
**Verdict:** No for One Screen, One Clear Intent · during calls, two open forms pull attention away from the last interaction and the current deal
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
| Information Architecture | 1/4 | Moderate | Both composers need the same contact, but keeping both open alongside prospecting makes reps sort through three other tasks to check the deal. | Group recent activity and the deal around the contact. Keep “Log a call” and “Send email” available there, open the chosen composer with the contact filled in and leave prospecting in search. |
| Progressive Disclosure | 2/4 | Moderate | Even after moving the unrelated work, the full activity history appears as one undifferentiated list. Finding the last relevant interaction during a call requires scanning unrelated events. | Group recent activity by date or event and give the full history a visible link. Keep the open deal in view. |
| Visual Hierarchy | 1/4 | Moderate | Equal panel headers and three equally filled actions give no dependable read-first region or action ranking. | Reduce the weight of Notes and Files headings first. Check whether reps now spot recent activity and the open deal during a call. |
| **Total** | **4/12 · 1.3/4** | — | **Broken** | All three scores fall below 3/4 and the average is below 1.5. |

## Affordances
- Desktop · Find the latest interaction · All 40 entries are exposed. See Activity timeline below.
- Desktop · Save, Convert to Deal and Delete · Identical styling suggests equal priority. See the action bar issue below. Compare the rep's prediction with what Delete actually removes on a disposable contact and linked deal before judging the label.

## Issues (most severe first)
- **[P1 · IA · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review. Open composers and prospecting content compete with the supplied activity-and-deal task. **Fix:** use a record hub with explicitly selected call/email composers and move prospecting to search. Keep editing available; verify save semantics before changing persistence or retiring Save.
- **[P1 · Hierarchy · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Contact detail body and action bar · flow: screen-local · state: full/default · lifecycle: recurring record review. Equal headers and identical filled buttons obscure the intended read-first region and action roles. **Fix:** Quiet the Notes and Files headings. After confirming each action's role, try outlined secondary buttons with clear labels and visible focus. Check that reps can find the open deal and predict what Delete affects before choosing confirmation or undo.
- **[P2 · Disclosure · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Activity timeline · flow: screen-local · state: full/default · lifecycle: recurring record review. The expanded history makes the last relevant interaction hard to find. **Fix:** group activity by time or event and provide a visible history or filter control. Use actual call tasks to choose what to show first.

## Top moves (up to 3)
1. **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review · Make the record a hub with activity and the open deal leading; launch composers on selection.
2. **At:** screen: Contact detail action bar · flow: screen-local · state: full/default · lifecycle: recurring record review · Rank action roles and verify save/Delete semantics before changing behavior.

## Next
- **Structural** (do first): **At:** screen: Contact detail body · flow: screen-local · state: full/default · lifecycle: recurring record review · Compare both versions on the same call. Can reps find the last interaction and deal, then start either follow-up without reselecting the contact or losing a draft?
- **Executional** (after): **At:** screen: Contact detail body and controls · flow: screen-local · state: full/default · lifecycle: recurring record review · Apply the product’s hierarchy and control conventions, then inspect realistic content and viewport sizes.
- **Hand off**: **At:** screen: selected composer → record · flow: call/email completion · state: not shown · lifecycle: after composing · Compass can verify the return and state transition once a route is available.
```

---

## Example 2—Review with incomplete visual evidence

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
