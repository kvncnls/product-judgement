# Flywheel Examples

This file calibrates a full diagnosis. The evidence is illustrative. Each
input establishes what the reviewer knows. For a full stage handoff, see the
[Stage Spec example](build-example.md).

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
**Scoring** · Aim for at least 3/4 (75%) in every criterion. That’s solid design. 4/4 (100%) is exemplary. You don’t need a perfect score.

| Play | Quality | Evidence strength | Why this score | Recommended change, if any |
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

## Build guidance

This file calibrates a full diagnosis. For a bounded change, answer the
question directly with the behavior, user consequence, tradeoff and check.
For a whole stage or explicit spec request, use the [full Stage Spec example](build-example.md).
