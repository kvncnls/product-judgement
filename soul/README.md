# Soul

> **Make the right moments unforgettable.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

Soul helps decide which moments should feel familiar, which deserve extra care and which could become the part of a product someone remembers. Use it for a working product, a first impression on a marketing page, a journey or one interaction. It can surface opportunities even when nothing is broken.

## Discover → Classify → Create

**Discover.** Follow the user's goal from arrival to outcome. Look for awe, discovery, achievement, transformation, recognition and expression. Pay attention to what happens between screens. A person's first useful insight, a long effort finally paying off or a result they want to keep may have no dedicated UI yet.

**Classify.** Choose a target for each moment. Start with frequency per person and how much this outcome matters to them. Then consider effort, anticipation, emotional transition, distinctiveness, shareability and reach. Check stakes, access, repetition and cost. See the [decision matrix and examples](./reference/moments.md).

| Tier | Purpose | In a 25-step style questionnaire |
|---|---|---|
| **Expected** | Respect the user's time. | Keep typing, Back, Next and Review immediate and predictable. |
| **Elevated** | Recognize the user's experience. | Carry a chosen palette into the section marker and final button while keeping the label clear. |
| **Net-New** | Give the person an experience worth remembering. | Once confirmed, the marks gathered on Submit form an inspectable print of the creator's choices. |

The same control can belong to any tier. A sensitive 25-step application may call for a quiet, retrievable receipt. A frequent action can sustain a novel interaction if its utility survives repeated use. Select **zero to three Net-New moments per journey**. An entirely conventional path can be exemplary.

**Create.** For the strongest open opportunities, compare **Refined**, **Unexpected** and **Distinctive** ideas for the same moment. All three can fit one tier. Soul recommends a direction, names the tradeoff, protects the familiar action and gives a check that could change the choice. [Creative guide](./reference/treatments.md) · [Worked examples](./reference/examples.md)

## Use

| Request | Output |
|---|---|
| `/soul consult Should the final Submit button feel different from Next?` | A quick recommendation, basis, tradeoff and check. |
| `/soul search the first-run journey and the next visit` | A [scored review](./reference/review.md) with a path map, strengths, issues, optional opportunities, creative directions and deliberate restraint. |
| `/soul explore how the landing page could demonstrate our product in the first interaction` | An [unscored comparison](./reference/treatments.md#explore-workflow) of ideas, a recommendation and a way to test it. |
| `/soul build the first result after 25 creative choices` | An unscored [Moment Spec](./reference/build.md) with target tier, alternatives, treatment rungs, applicable states and safeguards. |

Share the audience, user goal, journey, promise, actual behavior and constraints you know. A description is enough to start. Recordings, prototypes, code, analytics and research help distinguish observed reactions from design hypotheses.

### What earns points

Search scores **Placement**, **Proportion** and **Character** at **0–4 each**, for **/12** when all three can be evaluated. Readiness, the eight considerations, tier selection and creative directions are unscored. A new idea can be worth trying even when the current experience earns full marks. Missing novelty costs no points.

**3/4 is the minimum for each criterion.** A lower score means poor design in that area. A 4/4 is exemplary. A high total cannot offset a score below 3/4.

Evaluate desktop and mobile separately. Keep evidence strength distinct from quality and severity. An unsupported discipline gets `N/E—insufficient evidence` and a next check. Omit totals, averages, bands and ceilings on incomplete scorecards. A familiar interaction can earn 4/4 when the evidence shows unusually effective judgment. See [scoring rules](./reference/review.md#scoring-rules).

### How Soul works with other skills

Soul can work independently. [Focal](https://github.com/kvncnls/product-judgement/tree/main/focal) clarifies the task and interaction cues. [Compass](https://github.com/kvncnls/product-judgement/tree/main/compass) traces the journey, effort and state. [Flywheel](https://github.com/kvncnls/product-judgement/tree/main/flywheel) identifies real value, wins, returns and successful exits. Soul decides where and how those moments should be experienced. Give people the result privately before considering any optional sharing.

Use [Shape](https://github.com/kvncnls/product-judgement/tree/main/shape) for a cross-scale audit. Soul can design a specific landing-page demonstration or first encounter. Brand strategy, page architecture and production animation are separate work.

## Install and update

See the collection's [installation and update guide](https://github.com/kvncnls/product-judgement#install) for agents, folder installs and generated single-file bundles. The examples above use Claude Code folder commands. The Claude Code plugin uses `/product-judgement:soul`. Other agents can invoke Soul through their skill picker or by name.

## License

[MIT](./LICENSE) © 2026 Kevin Canlas.
