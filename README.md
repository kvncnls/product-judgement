# Product Judgement

**Shape the whole experience.**

Start with [Product Judgement](./product-judgement) to decide what belongs in your product, integrate a feature or review the whole experience. You can also use any of the five specialists independently. Each folder works with no runtime build step.

**Have a design?** Select a frame or open the project and ask `Review this design $product-judgement`. Product Judgement starts with what a person can see, then checks what the code does when it’s available. You can start without a brief.

**Still deciding whether to build it?** Use Signal to weigh the evidence, compare alternatives and choose the smallest useful next step.

[Quick install](#quick-install) · [What each skill returns](#what-each-skill-returns) · [How to use](#how-to-use) · [Scoring and evidence](#shared-audit-contract)

## Skills

| Skill | What it does | When to use it |
| --- | --- | --- |
| [**Product Judgement**](./product-judgement) | Reviews the design, traces the matching code and recommends what to change first. | How well does this experience work? Which design should we try? |
| [**Signal**](./signal) | Tests the case for investing against what people do today. | Should we build this, run a smaller test or spend the time elsewhere? |
| [**Focal**](./focal) | Checks whether people can see what matters, recognize an action and predict its effect. | Does this button do what its label promises? |
| [**Compass**](./compass) | Follows the path from the starting point to the outcome, including wrong turns and recovery. | Can someone finish, check the result or safely pick up where they left off? |
| [**Flywheel**](./flywheel) | Checks what people gain, how soon they get it and whether another visit is useful. | Can visitors tell if this is for them? What would bring them back? |
| [**Soul**](./soul) | Gives creative direction and critique for apps, marketing and graphic design. | What gives this work character, and what could make it stronger? |

**What counts as a good experience?**

A holistic audit considers **Focal → Compass → Flywheel → Soul** in that order. Product Judgement assesses the areas that apply, reports the findings separately for each device and ranks fixes by their consequences. **Signal and Product Judgement are unscored.** Focal, Compass and Soul each score up to **12**. Flywheel scores up to **16**, or **4** for one targeted play. There’s no combined product score.

**Every criterion must score at least 3/4 (Strong).** A lower score means poor design in that area. A 4/4 is exemplary. Fix critical (P0) and major (P1) issues before release regardless of the total.

<details>
<summary>See the criteria and compare two scores of 9/12</summary>

- **Focal** scores information architecture, progressive disclosure and visual hierarchy. Can people find what matters and tell what to do next?
- **Compass** scores orientation, path economy and continuity. Do people know where they are, avoid unnecessary steps and keep their place?
- **Flywheel** scores trust, activation, value realization and relationship. Can people get started, recognize the benefit and return or finish when it makes sense?
- **Soul** scores placement, proportion and character in formal UX audits. Everyday critiques are unscored. Do distinctive details appear at the right moments and feel appropriate even after repeated use?

Two screens can both earn **9/12** from Focal. With **3 + 3 + 3**, every criterion meets the minimum and the result is **Solid**. With **4 + 3 + 2**, one criterion falls short and the result is **Significant rework**.

Each score needs supporting evidence. If a required criterion can't be evaluated, the review marks it **N/E** and omits the total. See the [full scoring rules](#shared-audit-contract).

</details>

## Quick install

For all six skills from this checkout, run `./scripts/install.sh`. For the default branch, select the skills by name with the [Skills CLI](https://skills.sh/docs/cli). Use pnpm 11 or newer with `minimumReleaseAge` at 1,440 minutes or higher.

```sh
pnpm dlx skills@1.10.0 add kvncnls/product-judgement --skill product-judgement signal focal compass flywheel soul
```

Published installers and tagged archives include the skills present in that release. The interactive installer lets you choose the tools, skills and installation location.

```bash
npx product-judgement
```

It installs copies, so update with `npx product-judgement@latest`. Pass flags to
skip the questions: `npx product-judgement --agent claude --agent cursor`.

Claude Code and Codex can also install this repository as a native plugin:

```bash
claude plugin marketplace add kvncnls/product-judgement
```

```bash
claude plugin install product-judgement@product-judgement
```

```bash
codex plugin marketplace add kvncnls/product-judgement
```

```bash
codex plugin add product-judgement@product-judgement
```

**Upgrading from Shape?** The coordinating Skill is now `product-judgement`. Reinstall from the updated source. Change `$shape` to `$product-judgement` in saved prompts. In Claude Code, replace `/shape` with `/product-judgement` for folder installs or `/product-judgement:shape` with `/product-judgement:product-judgement` for plugin installs. The installer still accepts `--skill shape` and selects the new name. Check older copies for local edits before retiring them.

If you installed links using `./scripts/install.sh`, rerun it from the same checkout with the same agent and scope. After installing each replacement, the script retires only links pointing to that skill's former path in this checkout. It preserves custom copies and links to other checkouts.

Restart your agent after any install so it reloads the Skill metadata.

Working on the Skills themselves? Clone the repository and run the installer
directly — it symlinks by default, so `git pull` updates every agent at once:

```bash
git clone https://github.com/kvncnls/product-judgement.git
```

```bash
cd product-judgement && ./scripts/install.sh
```

Then ask for an audit: `audit this dashboard with Focal`, or `audit this app with Product Judgement`.

Using Claude Desktop, Claude.ai, ChatGPT, or another agent? See [Install](#install) for uploads, single-file bundles, project-scoped setups, and the script that covers everything else.

## Why this collection exists

Suppose a game directory has a **Play now** button that opens a details page. A visitor wants to find a game they can play with a friend. The team is considering personalized recommendations.

- **Signal** compares that investment with a simpler alternative, such as showing which games support inviting friends. The decision depends on whether the problem is finding a game or judging fit.
- **Product Judgement** starts at the card and traces the click. **Focal** owns the misleading label. If returning from the details page also clears the visitor’s filters, **Compass** owns that separate problem.
- **Flywheel** checks whether the visitor learned enough to choose. An outbound click alone cannot establish that both friends started playing. **Soul** checks whether details such as save feedback help without interrupting the next choice.

Product Judgement can recommend fixing the label now while leaving the investment decision open. It gives each cause one owner, preserves consequences supported by evidence and drops recommendations that no longer apply.

## Scope

Bring the task, constraints and any evidence you have. The skills distinguish observations from assumptions and suggest how to verify uncertain claims. A score alone cannot establish demand, accessibility compliance or conversion lift.

- **Focal** checks the purpose of each section and compares **affordances** (what people can do) with **signifiers** (the cues that tell them how). A button labeled “Play now” promises to start a game. If it opens a description, “View details” sets the right expectation.
- **Compass** checks where people are, how much effort the journey takes and what carries over between steps. Reapplying a filter wastes effort. A confirmation before permanently deleting a saved list adds useful friction by giving someone a chance to catch a mistake.
- **Flywheel** checks whether people can trust the experience, reach their goal and recognize the result. For a directory, a successful handoff to a game can be the goal.
- **Soul** helps you understand why a design works, what feels generic and where to take a creative risk. For a comparison you need to see or try, use Design Lab if available. Either Skill works alone.

## What each Skill returns

Use **Consult** for a short recommendation. Each of the four UX reviewers also supports **Build** for a proposal with unscored checks and **Audit** for an evidence-based review. Signal stays unscored throughout.

| Skill | Build output | Audit-style output | Local conclusion |
|---|---|---|---|
| [**Product Judgement**](./product-judgement) | One proposal that shows how the changes work together in Design, or a comparison in Explore | **Holistic audit** with a decision summary, applicable native scorecards, shared coverage, one owner per issue and prioritized changes with Screen · Flow · State · Lifecycle locators | What can proceed and what should be improved first? |
| [**Signal**](./signal) | Decision brief or opt-in interview | Unscored assumptions and next test | What deserves investment? |
| [**Focal**](./focal) | A focused screen change with its rationale and check, or a full [Screen Spec](./focal/reference/screen-spec.md) with information, disclosure, controls, hierarchy and states | **Screen review** with a rationale for Information Architecture, Progressive Disclosure and Visual Hierarchy. Total `/12` when all three are supported. Standalone reviews group control findings and verification steps alongside prioritized fixes. | Does the screen satisfy **One Screen, One Clear Intent**? |
| [**Compass**](./compass) | A focused route change with its rationale and check, or a full [Flow Spec](./compass/reference/flow-spec.md) with routes, effort, orientation, recovery and outcomes | **Flow review**—three-discipline `/12` scorecard with per-discipline rationales, issues, up to three top moves, and structural/executional next steps, all located by Screen · Flow · State · Lifecycle | Is the user **Never Lost**? |
| [**Flywheel**](./flywheel) | A focused change to what people are asked to do and when, or a full [Stage Spec](./flywheel/reference/stage-spec.md) covering first value, cadence, outcomes, requests and exits | **Diagnosis**—a full four-play scan with `/16` only when every play is evaluable, or one targeted `/4` stage review. It identifies the earliest supported loss separately from the most important repair. | Where does progress toward the intended outcome break down, if an evidenced leak exists? |
| [**Soul**](./soul) | Creative direction, [critique](./soul/reference/examples.md) or a focused design for a product, campaign, illustration or visual identity. A full [Moment Spec](./soul/reference/moment-spec.md) is available for complex interactions. | Everyday reviews are unscored. A **formal product audit** assesses Readiness separately from Placement, Proportion and Character (up to 12 points). | What should people feel or remember, and what makes it specific to this work? |

For Flywheel, a **leak** is an evidenced loss of progress toward the intended outcome: people may leave before reaching value, fail to recognize value, or stop returning when recurring use serves their goal. Judge this against the product's cadence. A finite or infrequent service can succeed through safe completion, handoff, and exit; lack of return alone is not a leak.

## Shared audit contract

### Design from first principles

If all of today’s requirements were known on day one, would the experience still work this way? Focal asks what belongs on the screen. Compass checks where the paths should meet or branch. Flywheel asks when a commitment is justified. Soul considers what gives the whole experience character and where restraint helps.

Product Judgement asks the question across the whole task before the specialist reviews and again with their suggestions combined. It can recommend a broader change when that explains a local problem. It also identifies the smallest useful step and what should keep working. The scores always describe the current experience.

### How the skills work together

Use a specialist for a focused question. Product Judgement brings in other reviewers only when they can change the decision or protect the user’s outcome. It checks prior research against the current audience, task and version. If a product assumption still matters, Product Judgement can consult Signal for that question. It asks you only for a missing fact that would prevent useful advice.

The reviewers share the user’s goal, current alternative, first benefit, observable success and constraints. They preserve the source and limits of each claim. Repeating a hypothesis adds no evidence. Assign each cause to the criterion that best describes the observed failure. Within one review, a second deduction needs a separate defect that survives the first repair. Each specialist can still report a distinct, evidenced consequence.

Product Judgement separates three decisions. Is the opportunity worth pursuing? Is the experience ready for the intended use? What can proceed now? A working prototype might justify a pilot while demand for a production rollout remains uncertain.

A review starts with observation. Use test data or a sandbox for consequential actions. A review alone does not authorize a purchase, submission, invitation, deletion or access change. Separate a local confirmation from service receipt, fulfillment and the recipient’s actual use.

Focal reviews each screen, Compass each independent journey, Flywheel each audience and outcome, and Soul each journey with its individual moments. Preserve separate findings for roles when their outcomes differ. A sent invitation and a teammate receiving access are distinct outcomes.

### Desktop and mobile are separate assessments

Lead with the decision and its evidence. Show the dimensions for each assessed screen, journey or outcome per device, then any valid totals. Never blend devices or add the four skills together. Include tablet when relevant. Respect a single-device brief. A desktop screenshot can establish layout at the shown size while mobile remains unverified.

Report **quality** (0–4 or N/E), **evidence strength** (Strong, Moderate, Weak or Unknown) and **severity** (P0–P3 for issues) independently. A serious, repeatable keyboard trap has strong evidence even when the number of people affected is unknown. Record viewport, input, preferences, source and gaps. A physically tested phone, an emulated viewport and a static frame support different claims.

Label findings Desktop only, Mobile only, Shared or Unverified. Use “Desktop observed · Mobile unverified” until equivalent testing establishes exclusivity. Document shared causes once with consequences per device. A P0 on any supported path blocks release. A P1 also requires repair before release. Missing critical coverage makes a positive decision provisional.

#### Example of a matched Compass review

These are hypothetical checks of the same form before and after one revision. Orientation and Continuity remain at 3 on both devices. The revisions differ in Path Economy.

| Environment | Path Economy | Observation | Evidence | Priority | Secondary total |
| --- | --- | --- | --- | --- | --- |
| Desktop, keyboard, 1440 × 900 | 2 → 3 | Saved values remove repeated entry. | Strong | Resolved | 8 → 9 / 12 |
| Mobile, touch, 390 × 844 | 3 → 2 | The keyboard covers Continue until manually dismissed. | Strong | P2 | 9 → 8 / 12 |

Desktop now meets the minimum. Mobile drops to **Significant rework** because Path Economy is 2/4. Keep the desktop gain and retest Continue with the mobile keyboard open. Compare revisions within each device under equivalent conditions.

Build proposals are unscored. A focused change explains what to do, who benefits, what to preserve and how to check it. Full specifications mark each gate pass, fail or N/A with a reason and identify applicable states. Audits evaluate an existing experience. Each supported local dimension receives an integer score from `0–4`.

| Score | Canonical label | Shared meaning |
|---:|---|---|
| **0** | **Broken or harmful** | The dimension fails outright, blocks its core outcome, actively inverts the intended behavior, or creates material harm. |
| **1** | **Major failure** | The outcome may remain technically possible, but the dimension is seriously compromised, unreliable, or largely absent. Substantial correction is required. |
| **2** | **Partial or inconsistent** | The basic function exists, with a material weakness, missing decision, or inconsistency that prevents dependable quality. |
| **3** | **Strong** | Dependable, context-appropriate work with only minor gaps. This is the minimum for every criterion. |
| **4** | **Exemplary—above and beyond** | Fully realized and unusually effective for the relevant context, including realistic states and constraints. This is intentionally uncommon, not the normal target. |

**Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

Start with what people could see and do. Within one Skill, count a defect once. Before lowering another criterion, name a separate problem that would remain after the first repair. A pass also needs evidence. For example, a clear preview can show that someone knows what to edit. To judge Continuity, check whether their selections survive the trip back from editing.

Add the scores for each complete assessment. The total is `/12` for Focal, Compass, and Soul and `/16` for Flywheel. All 3s give **9/12** or **12/16** respectively. A targeted Flywheel review reports just the selected play **/4**, with no total, average or band. Product Judgement preserves the separate results.

Each installed reviewer and Product Judgement includes the same standalone calculator. From a Skill folder, run `python3 scripts/score_band.py flywheel 2 1 1 2` to check a complete Flywheel scorecard. The result is **Broken** at exactly 1.5. For Focal, add `--comprehension-failed` when a consequential comprehension failure is verified. In a text-only bundle, use the first matching rule before rounding the displayed average to one decimal place.

| Band | Rule |
|---|---|
| **Broken** | Any score is 0 or the average is at most 1.5. |
| **Significant rework** | Any score is 1 or 2. |
| **Solid** | Every score is at least 3 and the average is below 3.5. |
| **Excellent** | Every score is at least 3 and the average is at least 3.5. |

A consequential comprehension failure also caps Focal at **Solid**. A higher score elsewhere cannot cancel a weak criterion. Release readiness depends separately on severity and coverage.

`N/E` means **not evaluated**, not zero. Use `Outside scope` for an unrelated area and `N/E—insufficient evidence` for an applicable judgment the evidence cannot support. A missing variant does not automatically invalidate a dimension. Targeted Flywheel reviews may mark other plays `N/E—outside targeted scope`. For an applicable review, a scale whose Skill is not installed alongside Product Judgement uses `N/E—Skill not installed`. When a required dimension is unevaluable, report supported findings and the evidence check. Omit the native total, average, common band and weakest-dimension ceiling for that assessment. Keep unknown behavior in validation.

### Scores must explain themselves

A score without an explanation is invalid. Every scorecard row must show the chain **evidence → consequence → rubric anchor → next-point change**:

- **Evidence**—what was observed, inferred, tested, walked, or measured, anchored to the relevant surface or transition, app state, and lifecycle moment.
- **Consequence**—what that condition costs the user or product in the Skill's terms.
- **Rubric anchor**—why the evidence earns this integer. A `2` says what works and names the material weakness. A `3` identifies the observed strength that meets this standard. A `4` identifies what makes it unusually effective.
- **Next-point change**—the smallest supported improvement or evidence check needed to establish the next score. A strong `3` may say `None justified by the evidence`; do not invent a flaw or extra work to pursue `4`. A `4` says `None—already exemplary.`

Do not award credit for behavior the artifact does not expose, and do not turn an unseen state into a failure without a rubric basis. Mark it `not shown` in Coverage/Basis and name the validating check. The total is the exact sum of the justified component scores; never derive component scores from the total.

`Focal 7/12` is therefore incomplete. A valid result must show something like: `Information Architecture 2/4`—the screen groups the core content but leaves two independent jobs resident, so the user still sorts competing outcomes; split or demote one job to reach 3. `Progressive Disclosure 2/4`—the primary facts are visible but secondary history loads at full depth; cap the default and defer the rest to reach 3. `Visual Hierarchy 3/4`—the rendered screen gives the primary action clear emphasis and keeps supporting content legible, so the next action is easy to identify; this is dependable hierarchy, with no unusually effective quality evidenced to justify 4; next-point change: `None justified by the evidence`. Then report **7/12 · 2.3/4 · Significant rework**.

Six concepts remain separate in every audit.

- **Evidence strength** describes how directly the source supports the specific claim. Weak or missing support for an essential criterion calls for a check before assigning points.

- **Dimension score**—quality within one Skill-specific discipline, play, or gate.
- **Overall quality band** reflects the weakest criterion, the exact average and any applicable comprehension cap.
- **Issue severity**—P0 Critical, P1 Major, P2 Moderate, or P3 Minor, assigned from consequence, reach, and recoverability.
- **Blocker**—an explicit release-critical condition; every P0 is a blocker, but a blocker does not automatically rewrite a score to `0`, and a score of `0` does not automatically imply P0.
- **Local verdict**—the Skill's own north-star conclusion, evaluated independently from the common band.

### Issue severity

| Priority | Meaning |
|----------|---------|
| **P0 — Critical** | Blocks the core outcome, traps people, destroys work or state, risks material harm, conceals a material cost, consequence, permission or risk, removes informed choice or uses coercion. Block release. |
| **P1 — Major** | Materially undermines comprehension, completion, orientation, trust, value or return for an affected group. Fix before release. |
| **P2 — Moderate** | Causes real but limited friction or confusion with a workable recovery and no material loss. Fix in the next planned pass. |
| **P3 — Minor** | Low-impact craft, consistency or polish. Fix when time permits. |

Check P0 first. For P1 versus P2, name the observed consequence and what recovery actually achieved. Repeated withdrawals from a key action because its consequences are unclear warrant P1 even if an alternative exists. Extra steps people reliably clear to finish safely with their result intact warrant P2. Escalate when the steps materially obstruct the outcome. Frequency alone cannot decide. State the observed reach without extrapolating. Keep untested paths unassessed. Reserve “no issue” for assessed paths.

Every audit declares **Coverage** with a four-part implementation locator: **Screen** (the exact UI surface), **Flow** (the named journey or transition, or `screen-local`), **State** (the exact rendered or system condition), and **Lifecycle** (the exact user/product moment). Every issue, top move, Next item, handoff, and Product Judgement priority change carries the same four fields, so the reader can open the right place and reproduce how and when the condition occurs. Here, lifecycle means the user's journey or relationship with the product (first run, pre-value activation, recurring use, interruption/resume, re-entry, lapse), not a software release phase. Never use only `the dashboard` or `onboarding`; if a field is not evidenced, write `not shown` and name the validating check instead of inventing behavior.

Every audit also states its evidence **Basis** and the fastest test, behavior, or metric that would confirm its most consequential uncertain claim.

## How to use

Ask for a quick opinion for one decision, a design proposal for a change, or an audit for a review with scores. To compare alternatives, ask to explore them against the same task. Consultations, proposals and comparisons are unscored.

The slash-command examples below use **Claude Code folder installs**. With the Claude Code plugin, prefix the Skill name with `product-judgement:`, for example `/product-judgement:focal` or `/product-judgement:product-judgement`. In other agents, ask for the Skill by name or use the agent's own picker or invocation syntax.

### Before there is a design

```text
/signal Should we personalize game recommendations? What could we test first?
/signal Interview me one question at a time about how visitors choose a game.
/product-judgement Explore a filter, a curated list and a guided picker for finding a game to play with a friend.
/product-judgement Design a flow that lets people skip the picker and browse immediately.
/product-judgement Give me a quick opinion on whether to ask for player count before showing results.
```

### From Figma or Paper

Select the relevant view. If you have the other screens, branches or recovery states, include them for a journey review. With a static frame, the reviewer can explain the visible cues and identify what to test.

```text
/focal Audit the game cards. Can visitors spot multiplayer games and tell what each button does?
/compass Review this path from filtered results to a game page and back. Where could I lose my place?
/flywheel What evidence would tell us if people leave to play a game or give up looking?
/soul Compare the first save and the tenth. Which feedback should stay each time?
/soul Review these poster drafts. Why does the lettering work on the sign but disappear on the badge?
```

A frame can show a button's label and selected state. Use a working version to check activation, persistence, timing and recovery. Supply loading, empty, error, success and permission states when relevant. The audit marks missing evidence as `not shown`.

### From the codebase (recommended)

Open the project or point to the relevant route. Product Judgement checks the visible design, follows the matching implementation to its last verifiable effect, then checks project notes and earlier briefs. A quick question can go straight to the relevant specialist.

```text
/focal Check whether “Play now” starts a game or opens another page.
/compass Check Back navigation after opening a game from filtered results.
/flywheel Which events show an outbound click? Can we verify that anyone started a game?
/soul Review the feedback after a game is saved, including repeat saves and reduced motion.
```

For a review across the whole experience, give Product Judgement the task and the devices in scope.

```text
/product-judgement Audit finding a multiplayer game, checking its details and starting it. Compare desktop and mobile.
/product-judgement Revisit our pilot. Which changes helped people choose a game, and what evidence would justify a rollout?
```

Product Judgement distinguishes `Outside scope` from missing evidence and an unavailable reviewer. On a page that answers a product question, Flywheel can assess the answer and Soul the first impression. A working calculator brings Focal into scope. Compass applies where there is a route to follow. A missing applicable reviewer gets `N/E—Skill not installed` and makes the combined recommendation provisional. With fewer than two applicable reviewers available for a cross-area request, Product Judgement offers the available focused review.

Share the context that could change the recommendation. A product brief, support requests, usability observations, analytics or a technical constraint can explain why a design works the way it does. The skills flag assumptions when evidence is missing.

## Install

Each Skill is a folder with a `SKILL.md` at its root, which is the shape Claude Code, Cursor, Codex, and Gemini CLI all read. Pick the row that matches where you work.

| Environment | How it installs | Invocation |
|---|---|---|
| Any agent below, in one command | `npx product-judgement` | Ask for the Skill by name |
| Claude Code | Plugin, from this repository | Ask for the Skill by name; Claude Code also supports `/product-judgement:product-judgement`, `/product-judgement:focal`, etc. |
| Cursor | Folder install from this repository | Ask for the Skill by name after running the Cursor install command below |
| Codex | Plugin, from this repository | Ask for the Skill by name |
| Claude Desktop, Claude.ai | Upload a Skill `.zip` | Ask for the Skill by name |
| ChatGPT, custom GPTs | Upload the combined Markdown bundle | Ask for the Skill by name |
| Anything else, or a project-scoped setup | `scripts/install.sh` | Ask for the Skill by name or use the agent’s Skill picker |

### Claude Code and Codex

Claude Code and Codex can read the plugin manifests from this repository, so installation is one marketplace and one plugin.

Claude Code:

```bash
claude plugin marketplace add kvncnls/product-judgement
claude plugin install product-judgement@product-judgement
```

Codex:

```bash
codex plugin marketplace add kvncnls/product-judgement
codex plugin add product-judgement@product-judgement
```

In Claude Code, the equivalent session commands are `/plugin marketplace add kvncnls/product-judgement` and `/plugin install`. Confirm that the plugin lists all six Skills.

### Cursor manual install

Cursor users can install the Skills without a marketplace listing. Clone the repository and run the installer for the current user:

```bash
git clone https://github.com/kvncnls/product-judgement.git
cd product-judgement
./scripts/install.sh --agent cursor
```

The default install creates links from `~/.cursor/skills/` to the cloned repository, so pulling the repository updates the installed Skills. Add `--copy` for standalone copies, or use `--scope project` to install into `.cursor/skills/` for one project. Restart Cursor after installation, then ask for Signal, Product Judgement, Focal, Compass, Flywheel, or Soul by name.

In Claude Code, plugin Skills use namespaced commands such as `/product-judgement:product-judgement` and `/product-judgement:focal`. Folder installs use bare Skill names such as `/product-judgement` and `/focal`. Other agents expose their own picker or invocation syntax; asking for Focal by name also makes the intended lens clear. Use [the install script](#any-other-agent-or-a-project-scoped-install) for folder installs.

Update or remove an installed plugin with its own tooling:

```bash
claude plugin update product-judgement
codex plugin marketplace upgrade product-judgement
```

For a Cursor folder install, run `git pull` in the cloned repository. Linked installs update immediately; rerun `./scripts/install.sh --agent cursor --copy` when using standalone copies.

### Claude Desktop and Claude.ai

Claude.ai takes a Skill as a `.zip` whose root is the Skill folder. Follow the [upload package instructions](./CONTRIBUTING.md#building-upload-packages) to build verified ZIPs from this checkout.

The published `v1.0.0` ZIPs predate the frontmatter compatibility fix. Do not use those archives for uploads. A newer release must pass the archive checks before replacing this source-build recommendation.

Enable **Code execution and file creation** in Settings → Capabilities, then upload the `.zip` under Settings → Capabilities → Skills. Repeat for each Skill you want. Install Product Judgement and all four UX reviewers for full audit coverage. Add Signal for discovery.

### ChatGPT, custom GPTs, and other single-file environments

Some tools accept only one Markdown file. [`bundles/all.md`](./bundles/all.md) is the whole collection—all six Skills, generated from the same sources—in one file, which is what a holistic audit needs:

```bash
cp bundles/all.md ~/Desktop/product-judgement.md
```

Upload it as a ChatGPT Project or custom GPT knowledge file, or attach it to a Claude Project. For the coordinating Skill, upload [`bundles/product-judgement.md`](./bundles/product-judgement.md); for a foundational Skill, use its own bundle, such as `bundles/focal.md`, and ask for that Skill when needed. Prefer native Skill installation when supported so references load only for the selected mode. Avoid appending a full bundle to `AGENTS.md` or another always-loaded rules file: doing so loads the methodology on unrelated requests and removes progressive disclosure.

### Any other agent, or a project-scoped install

`scripts/install.sh` symlinks the Skill folders into whichever agents it finds, with no Node and no build step. Because the links point back at your clone, `git pull` updates every agent at once.

```bash
git clone https://github.com/kvncnls/product-judgement.git
cd product-judgement
./scripts/install.sh
```

It targets Claude Code, Cursor, Codex, Gemini CLI, and opencode, and installs the bare Skill folders. Useful variations:

```bash
./scripts/install.sh --agent claude --agent cursor   # only these agents
./scripts/install.sh --skill focal --skill compass   # only these Skills
./scripts/install.sh --scope project                 # into ./.claude/skills and friends
./scripts/install.sh --copy                          # independent copies, not symlinks
./scripts/install.sh --list                          # print target directories, change nothing
./scripts/install.sh --uninstall                     # remove recognized installations
```

The installer recognizes any symlink resolving exactly to a Skill in this checkout as an installation, including a link you created manually. It replaces or removes those links and unchanged copies carrying its provenance marker. It stages replacements and checks copy integrity before switching. Unknown entries, older unmarked copies, and customized copies are preserved with an explanation. If one conflicts, move it to a backup location you choose, review any customizations, and rerun; the installer does not delete it for you. A failed or interrupted replacement restores the original when possible or reports the retained rollback path.

OpenCode user installs go to `~/.config/opencode/skills`; project installs use `.opencode/skills` inside the project root.

Run `./scripts/install.sh --help` for the full set. Restart your agent afterwards so it reloads Skill metadata.

To wire up an agent by hand, link each Skill folder into that agent's Skill directory. The common global locations are `~/.claude/skills/` for Claude Code, `~/.cursor/skills/` for Cursor, and `~/.agents/skills/` for Codex, which also reads a repository's `.agents/skills/`:

```bash
ln -s "$(pwd)/focal" ~/.claude/skills/focal
```

Consult the agent's current documentation, because discovery paths change.

### Skills CLI

The [Skills CLI](https://skills.sh/docs/cli) is an alternative that keeps one canonical copy and links supported agents to it. It requires Node and pnpm **11 or newer** for the `dlx` examples below: this is the first pnpm version whose [dlx execution respects project release-age policy](https://pnpm.io/cli/dlx#security-and-trust-policies). Run these commands from this checkout, whose `pnpm-workspace.yaml` requires `minimumReleaseAge: 1440` (24 hours). Preserve any stricter policy in your own environment.

```bash
pnpm dlx skills add kvncnls/product-judgement --skill '*' -g -a claude-code -a codex -a cursor -y
```

Run `pnpm dlx skills add kvncnls/product-judgement` to be asked which Skills, agents, and scope you want, or name one Skill directly:

```bash
pnpm dlx skills add kvncnls/product-judgement --skill focal -g
```

Check for upstream changes with `pnpm dlx skills check`, then update this collection's six globally installed Skills:

```bash
pnpm dlx skills update -g product-judgement focal compass flywheel soul signal
```

Rerun the full `skills add` command when an update reports a failure, when a new Skill is added to the repository, when an agent link is missing, or when an installation predates the CLI lock record. Use `pnpm dlx skills list -g` to inspect what is installed.

## Calibrating scores

The [offline calibration guide](tests/README.md#score-calibration) explains how to compare the same cases across tools and model versions using separate device scores. The example ratings are proposed anchors until a human reviewer validates them.

## Contributing

Issues and pull requests are welcome. Keep each skill’s role clear. Signal tests the premise. Focal owns the screen, Compass the journey, Flywheel the outcome and Soul the craft. Product Judgement brings those perspectives together to compare options and decide what to change first.

The installed Skills stay pure Markdown and have no runtime build step. See [the contributor guide](./CONTRIBUTING.md) for maintainer setup, verification, bundle generation, and releases.

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
