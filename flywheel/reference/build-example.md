# Full Stage Spec example — First report

A support lead reviews exported tickets each week to decide what to fix. The
product promises to prioritize themes. The supplied evidence says six fields
and a CSV precede any output, analysis takes about four minutes and one lead
found a useful report only after help locating it. A synthetic sample and
deferred fields still need verification.

**Proposed design**

Show a labeled sample before signup. Let the lead inspect the result, then
request only the information needed for an authorized analysis. On completion,
show the top theme with supporting tickets and a clear way to inspect the
report. Skip the referral prompt. If the lead chooses to share a finding
later, let them review the recipient and remove private fields first.

```text
**Stage:** First report—the Activation play, for a support lead evaluating the product.
**User goal:** Find a recurring problem with less effort than reading an export manually, while keeping customer data under control.
**First value:** independently identify an issue in the team's tickets and verify it against the source   ·   **Success outcome:** use weekly findings to choose what to fix   ·   **Cadence:** recurring
**Stakes:** medium

## Evidence / assumptions
- Evidence: six fields and a CSV precede any output. Analysis takes four minutes. One lead found an issue only after help locating the report.
- Proposal assumptions: a synthetic example can be shown before signup and some fields can be deferred. Confirm processing requirements, deletion rules, sharing permissions and safe recovery before launch.

## The leak
- Today: leads cannot inspect the output before configuring a workspace and supplying their own data.
- Hypothesis: uncertainty about usefulness makes this effort hard to justify.
- Alternative: the lead may lack a usable export regardless of the demonstration. Inspect export availability separately.
- Confirm with: compare independent identification within seven days and subsequent decisions per eligible workspace against the existing path.
- Reconsider if: fewer teams act on a finding, an upload exposes data outside its authorized use or sharing exposes private ticket content.

## The design
- First encounter: show “Find recurring problems in your support tickets” and a labeled sample with a theme linked to example tickets. Explain that personal analysis requires an account, authorized CSV and about four minutes of processing. Ask new leads what they expect to get and where they would start.
- Let visitors inspect the sample without supplying data. “Analyze your tickets” begins signup. Request email and essential fields only. Explain what will be processed, who can see it and how long it stays before upload.
- During analysis, show actual progress when available, otherwise state that processing continues. On completion show the top theme, its source tickets and the full report.
- Value: a sample helps assess fit. Check whether the lead can explain an issue in their own report unaided. Follow up on the decision it informed.
- Return or exit: next week's tickets may justify another analysis. Test whether a comparison with prior themes helps identify a new priority. Keep any history under team control.

## State / applicability inventory
- Applicable states: completion, partial failure, recovery, cancellation and no ask.
- Completion: display the result and retention terms. Allow inspection, authorized saving or exit. Leave any later sharing to the lead.
- Partial failure: identify rejected rows and the scope of any partial analysis. Let the lead correct the file before relying on results.
- Recovery: preserve safe settings, retry failed work once per request and prevent duplicate reports. Request the file again if it cannot safely be retained.
- Cancellation: show what will be discarded and what remains. Offer a return to the sample without uploading.
- No ask: the lead can leave with the result without an upgrade or invitation.
- N/A states or gates: no additional platform permission or social request is proposed here. Check access separately if a lead later chooses to share.
- Unknown behavior: verify cancellation, retention, deletion, sharing privacy and recovery against the implementation.

## Conversion assessment
- Desktop and mobile measurement plan. Attribute linked journeys by signup device and check coverage separately.
- Qualified activation requires an independent finding in real data. Track sample engagement separately and check whether the team acts on the finding.
- Compare eligible workspaces starting signup against the current flow. Count each once within seven days, measure elapsed time from start and check decisions per starter. Also track all eligible entrants because the sample could change who starts signup.
- Measure time from first finding to another from a fresh analysis. Divide workspaces receiving that benefit within seven days by all first-value workspaces with a complete window. Deduplicate retries and report pending or missing follow-up.
- Investigate any decline in decisions per entrant, unsafe handling of customer data or inappropriate sharing before rollout.

## Friction kept
- Review the scope and data terms before upload. Real analysis needs authorized source tickets.
- Confirm recipients and private fields before sharing a result. This protects ticket content even when the share path adds a step.

## The ask
- Ask: None—no ask on this stage
- Lands after: N/A—no ask
- Declining changes: N/A—no ask

## Gates
- [x] The person can discover what they can do or learn and assess the commitment
- [x] The plan distinguishes demonstrating the benefit, delivering it and verifying its use
- [x] First value and success fit the cadence, including a reason for repeat use or a confident exit
- [x] The leak and diagnostic hypothesis are grounded in evidence or labeled as assumptions, and the confirming metric or behavior is named
- [x] Every required step has a purpose the user could be told
- [x] Applicable states and exits are inventoried only where relevant. N/A reasons and unknown behavior are explicit
- [x] Protective and productive friction preserved
- [x] Any ask lands after the value it extends. Declining preserves value already earned and any foregone benefit is explicit and noncoercive. A no-ask path is stated when relevant
- [ ] Nothing here hides cost, consequence, permission, reversibility, cancellation or recovery. Confirm actual data and cancellation terms before marking this complete.
```
