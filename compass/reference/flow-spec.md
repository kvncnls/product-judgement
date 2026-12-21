# Full Flow Spec

Use this handoff for a whole journey, an explicit spec request or a change
whose interacting routes need a detailed explanation. Apply the
[build decisions](build.md) first. Lead with the design choice and its
effect on the person making the journey. Use the sections below in order,
omitting empty fields.

Number the screens in a linear flow. For a finite task list, show a
representative hub → task → hub loop in the person's chosen order, then
review and submit. See the [license renewal example](build-example.md) for
task order and safe return. For exploration, show a representative loop
from entry through discovery and detail to home.

Check the proposal without scoring. Mark a gate `[x]` only when the design
satisfies it. Leave `[ ]` with a reason for an unresolved gate. Use
`N/A—<reason>` when a gate does not apply.

```text
**Flow:** <name>—<finite: gets the user from entry to outcome | open-ended: lets the user pursue one intent while keeping one named place as home>.
**Type:** linear | branching | hub-and-spoke | task-list | open-ended   ·   **Audience:** novice | mixed | expert
**Goal:** <role, trigger, desired result, basis and any material business conflict or assumption to check>
**Outcome / anchor:** <observable product responsibility or organizing intent and home>
**Routes:** <entry and prerequisites → cue and predicted destination → shared work → branch → return or outcome. Explain separate routes and unverified dependencies>

## Steps
1. <screen>—<its job> [skip: <the safe, visible, correctable default that removes this step, if any>]
2. <screen>—<its job>

## State / transition inventory
- States: <only the applicable default, loading, validation/error, partial completion/failure, retry, permission, saved, expired, review, success, or other states>
- Transitions: <relevant choices and changes of goal, branch, task order, interruption, return or deliberate exit. Specify what changes and what can be recovered.>

## Effort and recovery
- Compare: <current or simplest viable route vs proposal for the same job and start, including input switching, attention, waiting and rework>
- Input paths: <keyboard entry to exit with focus destinations, pointer and touch constraints where applicable>
- Uncertain result: <when relevant, how to check status and avoid duplicating an action after interruption>

## Cut
- Merged: <the steps you collapsed> → <the one step they became>
- Removed: <steps cut as waste>—<why they were not protection>
- Kept as protection: <any step that looks like waste but stays, and why>

## Orientation
- Position/progress: <the outcome and the cue suited to this journey—named stages, task statuses, a stable count, or location/home; do not force a widget or counter>
- Retreat/home + exit: <the platform-appropriate retreat, home, and escape behavior>

## Continuity
- Carries forward: <context passed across steps; inferred values shown and correctable>
- Survives: <state kept on Back / refresh / interruption / re entry only when safe, permitted, unexpired, and revalidated as needed; otherwise the stated recovery>
- Entry points: <which prior choices, permissions and completed work change the landing or safe next step>
- Consequence checks: <what is confirmed before a consequential commit, and what permission or revalidation is required>
- Result or handoff: <what is confirmed, what remains, who acts next and how to check status or recover. For exploration, show the return or exit instead.>

## Gates
- [ ] Each required outcome has a discoverable route from its relevant starts, or exploration has a stable home
- [ ] Every step serves a goal or protection. Meaningful choices can be revised or declined where possible
- [ ] The complete input path works through correction and recovery, including safe handling of uncertain results
- [ ] Where-am-I + journey-appropriate progress or location + retreat/home + exit throughout
- [ ] No memory bridge; safe state handling; deep links land in context
- [ ] Inferred defaults are visible and correctable; consequential values are confirmed
- [ ] The drop test covers the route, including any result, handoff or exit
```
