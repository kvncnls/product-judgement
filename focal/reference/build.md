# Design a screen or change

Use [Focal](../SKILL.md) to make the decisions below for every build. Work
from the available screen, surrounding actions and brief. If implementation
is in scope, apply the decisions as you build and check the result. Separate
proposed behavior, verified behavior and anything still to confirm. Builds
are unscored.

## The five moves

1. **Identify the job.** What does this person need to accomplish in this
   role and state? How will they recognize success? Choose the action model
   for the screen. Flag a competing business aim or assumption only if it
   changes the design.
2. **Organize the work.** Apply the [day-one question](../SKILL.md#2-information-architecture).
   Compare the whole design with simply adding the requested control.
   For each need, find the right facts and a usable action or automatic
   behavior. Reuse work, respect permissions and flag unverified dependencies.
   Where contexts overlap, make the actor and affected scope clear before
   activation. Check what changes for someone who never uses the new feature.
3. **Decide what must be visible.** Keep facts needed to choose or trust the
   action beside it. Give deferred details a visible cue. Remove unnecessary
   choices. Test the busiest decision against the audience, stakes and device.
4. **Direct attention.** Identify what leads and why. When cues compete,
   choose what to simplify first and which status, focus and action cues to
   protect. Keep peers comparable and make exceptions that change the next
   action easy to spot. Use the product’s conventions and verify the result
   with realistic content.
5. **Check the interaction.** Can someone find and operate it, predict the
   affected object or selection, then verify what actually changed? Walk
   the familiar task and the new one, including a consequential exception.
   Cover success, partial data or failure, denied permissions and interruption
   or recovery where applicable. Describe what changes across states and
   how to correct an error or cancel safely.

For affected controls, specify the active area, accessible name, role,
value and state, relevant keyboard, pointer or touch behavior, and feedback.
Account for focus, error association and announcements when content changes.
Avoid color-only cues, accidental activation and gesture-only actions.

## Focused change

For a bounded change, lead with the concrete design and explain the user
consequence in ordinary words. Give the behavior needed to implement it,
what stays intact and a realistic way to check the result. Surface material
risks or dependencies even if nobody asked. Keep classifications and routine
checks as working notes. Skip empty fields, the full template and the gate list.

> Put “Apply to all 12 items” beside the quantity field. Keep it off by
> default so correcting one item leaves the others alone. Show the affected
> count before Save. Try editing one item by keyboard, then all 12, and
> confirm that the intended quantities changed in each case.

## Screen Spec

For a whole screen, an explicit spec request or interacting states that need
a detailed handoff, use the [full Screen Spec](screen-spec.md). A focused
request can stay short even when it needs a consequential safeguard.
