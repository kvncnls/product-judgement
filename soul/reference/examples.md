# Soul examples

These fictional cases illustrate how the answer changes with the request. Use the actual evidence in a real review.

## Formal product audit — a recurring invoice workflow

**Input.** Desktop-only audit. Recordings show a freelancer sending weekly invoices by keyboard and pointer, retrying after an explicit rejection and opening the matching payment record. The confirmation shows the destination address beside the sent status. Confetti covers it for the first two seconds of every send, even with reduced motion on. The address remains readable afterward. The retry names the rejection, and the payment record opens without an effect and shows Paid, amount, date and invoice. The team wants to acknowledge payment more personally. No recipient interviews or recall tests are available.

```markdown
**Verdict:** inconsistent · fix the repeated, overbearing confirmation in the next pass. No release blocker observed in the reviewed workflow.
**Environment:** Desktop · 1366 × 768 · keyboard and pointer · normal and reduced motion · recordings. Mobile outside scope.

**Product:** invoicing for freelancers · **Path:** 3 beats, draft → recorded payment · **Ends feeling:** relief (hypothesis)
**Readiness:** Ready · recordings show send, retry and settlement reaching clear outcomes despite the P2 delay
**Screen:** editor, send confirmation and payment record
**Flow:** invoice to payment
**State:** draft, sent, rejected, retry, settled
**Lifecycle:** weekly sending and recurring settlement
**Coverage:** demonstrated states above. First use and reversals outside scope.
**Basis:** recorded sessions. Check ability to verify the destination in the first confirmed frame after Send in a matched replay.
**Blocker:** None observed.

## The path
| # | Beat · touchpoint · lifecycle | Current treatment | Frequency | Significance | Stakes | What to preserve or change and why |
|---|---|---|---|---|---|---|
| 1 | Edit draft · editor · weekly | Standard fields and saved status | Weekly | Low | Medium | Keep familiar typing and review |
| 2 | Send · confirmation · weekly | Confetti masks recipient | Weekly | Moderate | High | Expose the destination at once |
| 3 | Confirm payment · record · recurring | Paid status, amount, date and invoice | Per settlement | High | High | Preserve the verified payment details |

## Scorecard
**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

| Gate | Quality | Evidence strength | Why this score | Recommended change, if any |
|---|---:|---|---|---|
| Placement | 3/4 | Strong | The sent status and address appear together at confirmation. Settlement details appear in the matching payment record. | None justified by the evidence. |
| Proportion | 2/4 | Strong | Settlement stays calm. The two-second effect obscures the same detail on every send even with reduced motion on. | Remove the takeover in both settings. |
| Character | 3/4 | Strong | The retry names the rejection. The paid status identifies the amount, date and invoice. Both use specific language that helps verify the outcome. | None justified by the evidence. |
| **Total** | **8/12 · 2.7/4** | — | **Significant rework · 3 + 2 + 3** | Proportion is the only gate below the required 3/4. |

**Comparison:** Preserve the payment record and clear retry. No matched prior version. Record the same sends after removing the effect.

## Issues (most severe first)
- **[P2 · beat 2 · Desktop · Strong]** **At:** Send confirmation · invoice to payment · sent · weekly. Confetti hides the destination for two seconds even with reduced motion on. The address reappears, so verification is delayed but possible. **Fix:** Remove the overlay and show the confirmed address immediately.

## Strengths and opportunities
- **Keep** — Beats 1–3, Desktop. Editing stays familiar. The retry names the rejection. The record identifies the paid invoice without an extra step.
- **Optional** — Beat 3, Desktop. Try the project title alongside the amount, date and status if the title is available and private. Compare similar invoice numbers. Keep today's receipt if identification is no easier or the title exposes sensitive work.

## Next
- **Now** — Beat 2, Desktop. Remove the overlay and replay both motion settings.
- **After it lands** — Beat 3, Desktop. Check title availability before testing the optional change.
```

## Everyday review — the same workflow

> Keep the payment record and the clear retry message. Remove the confetti after Send. It covers the address for two seconds on every invoice, even with reduced motion enabled. That's exactly when a freelancer might want to double-check who received it. If you want the receipt to feel personal, try naming the project they got paid for, provided that information can stay private.

## Explore — a first impression on a marketing page

**Input.** A diagram editor promises that complex diagrams stay readable as teams change. Its page has a screenshot and an Open editor link. A working layout engine and a public example are available.

> Let someone add a team to the busiest column. Watching the diagram recover from the very change that usually ruins a layout could make the promise credible. Give them Undo. Keep the screenshot and direct link available while the demo loads or if it fails.
>
> Try that beside a static before-and-after of the same edit. Both should show the changed connections immediately, with a text explanation and keyboard access. If people can explain the change just as well from the stills, keep those. We haven't seen visitors try either version yet.

## Graphic critique — why do I prefer this one?

**Input.** A volunteer festival has two posters with the same performers. B uses large, overlapping names and a photograph of the crowd. A uses a smaller list and an empty stage. The designer prefers B. The social crop clips the date.

> B makes people feel like part of the image. The names crowd together in the same way the audience does. My hunch is that this relationship is what you're responding to. Try those names over the empty stage before deciding whether the photograph is essential. Keep the overlap where it reads, and move the date inside the social crop. We'd need feedback from the audience to know if they read it the same way.

## Identity — when to stop

**Input.** A venue uses the same asymmetric arch from its doorway on signs and tickets. The designer asks if the smallest badge needs a miniature illustration of the building too.

> Keep the arch alone. Its uneven sides already give the badge a connection to this venue. At that size the extra windows would compete with the door shape. Print a badge beside the ticket and see if the family resemblance survives in one ink.

For a full Moment Spec, see [Submit after 25 creative choices](build-example.md).
