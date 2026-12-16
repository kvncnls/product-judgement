---
name: shape
description: "Design or improve a product experience, compare alternatives, advise on a UX decision or audit an existing flow across screens, navigation, value and craft. Use when tradeoffs span multiple areas. For a single question use Signal, Focal, Compass, Flywheel or Soul directly."
license: MIT
argument-hint: "[consult | design | challenge | explore | audit] <product decision or flow>"
---

# Shape

**Design and improve the whole product experience.**

Start with the decision the user is making. A question about an idea, a request for options and an audit of a working product need different outputs. Describe what is known, inferred or missing. Preserve the user's scope and explicit choices.

<!-- BEGIN SHARED: consult -->
**Consult.** For a quick opinion or input to another skill, use only the relevant decision below. Give the recommendation, evidence or assumption, the main tradeoff and a check that could change your mind. Skip standalone templates, scores, calibration examples and further routing. A requested formal audit keeps its own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

**Formal audits.** Use the device and evidence rules in [the audit guide](reference/audit.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

## Route by intent

- **Consult** for a quick opinion, a tradeoff, or advice to another skill. Read the relevant sibling entrypoint if available. Return one concise recommendation to the caller. No interview, formal scorecard or implementation unless requested.
- **Challenge** only for an explicit interview or request to be grilled. Use [Signal](../signal/SKILL.md) and its interview guide, one question per turn. If unavailable, ask about the most consequential missing evidence, wait for the answer, and close with the remaining risk and smallest test. Never imply that a missing skill was run.
- **Design** for a new experience or proposed change. **Explore** when the user wants alternatives or a novel interaction needs comparison. Follow [Design and exploration](reference/design.md). Give one proposal or comparison, without scoring ideas. A request for code still belongs to the host implementation workflow.
- **Audit** for a holistic review, prioritization or critique of an existing experience spanning several areas, including a single complex flow. Follow [the audit contract](reference/audit.md). A single-area review goes straight to its owner. When invoked on an existing product without a requested mode, default to review. When only an idea is available, use Signal to assess its premise. If neither is available, ask for the decision and user goal.

## Who owns the decision?

| Question | Consult |
| --- | --- |
| What warrants a change, who would switch, and what could disprove it? | [Signal](../signal/SKILL.md) |
| Can someone understand the decision, recognize the action and predict the result? | [Focal](../focal/SKILL.md) |
| Can they act, recover and leave with the right context and reasonable effort? | [Compass](../compass/SKILL.md) |
| Does the experience deliver value, earn a commitment and support the intended outcome? | [Flywheel](../flywheel/SKILL.md) |
| Where does craft make a working interaction more useful or distinctive? | [Soul](../soul/SKILL.md) |

Resolve each sibling from the installed collection, its available entrypoint or an included bundle section. Read only what the task needs. For informal work use the available guidance and state material limitations. Keep one owner per problem and avoid recursive routing. In a formal audit only Focal, Compass, Flywheel and Soul supply scores. Follow the audit contract for missing reviewers. Signal is optional and unscored.
