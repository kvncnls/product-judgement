# Flywheel Examples

The diagnosis and Stage Spec below use the same product. The evidence is illustrative. Each input establishes what the reviewer knows.

## Example 1—Diagnose a retention complaint

**Input:** “People sign up and never come back. We think we need better re-engagement emails.” A support lead reviews exported tickets manually each week to decide what to fix. The product promises to prioritize themes. The business wants more teams to activate.

The desktop session used a 1280 × 800 viewport, keyboard and pointer. Mobile is supported but untested. The landing page says “Turn support tickets into prioritized themes” and “Get started.” It shows no example or CSV requirement. Email signup and six required workspace fields precede CSV upload. No sample is available. The empty dashboard says “No reports yet.” Analysis takes about four minutes. A toast says “Done.” In one observed session the lead missed the result until a moderator directed them to the report. They then identified a recurring issue and showed the supporting tickets. No follow-up decisions, return states or cohort data are available.

**Flywheel's output:**

```
**Verdict:** Trust is the earliest gap. Repair Activation first because every lead must configure a workspace and export data before seeing any evidence of usefulness. Resolve both major issues before release.
**Environment:** Desktop · 1280 × 800 · keyboard and pointer · flow description and one session · preferences unverified

**Product:** ticket analysis for support leads · first value: identify a recurring issue in the team's own tickets with supporting evidence · cadence: recurring weekly · success outcome: use a weekly finding to decide what to fix · stakes: medium given customer data
**Scope:** full relationship diagnosis
**Screen:** landing page, workspace setup, upload, dashboard and report
**Flow:** signup to first report
**State:** first encounter, required setup, empty dashboard, processing and completion
**Lifecycle:** arrival through first value
**Coverage:** desktop through assisted recognition · gaps: unassisted comprehension at entry, decision, weekly return and population rates
**Basis:** walked from a description and one observed session · confirm with: compare leads with and without an available export to distinguish missing data from reluctance to configure
**Blocker:** No P0 observed. Mobile readiness unverified.

## Value and return (unscored)
- First encounter: the headline promises prioritization. “Get started” hides the work ahead and there is no example. Ask a new lead what they expect to get, where they would start and what they would need.
- Benefit: compared with manual review, analysis might save effort at the cost of setup and sharing data. No preview demonstrates the promise. One lead received a report and explained a finding after help. Time saved and use in a decision remain unknown.
- Return or exit: next week's tickets create a fresh need. Comparing a new issue with last week's priorities could save work. Check whether leads actually make a second evidence-backed assessment.

## Conversion assessment
- Count a workspace once when a lead independently identifies a supported issue in its own data. Attribute to the first lead's signup device where linked. Track assisted outcomes separately.
- Start at signup initiation per eligible workspace. Compare the seven-day share and time to first value with the current path. Four minutes measures processing alone. Baseline unknown.
- Measure elapsed time to a fresh assessment and the share completing it within seven days of first value among all first-value workspaces with full follow-up. Exclude duplicate reads. Report pending and unlinked cases separately.
- Check decisions informed per eligible starter. Reconsider if faster setup increases unsafe uploads or fewer teams can act on the findings.

## Scorecard
**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

| Play | Quality | Evidence strength | Why this score | What raises it one point |
|---|---:|---|---|---|
| Trust | 2/4 | Moderate | The output is clear, but leads cannot assess it or anticipate the CSV requirement. | Show an example beside the promise and explain the import requirement. |
| Activation | 1/4 | Moderate | Every lead must complete six fields and supply data before seeing what a report contains. One reached the result, so access is possible. | Preview the output and defer fields with no processing or safety purpose. |
| Value Realization | 1/4 | Moderate | “Done” leaves the result hard to find. One lead needed help to inspect an otherwise useful finding. Prevalence unknown. | Reveal the top theme and its supporting tickets on completion. |
| Relationship | N/E—insufficient evidence | Unknown | Weekly intent is known. No return experience or repeated result is shown. | N/E—inspect the next week's analysis. |

| Environment | Quality | Evidence gap and next check |
|---|---|---|
| Mobile | N/E | Observe the same task from landing through opening the completed report. |

**Comparison:** Preserve the specific headline and links to source tickets. No comparable revision or mobile observation.

## Issues (most severe first)
- **[P1 · Activation · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Workspace setup → CSV upload · flow: signup to first report · state: six required fields and no preview · lifecycle: before first value. Leads must commit time and data without knowing if the output is useful. **Fix:** show a labeled sample and defer any setup verified unnecessary for safe processing.
- **[P1 · Value Realization · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Dashboard · flow: signup to first report · state: “Done” after processing · lifecycle: first value. The observed lead missed the result until prompted. **Fix:** surface the top theme with source tickets and access to the full report.
- **[P2 · Trust · Desktop observed · Mobile unverified · Moderate]** **At:** screen: Landing page · flow: signup to first report · state: promise without proof or prerequisites · lifecycle: arrival. Leads cannot assess the output or required data. **Fix:** show the sample beside the claim and disclose the CSV requirement.

## Fix this first
**At:** screen: Workspace setup → CSV upload · flow: signup to first report · state: required setup · lifecycle: before first value
Activation on desktop. Every lead faces the setup burden. Trust appears earlier, and the frequency of the missed result is unknown. Revisit that priority if further sessions show widespread failure to find reports.

## Next
- **Now**: **At:** screen: Workspace setup · flow: signup to first report · state: configuration · lifecycle: before first value · desktop · offer a sample, then ask only for essential information.
- **After it moves**: **At:** screen: Dashboard · flow: signup to first report · state: completion · lifecycle: first value · desktop · test independent recognition and a decision before investing in reminders.
- **Hand off**: **At:** screen: Dashboard · flow: signup to first report · state: completion · lifecycle: first value · desktop · Focal can review how the finding and supporting evidence appear together.
```

## Example 2—Design the first-report stage

**Input:** “Design the first-report experience the diagnosis called for.” Use the same supplied evidence. A sample, deferred fields and all proposed state behavior still need verification.

**Flywheel's output:**

```
**Stage:** First report—the Activation play, for a support lead evaluating the product.
**User goal:** Find a recurring problem with less effort than reading an export manually, while keeping customer data under control.
**First value:** independently identify an issue in the team's tickets and verify it against the source   ·   **Success outcome:** use weekly findings to choose what to fix   ·   **Cadence:** recurring
**Stakes:** medium

## Evidence / assumptions
- Evidence: six fields and a CSV precede any output. Analysis takes four minutes. One lead found an issue only after help locating the report.
- Proposal assumptions: a synthetic example can be shown before signup and some fields can be deferred. Confirm processing requirements, deletion rules and safe recovery before launch.

## The leak
- Today: leads cannot inspect the output before configuring a workspace and supplying their own data.
- Hypothesis: uncertainty about usefulness makes this effort hard to justify.
- Alternative: the lead may lack a usable export regardless of the demonstration. Inspect export availability separately.
- Confirm with: compare independent identification within seven days and subsequent decisions per eligible workspace against the existing path.
- Reconsider if: fewer teams act on a finding or an upload exposes data outside its authorized use.

## The design
- First encounter: show “Find recurring problems in your support tickets” and a labeled sample with a theme linked to example tickets. Explain that personal analysis requires an account, authorized CSV and about four minutes of processing. Ask new leads what they expect to get and where they would start.
- Let visitors inspect the sample without supplying data. “Analyze your tickets” begins signup. Request email and essential fields only. Explain what will be processed, who can see it and how long it stays before upload.
- During analysis, show actual progress when available, otherwise state that processing continues. On completion show the top theme, its source tickets and the full report.
- Value: a sample helps assess fit. Check whether the lead can explain an issue in their own report unaided. Follow up on the decision it informed.
- Return or exit: next week's tickets may justify another analysis. Test whether a comparison with prior themes helps identify a new priority. Keep any history under team control.

## State / applicability inventory
- Applicable states: completion, partial failure, recovery, cancellation and no ask.
- Completion: display the result and retention terms. Allow inspection, authorized saving or exit.
- Partial failure: identify rejected rows and the scope of any partial analysis. Let the lead correct the file before relying on results.
- Recovery: preserve safe settings, retry failed work once per request and prevent duplicate reports. Request the file again if it cannot safely be retained.
- Cancellation: show what will be discarded and what remains. Offer a return to the sample without uploading.
- No ask: the lead can leave with the result without an upgrade or invitation.
- N/A states or gates: no additional platform permission or commercial ask is proposed, so permission and decline prompts do not apply.
- Unknown behavior: verify cancellation, retention, deletion and recovery against the implementation.

## Conversion assessment
- Desktop and mobile measurement plan. Attribute linked journeys by signup device and check coverage separately.
- Qualified activation requires an independent finding in real data. Track sample engagement separately and check whether the team acts on the finding.
- Compare eligible workspaces starting signup against the current flow. Count each once within seven days, measure elapsed time from start and check decisions per starter. Also track all eligible entrants because the sample could change who starts signup.
- Measure time from first finding to another from a fresh analysis. Divide workspaces receiving that benefit within seven days by all first-value workspaces with a complete window. Deduplicate retries and report pending or missing follow-up.
- Investigate any decline in decisions per entrant or unsafe handling of customer data before rollout.

## Friction kept
- Review the scope and data terms before upload. Real analysis needs authorized source tickets.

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
- [x] Applicable states and exits are inventoried only where relevant; N/A reasons and unknown behavior are explicit
- [x] Protective and productive friction preserved
- [x] Any ask lands after the value it extends; declining preserves value already earned and any foregone benefit is explicit and noncoercive; a no-ask path is stated when relevant
- [ ] Nothing here hides cost, consequence, permission, reversibility, cancellation, or recovery — confirm actual data and cancellation terms before marking this complete.
```
