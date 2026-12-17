# Soul examples

These are fictional inputs and worked outputs for calibration. Each illustrates one standalone mode. Use the actual evidence in a real review.

## Search — a recurring invoice workflow

**Input.** Desktop-only review. Recordings show a freelancer sending weekly invoices by keyboard and pointer, retrying after an explicit rejection and opening the matching payment record. On each successful send confetti covers the destination address for two seconds, including with reduced motion on. The address remains readable afterward. The team wants to acknowledge payment more personally. No recipient interviews or recall tests are available.

```markdown
**Verdict:** misplaced · fix the obscured confirmation in the next pass. No release blocker observed in the reviewed workflow.
**Environment:** Desktop · 1366 × 768 · keyboard and pointer · normal and reduced motion · recordings. Mobile outside scope.

**Product:** invoicing for freelancers · **Path:** 3 beats, draft → recorded payment · **Ends feeling:** relief (hypothesis)
**Readiness:** Ready · send, retry and settlement all reach clear outcomes
**Screen:** editor, send confirmation and payment record
**Flow:** invoice to payment
**State:** draft, sent, rejected, retry, settled
**Lifecycle:** weekly sending and recurring settlement
**Coverage:** demonstrated states above. First use and reversals outside scope.
**Basis:** recorded sessions. Check ability to verify the destination immediately after Send in a matched replay.
**Blocker:** None observed.

## The path
| # | Beat · touchpoint · lifecycle | Current treatment | Frequency | Significance | Stakes | Target and reason |
|---|---|---|---|---|---|---|
| 1 | Edit draft · editor · weekly | Standard fields and saved status | Weekly | Low | Medium | Expected, preserve typing and review |
| 2 | Send · confirmation · weekly | Confetti masks recipient | Weekly | Moderate | High | Expected, expose destination at once |
| 3 | Confirm payment · record · recurring | Paid status, amount, date and invoice | Per settlement | High | High | Elevated, connect the payment to the freelancer's work |

## Scorecard
**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Gate | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Placement | 2/4 | Strong | The record is useful, but expressive feedback competes with verifying the recipient at send time. | Keep the recipient visible from the first confirmed frame. |
| Proportion | 2/4 | Strong | Settlement stays calm. The two-second effect obscures the same detail on every send even with reduced motion on. | Remove the takeover in both settings. |
| Character | 2/4 | Strong | Plain retry and receipt feedback support confidence. The distracting send response interrupts that consistency. | Use the receipt's immediate factual wording at send time. |
| **Total** | **6/12 · 2.0/4** | — | **Significant rework · 2 + 2 + 2** | All three gates fall below the required 3/4. |

**Comparison:** Preserve the payment record and clear retry. No matched prior version. Record the same sends after removing the effect.

## Net-New moments (ranked, up to three)
None. A routinely consulted financial record already answers what was paid. No proposed reinvention adds enough control to justify its cost.

## Elevated moments
- **At:** Payment record · invoice to payment · settled · recurring · Desktop — optional recognition of work completed. Seeing a project name alongside the record might turn uncertainty into relief. The existing receipt is sound.

## Creative directions
**Moment:** Beat 3, Elevated. Compare the current receipt with the same amounts, timing and similar invoice numbers. Ask which project was paid and where to find the record.
- **Refined** — At settlement, pair “Paid” with the freelancer's project title. Low template and localization cost.
- **Unexpected** — Let the original invoice serve as its own receipt, preserving line items. Requires maintaining receipt and invoice states together.
- **Distinctive** — Match each settled amount to its original deliverable in the freelancer's project timeline. Requires reliable mappings and ongoing reconciliation.
- **Pick** — Try Refined on the private record, assuming project titles exist. It makes the connection without maintaining a second view. Keep the existing amount, date and status even if the title is missing. Never mark pending or rejected invoices paid. Use immediate text every time with or without motion. Keep today's receipt if identification is no easier or titles expose sensitive work.

## Issues (most severe first)
- **[P2 · beat 2 · Desktop · Strong]** **At:** Send confirmation · invoice to payment · sent · weekly. Confetti hides the destination for two seconds even with reduced motion on. The address reappears, so verification is delayed but possible. **Fix:** Remove the overlay and show the confirmed address immediately.

## Kept Expected, on purpose
Preserve editing, review and the standard Send action. A rejected send still needs its clear retry.

## Next
- **Now** — Beat 2, Desktop. Remove the overlay and replay both motion settings.
- **After it lands** — Beat 3, Desktop. Check title availability before testing the optional change.
- **Hand off** — None. The workflow and receipt already function.
```

## Explore — a first impression on a marketing page

**Input.** A diagram editor promises that large diagrams stay readable as they change. Its landing page has an accurate screenshot and a direct “Open editor” link. A working layout engine and a public example are available. Visitors want to know whether a late change would mean hours of rearranging.

```markdown
**Journey:** A first-time visitor evaluates the editor → decides whether it fits. The page and working engine are supplied. Visitor reactions and device performance are unverified.
**Protect:** Keep the explanation, readable static example and Open editor link immediately available. Returning visitors can go straight to work.

## Opportunities
- Hero · product evaluation · example loaded · first arrival — optional Net-New demonstration. Let a visitor see a late change ripple through a complex diagram. Doubt → wonder is the hypothesis. A generic welcome animation would leave their actual question unanswered.
- Open editor · product evaluation · ready · every visit — Expected. Preserve direct entry.

## Creative directions
**Moment:** First arrival, Net-New candidate. Compare against the screenshot. Use the same public diagram, edit, device and response time. Ask what changed and what work the editor handled.
- **Refined** — “Add a team” runs the real layout once. Highlight only the changed connections. One maintained example. Check whether visitors identify the edit.
- **Unexpected** — Let visitors deliberately break the layout by inserting a team into a full column. Reflow it in place with Undo. More input and focus states to support. Check whether people expect to be able to reverse it.
- **Distinctive** — Let visitors pin one team in place and add another. The diagram reorganizes around the protected team. Requires real pinning support and regression checks. Ask what remained fixed.
- **Shared safeguards** — Keep the static proof and link visible during delay or failure. Offer keyboard buttons, a text description of the change and an instant static before/after pair. Run only on demand. Use public sample data, store no visitor input and never replay on return.

## Recommendation
Prototype Unexpected beside the screenshot and Refined. It lets a visitor try their own failure case with one reversible edit. Refined costs less but gives them less control. Pinning support is unverified. If visitors miss the point or take longer to reach the editor, use Refined or retain the screenshot. Check later whether they remember the actual capability.
```

## Build — Submit after 25 creative choices

**Input.** A style tool promises a personal print based on 25 visual preferences. A first-time creator can already review, submit and open a private print. Each answer maps to a visible design choice. Submission can succeed even if rendering fails. The product retains drafts and can check submission status. Explore a more memorable ending.

```markdown
**Moment:** Final Submit and confirmed print for a first-time creator.
**Feeling:** anticipation → ownership (hypothesis) · **Frequency:** rare first result · **Significance:** high for someone making a personal print · **Stakes:** low while private · **Target:** Net-New

## Why this moment
- On the path: Submit button · style questionnaire · ready → pending → confirmed · first completion. The creator has made 25 deliberate choices.
- Budget decision: Keep typing, Back, Next and Review familiar. At section boundaries, acknowledge the finished palette with a named swatch. Save the defining moment for seeing how every choice shaped the print. This is one opportunity across button and result.
- Today: The supplied flow opens a private print after submission. Exact timing is not shown. Replay a slow submission before committing to an effect.

## Applicable states
| State or occurrence | Status | Applicability reason, evidence, or next check |
|---|---|---|
| Completion | Applicable | Confirm submission, then show the print when ready with a text description and private download. |
| Partial failure | Applicable | “Answers saved. Print unavailable.” Retry rendering only. |
| Permission | N/A | Viewing the private result requires no new permission. Sharing is a separate opt-in action. |
| Recovery / retry | Applicable | If status is unknown, check it before retry. Keep the draft and identify any rejected answers. |
| Cancel / exit | Applicable | Allow review or exit with the draft preserved. After submission, reopen the saved result. |
| Repeated use | Applicable | Return directly to the print. Let the creator inspect any choice again without replaying the reveal. |
| Reduced motion / low-motion | Applicable | Present the finished composition immediately with the same selectable parts and labeled answer list. |

## Alternatives
- **Refined** — The confirmed print opens with a key to its 25 choices. One maintained mapping. Test whether creators find their choices.
- **Unexpected** — On confirmation, turn the review grid into the print while keeping every tile inspectable. Requires maintaining both reading orders. Test whether people can still locate a specific answer.
- **Distinctive** — As answers accumulate, their marks fill the border of the final Submit button. Once confirmed and rendered, those same marks form the print. Select any mark to see its source. Requires stable mapping, contrast tests and a text equivalent. Check whether creators recognize the connection unaided.
- **Pick** — Try Distinctive. It connects effort to the result in the very control that ends the flow. Compare all three against the current print with identical answers, delay and a render failure. If people hesitate to submit or cannot tell what was saved, keep Refined. If the key adds no useful understanding, keep the current print.

## The rungs
- **Expected:** A standard Submit button, accurate pending status, confirmation and a private link to the print.
- **Elevated:** Give the button a border from the chosen palette. Confirm “All 25 choices saved” after acknowledgment and name the palette in the result.
- **Net-New:** Use Distinctive. The marks the creator placed on Submit become the inspectable artwork. Everything works with a static transition.

## Held constant
- Submit retains its label, contrast, focus, keyboard behavior, touch target and explained consequence. A single activation submits. Pending status prevents duplicate sends. No ceremony slows the result.
- Never reveal success on press. Keep honest status separate from rendering and expose recovery immediately.

## Constraints for the pick
- Keep the result private. Offer Download first. Optional sharing previews only the artwork for a chosen recipient, with no answers or identity attached. Allow editing, cancellation and a private exit. Check whether a recipient can use the print before adding an invitation.
- Verify that all 25 marks remain legible or simplify the border. No meaning depends on motion, color or sound.

## Gates
- [x] Visible on the default path.
- [x] Anticipation → ownership is the intended shift.
- [Not shown—reopen a saved print and repeat inspection] Continued usefulness.
- [x] One reveal at the first personally meaningful outcome.
- [Not shown—compare task time, submission confidence and recovery with the plain button] Speed, comprehension and control.
- [x] Static print and text key preserve the same meaning.
```

If the same 25 questions collect sensitive information for someone else's review, keep the action conventional. Explain who will see the answers, what remains editable and when a response is due. A private receipt may be the whole reward.
