# Full Screen Spec

Use this handoff for a whole screen, an explicit spec request or a change
whose interacting states need a detailed explanation. Apply the
[build decisions](build.md) first. Lead with the design choice and its
effect on the person doing the task. Use the sections below in order,
omitting empty fields. For a worked example of a call log with optional
follow-up and partial success, see [Log a call](build-example.md).

```text
**Goal:** <role and situation, desired outcome, observable success and basis. Distinguish any stated business aim.>
**Screen:** <name>—organized around <one clear intent; no unrelated second outcome>. **Action model:** <one primary | inherent co-equal set | ranked routes | content-led>: <name the action, set, routes, or content field>.
**Register:** <task | hub | exploration | task-overloaded>   ·   **Audience:** <novice | mixed | expert>

## Information
- <section or group> · <how this meets the need, what changes or stays, whose work it saves, unresolved dependencies>
- Moved off: <element> → <where it goes instead>

## Disclosure
- Now: <shown this visit>
- On-demand: <deferred> → behind <perceptible cue>
- Cut: <removed, or unsafe affordance replaced with what>

## Decision
- Controls: <action or family, cue and expected interpretation, active area and affected scope, operation and feedback by relevant input>
- Before acting: <what is promised, the decisive fact and how the user can check it>
- After acting: <the actual outcome and how it is conveyed>
- Stress case: <check the familiar task and any new capability with realistic data, a relevant input and a failure. Can people find the action, predict its scope and verify the result?>

## Hierarchy
- Primary: <the visual entry point—the task action, read-first content, leading hub route/group, or exploration content field; when it is an action, say what makes it read as actionable>
- Secondary: <ranked supporting elements or regions>
- Ambient: <what should recede or lose emphasis and which cues must remain>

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
