# Focal Build—the Screen Spec

Use this reference when the request is to build, design, or restructure one
functional screen. The output is a proposal, not a score. Read
[SKILL.md](../SKILL.md) first for the intent test, register tree, action
models, and decision procedures. Read [patterns.md](patterns.md) only when a
technique or anti-pattern is relevant. Before a direct build, calibrate from
[examples.md](examples.md); an orchestrated Shape pass skips that
calibration read.

## The five moves

Write the answers in the Screen Spec below, in order.

1. **Name the intent and action model.** Start with the Goal line. State who
   needs what outcome, when, and how they will know they succeeded. If a
   business objective is supplied, show how it relates to user success and
   where the two could diverge. State the screen's part in the job. Flag
   assumptions that change the design and give the quickest check. Classify
   the register and name the corresponding action model.
2. **Architect the information.** Derive the facts and capabilities each
   meaningful section needs, including ways to handle a consequential
   exception. Map each need to an existing or proposed action or automatic
   behavior. Flag any unconfirmed dependency and how to verify it. Respect
   the role's permissions. Leave out speculative features and redundant
   controls. Check what purpose each offered action serves. Group related
   items and label them in the user’s words. Infer recognizable input before
   asking for classification. Keep decision-critical context beside the
   action. Move an independent outcome to a focused screen or make the
   current screen an explicit hub.
3. **Triage disclosure.** Minimize decisions without withholding evidence.
   Judge the local decision load in context of audience, familiarity, stakes,
   device, frequency, and grouping. Sort every relevant element into Now,
   On-demand, or Never. Give each deferred item a cue visible in the default
   state; never defer a price, required field, material consequence, permission
   or risk, required control, or evidence needed for informed choice.
4. **Rank what stays.** Name the visual entry point and the intended attention
   order. Use space and weight before size and color. Exact spacing, type-size
   ratios, and mobile placement are contextual starting points: follow the
   product’s design system and verify against content, viewport, input method,
   reachability, and task frequency. When the dominant element is an action,
   name its control signifier. For each relevant control family, including
   secondary actions, pair a consistent cue with the intended interpretation
   and a way to test it. Specify the active area and which object, selection
   or account the action changes. Show scope before commitment and confirm
   the actual effect afterward. Use a summary, comparison or preview where
   helpful. Give gestures and draggable, resizable or scrollable areas a
   discoverable route to the same result.
5. **Map applicable states and run the gates.** Enumerate the states this
   screen can actually enter. Include success/completion, partial data or
   failure, permission denial, and interruption/recovery when the screen has
   those modes. When a role or state changes the job, show what now leads,
   which actions or targets change, how constraints are explained and what
   remains recoverable. Describe just the differences. Specify how someone
   knows the action succeeded or failed. Mark an impossible mode
   `N/A—<reason>` only when that reason matters.

For the interactions that matter, specify operation by supported inputs
(keyboard, pointer, touch or assistive technology). Include relevant
accessible names, roles, relationships, states and values. Make focus,
selection and disabled states discernible without color alone. For dynamic
changes, specify focus placement and return, linked errors and status
announcements. For adjacent or destructive targets, specify how to avoid
accidental activation, cancel or recover. Keep this guidance in Decision
or States. Predictions and proposed behavior still need verification.

## Screen Spec

Every direct build returns this structure, in this order. Repeat labeled
bullets when the screen needs more than one item. Leave a labeled bullet as
`None.` when it has no entries.

```text
**Goal:** <role and situation, desired outcome, observable success and basis. Distinguish any stated business aim.>
**Screen:** <name>—organized around <one clear intent; no unrelated second outcome>. **Action model:** <one primary | inherent co-equal set | ranked routes | content-led>: <name the action, set, routes, or content field>.
**Register:** <task | hub | exploration | task-overloaded>   ·   **Audience:** <novice | mixed | expert>

## Information
- <section or group> · <local goal, required facts and capabilities, how each need is met or what remains unresolved>
- Moved off: <element> → <where it goes instead>

## Disclosure
- Now: <shown this visit>
- On-demand: <deferred> → behind <perceptible cue>
- Cut: <removed, or unsafe affordance replaced with what>

## Decision
- Controls: <action or family, cue and expected interpretation, active area and affected scope, operation and feedback by relevant input>
- Before acting: <what is promised, the decisive fact and how the user can check it>
- After acting: <the actual outcome and how it is conveyed>
- Stress case: <use representative data and a failure from the brief. How would you check discovery, predicted scope and actual outcome with a relevant input?>

## Hierarchy
- Primary: <the visual entry point—the task action, read-first content, leading hub route/group, or exploration content field; when it is an action, say what makes it read as actionable>
- Secondary: <ranked supporting elements or regions; `None` is valid>
- Ambient: <the muted rest>

## States
- <applicable state or role>: <immediate job, leading action and cue, status, retained work and recovery as applicable>
- Scope note: <why the listed variants apply; name any material impossible mode as `N/A—<reason>`>

## Gates
- [ ] The screen serves the stated user outcome and has one clear purpose
- [ ] Action model matches the register; any co-equal actions are inherent to the same intent
- [ ] Grouped + labeled; no orphans; no memory bridge
- [ ] Decision load fits the audience and stakes; nothing essential deferred
- [ ] One element or region is materially heaviest and expresses the action model; any primary action reads as actionable
- [ ] Required actions have a usable route. Cues, accessible semantics, scope and feedback agree for supported inputs
- [ ] Every applicable state is specified, including success, partial, permission, and recovery modes when relevant; irrelevant modes have a reason
```

The gates are unscored checks of the proposal. Mark `[x]` only when the spec
actually satisfies a gate; leave `[ ]` with a short reason otherwise. Use
`N/A—<reason>` when a gate does not apply; that is not a failed check. Gate 5
describes intended hierarchy; the squint test itself requires a render and
belongs in a later review. A state that is unknown at build time gets a
constraint or evidence check, not an invented implementation detail.
