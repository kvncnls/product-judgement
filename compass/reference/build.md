# Compass Build: the Flow Spec

Read this reference only for a `build` request or when turning a reviewed journey into a new flow. Compass builds a route whose outcome or home is explicit, whose steps are honest, and whose state and exits are specified for the states the actual journey needs.

## Four moves

1. **Frame the journey.** Name the person's role, trigger, stakes and desired outcome. Describe what would demonstrate success or what makes exploration useful. State which part the product owns and distinguish any competing business aim. Record the basis for the goal and how to check any assumption that changes the design. Choose the journey type and its finite outcome or home anchor.
2. **Map the routes people need.** Start from required outcomes and relevant exceptions. For each materially different entry, identify prior work, expectations, access and prerequisites. Specify the cue someone would choose among competing destinations, what they expect to find and where they land. Include a way back from a wrong turn. Reuse a suitable route or automatic behavior. If a needed path depends on an unconfirmed capability, name the dependency and a way to check it.
3. **Trace changes of course.** Specify only applicable states, including validation, partial failure, permission changes, Back, interruption, re-entry and recovery. At a consequential choice, show how a person can revise it, pause or decline. Identify what remains valid, what must be cleared or reconfirmed and what leaving actually does. For task lists, let users choose task order, return to the hub and proceed to final review once dependencies are met.
4. **Signpost progress and verify the outcome.** Show position, meaningful remaining work or home, retreat and exit. A named stage can suffice. Make defaults correctable and confirm consequential values. For each material ending, specify what the person can verify. If another actor takes over, show the receiving party, what was accepted, how to return to the right record and what to do if confirmation never comes. Mark any required service guarantee as proposed until confirmed.

For persistence, choose the smallest safe scope. Retain data only when the service has a safe and permitted place to keep it, a stated retention and expiry policy, a re entry path with the authentication and authorization the data requires, and a way to revalidate stale or consequential data. If those conditions do not hold, explain the loss at exit and provide a recoverable re entry or safe alternative appropriate to the service. “Return tomorrow resumes everything” is not a default requirement.

## Output format: use this exact structure

Return the following template in this order. Number screens the user passes through for a linear flow. For a `task-list`, use the representative hub → task → hub loop, then review and submit; state that task order is user chosen and that the loop is finite. For an open ended journey, number a representative entry → explore or refine → detail → home loop and call it a loop, not a completion funnel. Mark a gate `[x]` only when the spec actually satisfies it; keep `[ ]` with a reason otherwise. Use `N/A—<reason>` for a gate or state that does not apply; a justified N/A is not a failed gate. Keep a labeled field and write `None.` when it has no content.

```text
**Flow:** <name>—<finite: gets the user from entry to outcome | open-ended: lets the user pursue one intent while keeping one named place as home>.
**Type:** linear | branching | hub-and-spoke | task-list | open-ended   ·   **Audience:** novice | mixed | expert
**Goal:** <role, trigger, desired result, basis and any material business conflict or assumption to check>
**Outcome / anchor:** <observable product responsibility or organizing intent and home>
**Routes:** <entry and prerequisites → cue and predicted destination → proposed path, alternative or dependency for each material need>

## Steps
1. <screen>—<its job> [skip: <the safe, visible, correctable default that removes this step, if any>]
2. <screen>—<its job>

## State / transition inventory
- States: <only the applicable default, loading, validation/error, partial completion/failure, retry, permission, saved, expired, review, success, or other states>
- Transitions: <relevant choices and changes of goal, branch, task order, interruption, return or deliberate exit. Specify what changes and what can be recovered.>

## Effort and recovery
- Compare: <current or simplest viable route vs proposal for the same job and start, including input switching, attention, waiting and rework>
- Input paths: <keyboard entry to exit with focus destinations, pointer and touch constraints where applicable>
- Uncertain result: <how to check status and avoid duplicating an action after interruption, or reason this cannot arise>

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

Build output is a proposal. Do not claim that a state, persistence rule, permission, validation path, or implementation exists unless it is supplied as a requirement or deliberately specified in the proposal. Design each individual screen with [Focal](https://github.com/kvncnls/product-judgement/blob/main/focal/SKILL.md).
