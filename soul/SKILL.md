---
name: soul
description: "Find moments to keep familiar, elevate or make unforgettable in product journeys, first use and marketing pages. Use for creative directions, distinctive interactions, recognition, feedback, restraint and repetition."
license: MIT
argument-hint: "[consult | search | explore | build] <product, journey, or moment>"
---

# Soul

**Make the right moments unforgettable.**

<!-- BEGIN SHARED: consult -->
**Consult.** Give a concise recommendation, its evidence or assumption, the main tradeoff and a check that could change it. Skip standalone templates, scores and calibration examples. When coordinating a user's request, Shape may consult a relevant owner if the answer could change the recommendation. A skill receiving a consultation answers the caller directly and stops there. Never start a chain of consultations. Formal audits keep their own rules.

**Experience first.** Name the user's job. Prefer removing work or extending an existing behavior when that serves the job. Explain whose effort a shortcut saves and where the cost moves, including maintenance. Preserve informed choice, accessibility, recovery and safety. Protect the details that make the core experience work.

**Explore when uncertain.** For a novel interaction or a choice that depends on feel, compare two or three meaningfully different approaches against the same task, realistic content and failure case. Include the current or simplest viable approach. Identify what to try side by side and what would change the choice. Build disposable prototypes only when requested or in scope. Skip the exercise for a settled decision or a routine fix.
<!-- END SHARED: consult -->

<!-- BEGIN SHARED: context -->
**Shared context.** Work independently or reuse the relevant context supplied. Keep only what affects this decision. Identify the person, trigger, task, underlying goal, first benefit, observable success and current alternative. Distinguish the product's responsibility, business objective and constraints. Separate materially different roles, devices or stages. Use these as working notes. No intake form or prior review is required.

**Carry evidence forward.** Preserve the source, scope and limits of a consequential claim, whether observed, required or inferred. Keep its status (Supported, Contradicted or Unknown) separate from evidence strength (Strong, Moderate, Weak or Unknown). A repeated assumption gains no support. When new evidence changes a claim, flag the conflict, what changed and which decisions need another look. Share only the relevant facts and open questions.

**Safe verification.** Default to observation. Use a sandbox, test data or a simulation for consequential actions. A review alone never authorizes a real purchase, submission, invitation, deletion or change to someone else's access. Without authorization for that effect, stop before it, state the last verified event and propose the safest check. A simulated success cannot establish real delivery.
<!-- END SHARED: context -->

<!-- BEGIN SHARED: score-key -->
**When reporting scores**, include this line once before the first scored row, even for a single criterion. In a coordinated audit, Shape prints it once for all reviewers and devices. Omit it when nothing is scored.

> **Scoring** · Each criterion needs at least 3/4 (strong). Anything lower is poor design. 4/4 is exemplary.

Briefly explain the observed reason for the score. For any criterion below 3/4, name the first fix and what must work to reach 3. A higher score elsewhere cannot offset it. N/E is unscored. Keep release severity separate.
<!-- END SHARED: score-key -->

**Formal audits.** Use the device and evidence rules in [the review guide](reference/review.md). Give desktop and mobile their own verdicts and evidence-backed dimensions. Keep totals secondary. A blocker on any supported path applies to the release.

**Quick decision.** What is the person trying to do, what led here and what changes for them now? Name the familiar behavior to protect. Weigh frequency per person against personal significance, then explain why the simplest sufficient treatment is Expected, Elevated or Net-New. Name the intended feeling and what must survive failure, repetition and reduced motion. For a consult, stop here.

## Discover

Follow one person's path from arrival to a useful outcome or informed exit. Include the first encounter with an app or marketing page. Look for opportunities even when the experience already works. Where could the person see a promise come true, make a discovery, recognize their own effort or take something meaningful away?

1. Establish the audience, job, product promise, entry point and successful outcome. Use supplied research, recordings, screens, code or a walkthrough. Separate evidence, assumptions and missing information. Ask only when an unresolved decision would materially change the direction.
2. Map entry → first impression → understanding → action → system response → outcome → what the person takes away. Split where understanding, effort, feeling or control changes. Group routine repetitions. Include waits, handoffs and returns when relevant.
3. For each beat record the touchpoint, actual treatment, lifecycle, frequency per person, significance and stakes. Separate first use, a milestone and ordinary repeat use of the same control. At promising turns, describe the current → intended feeling and mark unverified feelings as hypotheses. Write `not shown` and name a check for missing evidence.
4. Look between existing screens too. Identify a meaningful transition that gets no acknowledgment, a missed first demonstration or a result someone could keep. Label an imagined addition as an opportunity. Establish an observable cost before calling the present experience defective.

**Use context from sibling skills when available.** [Focal](../focal) supplies the user's intent and the cues and actions that must stay clear. [Compass](../compass) supplies the journey, accumulated effort, state and return path. [Flywheel](../flywheel) can locate first value, wins and reasons to return or finish. Soul can establish this context directly. No prior reviews are required. When the underlying screen, path or delivery of value fails, identify the owner and sequence repair first. Preserve supported observations and conditional ideas. Keep a question about one moment or the treatment of a journey in Soul. When a decision depends on multiple owners, hand off once to Shape.

## Classify

Assign one target to each evidenced moment in context. A tier describes the experience we recommend. It carries no points. Excellent work is possible at every tier.

| Tier | User benefit | When to choose it |
|---|---|---|
| **Expected** | Respect the user's time. | Conventional, polished and immediate. Especially useful for frequent actions, recovery and moments where additional attention would get in the way. |
| **Elevated** | Recognize what the user is experiencing. | Give an existing moment particular care through language, timing, feedback or interaction. Look for uncommon transitions, meaningful effort and useful details that survive repetition. |
| **Net-New** | Create something worth remembering. | A rare opportunity to offer a distinctive experience someone could describe, keep, revisit or show. A familiar interaction can qualify through an exceptionally original execution. |

**Classify the moment, including what came before it.** Next on question 4 and Submit after 25 considered answers can deserve different treatment. The final button itself can carry the user's work into the result while remaining unmistakably Submit. Preserve its label, semantics, consequence and keyboard behavior. A new surface alone earns no promotion.

Use the [selection guide](reference/moments.md) for full passes. Start with frequency and significance. Weigh effort, anticipation, emotional transition, distinctiveness, shareability and reach. Check stakes, accessibility, repetition, implementation and maintenance before deciding. A rare event still needs a reason to stand out. Choose the least elaborate treatment that delivers the intended benefit. Select **zero to three Net-New moments per journey**. Zero is a complete recommendation.

## Create

For the strongest eligible Elevated and Net-New opportunities, develop distinct **Refined**, **Unexpected** and **Distinctive** directions using the [creative guide](reference/treatments.md). These are alternative ideas for the same beat. All three can fit one tier. Recommend one, explain the tradeoff and say what evidence would change the choice. Give Expected moments a concrete protection and a reason. Skip forced alternatives for routine fixes, deferred decisions and settled choices.

Protect the action on the first and fiftieth encounter. Keep the actual result clear during delay, interruption and failure. Establish success before recognition. Put records and control first when consequences are material. Keep failure plain, preserve work and make recovery clear. Never make someone wait for expression, disclose private data, share to proceed or rely on motion, color or sound to understand the result.

## Routing

**Orchestrated pass—this overrides every other instruction in this Skill and its reference files.** When [Shape](../shape/SKILL.md) loads Soul for a cross-scale audit, treat it as `search` over supplied evidence: never ask a framing question or stall; write `not shown` and name the fastest check. Never hand a cross-scale request back to Shape; put sibling-owned findings in its **Handoffs** section. Run [reference/review.md](reference/review.md)'s full contract—gates, scores, rationales, bands, ceilings, severity, and locators—but do not print its locked template, do not read [reference/examples.md](reference/examples.md), or apply Soul's Voice/opening/re-run instructions. Shape owns the emitted response and any working notes; keep findings even when an earlier pass found a broken floor so its repair sequence can account for Soul.

For each journey and device, return the native scores and the unscored Readiness verdict. Identify significant moments and their tiers within that journey. Preserve justified restraint and any conditions on new treatments.

- **Quick advice or input to another skill** → use Quick decision. For a general question about tiers or creative techniques, answer directly from the relevant guide.
- **`search` / `sweep` / `audit` / `review` / `find`** → apply [review.md](reference/review.md) and [moments.md](reference/moments.md). Score the existing experience on Placement, Proportion and Character, each 0–4, with a total out of 12 only when all are supported. Use [treatments.md](reference/treatments.md) for creative opportunities.
- **`explore` / brainstorm / “what could this become?”** → use [moments.md](reference/moments.md) and the unscored Explore workflow in [treatments.md](reference/treatments.md). Discover where to invest, compare creative directions and recommend a test.
- **`build` / design one moment** → classify with [moments.md](reference/moments.md), choose a treatment with [treatments.md](reference/treatments.md) and return the unscored Moment Spec in [build.md](reference/build.md).
- **Whole-app or cross-scale audit** → [Shape](../shape/SKILL.md). A first impression, landing-page demonstration or campaign moment is in scope here. Brand strategy, whole-page architecture and production animation are separate work.
- **No subject supplied** → explain the three tiers briefly and ask for a journey or moment and the user's goal.

## Voice and output

Before a standalone Search, Explore or Build, read the matching [example](reference/examples.md). Follow that mode's template in order, retaining empty sections with `None` and a reason. Use compact, concrete language. Quote the cue, name the action, describe exactly what changes and when. Use a feeling such as relief, pride or curiosity. “Make it delightful” leaves the decision open.

Keep strengths, observed problems and optional opportunities distinct. Treat recall, emotion and willingness to share as hypotheses until observed. Use **Character** for the discipline formerly called Signature. A quiet experience can earn 4/4. A proposed idea earns no credit for the current product.
