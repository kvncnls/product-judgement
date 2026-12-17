# Product Judgement

Product Judgement helps you decide what to build, review an existing experience and choose what to improve first. Use any of the six skills independently. Each folder works with no runtime build step.

**Have a design?** Select a frame or open the project and ask `Review this design $shape`. Shape starts with what a person can see, then checks what the code does when it’s available. You can start without a brief.

**Still deciding whether to build it?** Use Signal to weigh the evidence, compare alternatives and choose the smallest useful next step.

[Quick install](#quick-install) · [What each skill returns](#what-each-skill-returns) · [How to use](#how-to-use) · [Scoring and evidence](#shared-audit-contract)

## Skills

| Skill | What it does | When to use it |
| --- | --- | --- |
| [**Signal**](./signal) | Tests the case for investing against what people do today. | Should we build this, run a smaller test or spend the time elsewhere? |
| [**Shape**](./shape) | Reviews the design, traces the matching code and recommends what to change first. | How well does this experience work? Which design should we try? |
| [**Focal**](./focal) | Checks whether people can see what matters, recognize an action and predict its effect. | Does this button do what its label promises? |
| [**Compass**](./compass) | Follows the path from the starting point to the outcome, including wrong turns and recovery. | Can someone finish, check the result or safely pick up where they left off? |
| [**Flywheel**](./flywheel) | Checks what people gain, how soon they get it and whether another visit is useful. | Can visitors tell if this is for them? What would bring them back? |
| [**Soul**](./soul) | Identifies moments that deserve special attention and where familiar feedback works best. | Will this detail help on the first visit and the fiftieth? |

**What counts as a good experience?**

A holistic audit considers **Focal → Compass → Flywheel → Soul** in that order. Shape assesses the areas that apply, reports the findings separately for each device and ranks fixes by their consequences. **Signal and Shape are unscored.** Focal, Compass and Soul each score up to **12**. Flywheel scores up to **16**, or **4** for one targeted play. There’s no combined product score.

**Aim for 3/4 (Strong) on every criterion.** On the 0–4 scale, a review earns **Solid** or better with an average of at least 2.5 and no score below 2. Fix critical (P0) and major (P1) issues before release, regardless of the total.

<details>
<summary>See the criteria and compare two scores of 9/12</summary>

- **Focal** scores information architecture, progressive disclosure and visual hierarchy. Can people find what matters and tell what to do next?
- **Compass** scores orientation, path economy and continuity. Do people know where they are, avoid unnecessary steps and keep their place?
- **Flywheel** scores trust, activation, value realization and relationship. Can people get started, recognize the benefit and return or finish when it makes sense?
- **Soul** scores placement, proportion and character. Do distinctive details appear at the right moments and feel appropriate even after repeated use?

Two screens can both earn **9/12** from Focal. With **3 + 3 + 3**, every criterion is Strong and the overall rating is **Solid**. With **4 + 4 + 1**, the weak criterion limits the rating to **Significant rework**.

Each score needs supporting evidence. If a required criterion can't be evaluated, the review marks it **N/E** and omits the total. See the [full scoring rules](#shared-audit-contract).

</details>

## Quick install

For all six skills from this checkout, run `./scripts/install.sh`. For the default branch, select the skills by name with the [Skills CLI](https://skills.sh/docs/cli). Use pnpm 11 or newer with `minimumReleaseAge` at 1,440 minutes or higher.

```sh
pnpm dlx skills@1.10.0 add kvncnls/product-judgement --skill signal shape focal compass flywheel soul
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

**Upgrading from an earlier release?** Product Judgement remains the collection and plugin name. Reinstall [Signal](./signal) and [Shape](./shape) from the updated source. In Claude Code, use `/signal` and `/shape` for folder installs or `/product-judgement:signal` and `/product-judgement:shape` for the plugin. Check older copies for local edits before retiring them.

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

Then ask for an audit: `audit this dashboard with Focal`, or `audit this app with Shape`.

Using Claude Desktop, Claude.ai, ChatGPT, or another agent? See [Install](#install) for uploads, single-file bundles, project-scoped setups, and the script that covers everything else.

## Why this collection exists

Suppose a game directory has a **Play now** button that opens a details page. A visitor wants to find a game they can play with a friend. The team is considering personalized recommendations.

- **Signal** compares that investment with a simpler alternative, such as showing which games support inviting friends. The decision depends on whether the problem is finding a game or judging fit.
- **Shape** starts at the card and traces the click. **Focal** owns the misleading label. If returning from the details page also clears the visitor’s filters, **Compass** owns that separate problem.
- **Flywheel** checks whether the visitor learned enough to choose. An outbound click alone cannot establish that both friends started playing. **Soul** checks whether details such as save feedback help without interrupting the next choice.

Shape can recommend fixing the label now while leaving the investment decision open. It gives each cause one owner, preserves consequences supported by evidence and drops recommendations that no longer apply.

## Scope

Bring the task, constraints and any evidence you have. The skills distinguish observations from assumptions and suggest how to verify uncertain claims. A score alone cannot establish demand, accessibility compliance or conversion lift.

- **Focal** checks the purpose of each section and compares **affordances** (what people can do) with **signifiers** (the cues that tell them how). A button labeled “Play now” promises to start a game. If it opens a description, “View details” sets the right expectation.
- **Compass** checks where people are, how much effort the journey takes and what carries over between steps. Reapplying a filter wastes effort. A confirmation before permanently deleting a saved list adds useful friction by giving someone a chance to catch a mistake.
- **Flywheel** checks whether people can trust the experience, reach their goal and recognize the result. For a directory, a successful handoff to a game can be the goal.
- **Soul** helps you decide where to invest in craft. Use Explore to compare creative directions for the same moment and check what remains useful on repeat visits.

## What each Skill returns

Use **Consult** for a short recommendation. Each of the four UX reviewers also supports **Build** for a proposal with unscored checks and **Audit** for an evidence-based review. Signal stays unscored throughout.

| Skill | Build output | Audit-style output | Local conclusion |
|---|---|---|---|
| [**Signal**](./signal) | Decision brief or opt-in interview | Unscored assumptions and next test | What deserves investment? |
| [**Shape**](./shape) | Integrated proposal in Design or comparison in Explore | **Holistic audit** with a decision summary, applicable native scorecards, shared coverage, one owner per issue and prioritized changes with Screen · Flow · State · Lifecycle locators | What can proceed and what should be improved first? |
| [**Focal**](./focal) | **Screen Spec** with section goals, information, disclosure, control cues, feedback, hierarchy, states and unscored checks | **Screen review** with a rationale for Information Architecture, Progressive Disclosure and Visual Hierarchy. Total `/12` when all three are supported. Standalone reviews group control findings and verification steps alongside prioritized fixes. | Does the screen satisfy **One Screen, One Clear Intent**? |
| [**Compass**](./compass) | **Flow Spec**—finite outcome or open-ended anchor, steps, cuts, orientation, continuity, and gates | **Flow review**—three-discipline `/12` scorecard with per-discipline rationales, issues, up to three top moves, and structural/executional next steps, all located by Screen · Flow · State · Lifecycle | Is the user **Never Lost**? |
| [**Flywheel**](./flywheel) | **Stage Spec**—first value, cadence, success outcome, applicable states, asks and exits | **Diagnosis**—a full four-play scan with `/16` only when every play is evaluable, or one targeted `/4` stage review. It identifies the earliest supported loss separately from the most important repair. | Where does progress toward the intended outcome break down, if an evidenced leak exists? |
| [**Soul**](./soul) | **Moment Spec** with feeling, frequency, significance, tier, creative alternatives, applicable states and safeguards. **Explore** compares ideas and recommends one. | **Journey review** with unscored Readiness, three disciplines scored out of 12 in total, a path map, deliberate restraint, Elevated opportunities and up to three ranked Net-New moments, located by Screen · Flow · State · Lifecycle | Where should the experience stay familiar, recognize effort or create something worth remembering? |

For Flywheel, a **leak** is an evidenced loss of progress toward the intended outcome: people may leave before reaching value, fail to recognize value, or stop returning when recurring use serves their goal. Judge this against the product's cadence. A finite or infrequent service can succeed through safe completion, handoff, and exit; lack of return alone is not a leak.

## Shared audit contract

### How the skills work together

Use a specialist for a focused question. Shape brings in other reviewers only when they can change the decision or protect the user’s outcome. It checks prior research against the current audience, task and version. If a product assumption still matters, Shape can consult Signal for that question. It asks you only for a missing fact that would prevent useful advice.

The reviewers share the user’s goal, current alternative, first benefit, observable success and constraints. They preserve the source and limits of each claim. Repeating a hypothesis adds no evidence. A single fix can improve several aspects of the experience. Each score still needs its own supporting evidence.

Shape separates three decisions. Is the opportunity worth pursuing? Is the experience ready for the intended use? What can proceed now? A working prototype might justify a pilot while demand for a production rollout remains uncertain.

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

Keep the desktop gain and repair the mobile regression. The next mobile check is completion with the keyboard open. A gap between devices alone cannot establish change over time. Compare matching tasks, cohorts, versions of the rubric and evidence conditions within each device. Measure actual conversion separately.

Build outputs are proposals, so their gates remain unscored. Mark a gate pass, fail, or N/A with a reason; identify the states that apply to the proposed interaction. Audit-style outputs evaluate something that already exists, so every evaluated local dimension receives an integer score from `0–4`:

| Score | Canonical label | Shared meaning |
|---:|---|---|
| **0** | **Broken or harmful** | The dimension fails outright, blocks its core outcome, actively inverts the intended behavior, or creates material harm. |
| **1** | **Major failure** | The outcome may remain technically possible, but the dimension is seriously compromised, unreliable, or largely absent. Substantial correction is required. |
| **2** | **Partial or inconsistent** | The basic function exists, with a material weakness, missing decision, or inconsistency that prevents dependable quality. |
| **3** | **Strong** | Deliberate, dependable, context-appropriate professional work with only minor gaps. This is the normal target for good execution. |
| **4** | **Exemplary—above and beyond** | Fully realized and unusually effective for the relevant context, including realistic states and constraints. This is intentionally uncommon, not the normal target. |

These are ordinal quality levels, not percentages or school grades. A `3/4` is the intended bar for strong product work; it does **not** mean 75%. Scoring every dimension Strong produces `9/12` for Focal, Compass, or Soul, or `12/16` for a full Flywheel diagnosis. Those totals alone do not establish that profile: `4 + 4 + 1` also produces `9/12`, while exposing a major failure. Read the component scores and apply the weakest-dimension ceiling below. A `4/4` recognizes a specific, unusually effective quality supported by the evidence; meeting ordinary requirements does not automatically earn it.

Do not optimize every audit toward a perfect total. Eliminate `0`s and `1`s, improve consequential `2`s, establish `3` as the dependable baseline, then pursue selected `4`s only where deeper investment supports the product's goals or creates meaningful differentiation. Scores describe the quality profile; they do not decide release readiness by themselves. A P0 or explicit blocker still requires action regardless of the total.

When all required dimensions are evaluable, the scorecard keeps each foundational Skill's native total—`/12` for Focal, Compass, and Soul, and `/16` for a complete Flywheel diagnosis—and displays `total ÷ required dimensions` as a normalized `/4` average rounded to one decimal place. A targeted Flywheel stage review reports one `/4` score and marks the other plays `N/E—outside targeted scope`; a full diagnosis marks a play whose rubric is unsupported `N/E—insufficient evidence`. Neither case invents a `/16` total. Shape preserves native totals and does not average them into a misleading collection-wide score.

| Common band | Average | `/12` total | `/16` total |
|---|---:|---:|---:|
| **Broken** | `≤ 1.5` | `0–4` | `0–6` |
| **Significant rework** | `> 1.5` and `< 2.5` | `5–7` | `7–9` |
| **Solid** | `≥ 2.5` and `< 3.5` | `8–10` | `10–13` |
| **Excellent** | `≥ 3.5` | `11–12` | `14–16` |

For complete scorecards, the weakest dimension then caps the overall quality band: a lowest score of `0` caps it at **Broken**, `1` at **Significant rework**, `2` at **Solid**, and `3–4` adds no ceiling. A consequential comprehension failure also caps Focal at Solid. For example, a total of 8/12 from (4, 4, 0) is Broken, (4, 3, 1) requires Significant rework and (3, 3, 2) is Solid. Calculate bands before rounding the displayed average.

`N/E` means **not evaluated**, not zero. Use `Outside scope` for an unrelated area and `N/E—insufficient evidence` for an applicable judgment the evidence cannot support. A missing variant does not automatically invalidate a dimension. Targeted Flywheel reviews may mark other plays `N/E—outside targeted scope`. For an applicable review, a scale whose Skill is not installed alongside Shape uses `N/E—Skill not installed`. When a required dimension is unevaluable, report supported findings and the evidence check. Omit the native total, average, common band and weakest-dimension ceiling for that assessment. Keep unknown behavior in validation.

### Scores must explain themselves

A score without an explanation is invalid. Every scorecard row must show the chain **evidence → consequence → rubric anchor → next-point change**:

- **Evidence**—what was observed, inferred, tested, walked, or measured, anchored to the relevant surface or transition, app state, and lifecycle moment.
- **Consequence**—what that condition costs the user or product in the Skill's terms.
- **Rubric anchor**—why the evidence earns this integer. A `2` says what works and names the material weakness; a `3` names a supported remaining gap or says `None justified by the evidence`; a `4` identifies what makes the dimension unusually effective.
- **Next-point change**—the smallest supported improvement or evidence check needed to establish the next score. A strong `3` may say `None justified by the evidence`; do not invent a flaw or extra work to pursue `4`. A `4` says `None—already exemplary.`

Do not award credit for behavior the artifact does not expose, and do not turn an unseen state into a failure without a rubric basis. Mark it `not shown` in Coverage/Basis and name the validating check. The total is the exact sum of the justified component scores; never derive component scores from the total.

`Focal 7/12` is therefore incomplete. A valid result must show something like: `Information Architecture 2/4`—the screen groups the core content but leaves two independent jobs resident, so the user still sorts competing outcomes; split or demote one job to reach 3. `Progressive Disclosure 2/4`—the primary facts are visible but secondary history loads at full depth; cap the default and defer the rest to reach 3. `Visual Hierarchy 3/4`—the rendered screen gives the primary action clear emphasis and keeps supporting content legible, so the next action is easy to identify; this is dependable hierarchy, with no unusually effective quality evidenced to justify 4; next-point change: `None justified by the evidence`. Then report **7/12 · 2.3/4 · Significant rework**.

Six concepts remain separate in every audit.

- **Evidence strength** describes how directly the source supports the specific claim. Weak or missing support for an essential criterion calls for a check before assigning points.

- **Dimension score**—quality within one Skill-specific discipline, play, or gate.
- **Overall quality band**—the lower of the average-derived band and weakest-dimension ceiling.
- **Issue severity**—P0 Critical, P1 Major, P2 Moderate, or P3 Minor, assigned from consequence, reach, and recoverability.
- **Blocker**—an explicit release-critical condition; every P0 is a blocker, but a blocker does not automatically rewrite a score to `0`, and a score of `0` does not automatically imply P0.
- **Local verdict**—the Skill's own north-star conclusion, evaluated independently from the common band.

### Issue severity

| Priority | Meaning |
|----------|---------|
| **P0 — Critical** | Blocks the core outcome; traps the user; destroys work or state; causes or risks material harm; hides material cost, consequence, permission, or risk; removes informed choice; or uses coercive manipulation. Fix before release. |
| **P1 — Major** | Materially damages comprehension, completion, orientation, trust, value realization, or return for a meaningful share of users. Fix before release. |
| **P2 — Moderate** | Creates real friction, confusion, dilution, or missed value with a viable recovery, workaround, or limited scope. Fix in the next planned pass. |
| **P3 — Minor** | Low-impact craft, consistency, or polish. Fix when time permits. |

Assign severity from consequence, reach, and recoverability. A methodology rule violation is not automatically P0.

Every audit declares **Coverage** with a four-part implementation locator: **Screen** (the exact UI surface), **Flow** (the named journey or transition, or `screen-local`), **State** (the exact rendered or system condition), and **Lifecycle** (the exact user/product moment). Every issue, top move, Next item, handoff, and Shape priority change carries the same four fields, so the reader can open the right place and reproduce how and when the condition occurs. Here, lifecycle means the user's journey or relationship with the product (first run, pre-value activation, recurring use, interruption/resume, re-entry, lapse), not a software release phase. Never use only `the dashboard` or `onboarding`; if a field is not evidenced, write `not shown` and name the validating check instead of inventing behavior.

Every audit also states its evidence **Basis** and the fastest test, behavior, or metric that would confirm its most consequential uncertain claim.

## How to use

Ask for a quick opinion for one decision, a design proposal for a change, or an audit for a review with scores. To compare alternatives, ask to explore them against the same task. Consultations, proposals and comparisons are unscored.

The slash-command examples below use **Claude Code folder installs**. With the Claude Code plugin, prefix the Skill name with `product-judgement:`, for example `/product-judgement:focal` or `/product-judgement:shape`. In other agents, ask for the Skill by name or use the agent's own picker or invocation syntax.

### Before there is a design

```text
/signal Should we personalize game recommendations? What could we test first?
/signal Interview me one question at a time about how visitors choose a game.
/shape Explore a filter, a curated list and a guided picker for finding a game to play with a friend.
/shape Design a flow that lets people skip the picker and browse immediately.
/shape Give me a quick opinion on whether to ask for player count before showing results.
```

### From Figma or Paper

Select the relevant view. If you have the other screens, branches or recovery states, include them for a journey review. With a static frame, the reviewer can explain the visible cues and identify what to test.

```text
/focal Audit the game cards. Can visitors spot multiplayer games and tell what each button does?
/compass Review this path from filtered results to a game page and back. Where could I lose my place?
/flywheel What evidence would tell us if people leave to play a game or give up looking?
/soul Compare the first save and the tenth. Which feedback should stay each time?
```

A frame can show a button's label and selected state. Use a working version to check activation, persistence, timing and recovery. Supply loading, empty, error, success and permission states when relevant. The audit marks missing evidence as `not shown`.

### From the codebase (recommended)

Open the project or point to the relevant route. Shape checks the visible design, follows the matching implementation to its last verifiable effect, then checks project notes and earlier briefs. A quick question can go straight to the relevant specialist.

```text
/focal Check whether “Play now” starts a game or opens another page.
/compass Check Back navigation after opening a game from filtered results.
/flywheel Which events show an outbound click? Can we verify that anyone started a game?
/soul Review the feedback after a game is saved, including repeat saves and reduced motion.
```

For a review across the whole experience, give Shape the task and the devices in scope.

```text
/shape Audit finding a multiplayer game, checking its details and starting it. Compare desktop and mobile.
/shape Revisit our pilot. Which changes helped people choose a game, and what evidence would justify a rollout?
```

Shape distinguishes `Outside scope` from missing evidence and an unavailable reviewer. On a page that answers a product question, Flywheel can assess the answer and Soul the first impression. A working calculator brings Focal into scope. Compass applies where there is a route to follow. A missing applicable reviewer gets `N/E—Skill not installed` and makes the combined recommendation provisional. With fewer than two applicable reviewers available for a cross-area request, Shape offers the available focused review.

Share the context that could change the recommendation. A product brief, support requests, usability observations, analytics or a technical constraint can explain why a design works the way it does. The skills flag assumptions when evidence is missing.

## Install

Each Skill is a folder with a `SKILL.md` at its root, which is the shape Claude Code, Cursor, Codex, and Gemini CLI all read. Pick the row that matches where you work.

| Environment | How it installs | Invocation |
|---|---|---|
| Any agent below, in one command | `npx product-judgement` | Ask for the Skill by name |
| Claude Code | Plugin, from this repository | Ask for the Skill by name; Claude Code also supports `/product-judgement:shape`, `/product-judgement:focal`, etc. |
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

The default install creates links from `~/.cursor/skills/` to the cloned repository, so pulling the repository updates the installed Skills. Add `--copy` for standalone copies, or use `--scope project` to install into `.cursor/skills/` for one project. Restart Cursor after installation, then ask for Signal, Shape, Focal, Compass, Flywheel, or Soul by name.

In Claude Code, plugin Skills use namespaced commands such as `/product-judgement:shape` and `/product-judgement:focal`. Folder installs use bare Skill names such as `/shape` and `/focal`. Other agents expose their own picker or invocation syntax; asking for Focal by name also makes the intended lens clear. Use [the install script](#any-other-agent-or-a-project-scoped-install) for folder installs.

Update or remove an installed plugin with its own tooling:

```bash
claude plugin update product-judgement
codex plugin marketplace upgrade product-judgement
```

For a Cursor folder install, run `git pull` in the cloned repository. Linked installs update immediately; rerun `./scripts/install.sh --agent cursor --copy` when using standalone copies.

### Claude Desktop and Claude.ai

Claude.ai takes a Skill as a `.zip` whose root is the Skill folder. Follow the [upload package instructions](./CONTRIBUTING.md#building-upload-packages) to build verified ZIPs from this checkout.

The published `v1.0.0` ZIPs predate the frontmatter compatibility fix. Do not use those archives for uploads. A newer release must pass the archive checks before replacing this source-build recommendation.

Enable **Code execution and file creation** in Settings → Capabilities, then upload the `.zip` under Settings → Capabilities → Skills. Repeat for each Skill you want. Install Shape and all four UX reviewers for full audit coverage. Add Signal for discovery.

### ChatGPT, custom GPTs, and other single-file environments

Some tools accept only one Markdown file. [`bundles/all.md`](./bundles/all.md) is the whole collection—all six Skills, generated from the same sources—in one file, which is what a holistic audit needs:

```bash
cp bundles/all.md ~/Desktop/product-judgement.md
```

Upload it as a ChatGPT Project or custom GPT knowledge file, or attach it to a Claude Project. For the coordinating Skill, upload [`bundles/shape.md`](./bundles/shape.md); for a foundational Skill, use its own bundle, such as `bundles/focal.md`, and ask for that Skill when needed. Prefer native Skill installation when supported so references load only for the selected mode. Avoid appending a full bundle to `AGENTS.md` or another always-loaded rules file: doing so loads the methodology on unrelated requests and removes progressive disclosure.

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
pnpm dlx skills update -g shape focal compass flywheel soul signal
```

Rerun the full `skills add` command when an update reports a failure, when a new Skill is added to the repository, when an agent link is missing, or when an installation predates the CLI lock record. Use `pnpm dlx skills list -g` to inspect what is installed.

## Calibrating scores

The [offline calibration guide](tests/README.md#score-calibration) explains how to compare the same cases across tools and model versions using separate device scores. The example ratings are proposed anchors until a human reviewer validates them.

## Contributing

Issues and pull requests are welcome. Keep each skill’s role clear. Signal tests the premise. Focal owns the screen, Compass the journey, Flywheel the outcome and Soul the craft. Shape brings those perspectives together to compare options and decide what to change first.

The installed Skills stay pure Markdown and have no runtime build step. See [the contributor guide](./CONTRIBUTING.md) for maintainer setup, verification, bundle generation, and releases.

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
