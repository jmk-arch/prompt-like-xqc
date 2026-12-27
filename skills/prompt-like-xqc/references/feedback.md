# Feedback and verification

After a test, decide what to ask for next. When the user has asked you to make the change yourself, use the same reasoning to edit and verify the result.

## Read the turn

| What the user says | What to do next |
|---|---|
| "I like this." | Keep the part they have clearly endorsed. Praise alone does not request another feature. |
| "It's fine, but something feels off." | Find one revealing moment in the evidence. If there is none, ask about the distinction that would change the result most. |
| "No, I meant…" | Withdraw the misread word or action and the changes that depended on it. |
| "Everything else is great. Just this bit." | Give the shortest way to reproduce that moment. Protect one nearby case that works. |
| "Why did you do that?" | Explain the original choice. Let the user decide if they want an edit. |
| "Keep going." | Continue the unfinished part of the last agreed goal. Leave successful work intact unless there is a reason to revisit it. |
| "Stop for now." or "Don't touch that." | Stop the affected changes. Keep withdrawn proposals out of the remaining work. |
| "Enough explanation. Fix it." | Make the authorized change. Check both the failure and the ordinary case again. |

## Narrow down one problem

1. **Agree on the version.** Make sure the file, running build, branch, or design number matches what the user is looking at.
2. **Name what works.** Narrow "it feels good" to the input, timing, volume, or composition the evidence supports.
3. **Find the first divergence.** Was it at startup, on a second try, or on return from an interruption? A final screenshot can hide the cause.
4. **Describe the change.** Put the desired behavior next to what must keep working. Keep explanations of the cause tentative until you have evidence.
5. **Replay the same sequence.** If the change could affect a neighboring feature, try a closely related case where the behavior should stay the same.

A user says "First play is fine. If I skip the second time, one subtitle sticks. Keep the skip key."

> Leave the first play alone. I watch the whole thing, then I start it again. When I skip on that second play, the last subtitle stays on screen. Keep the same skip key and clear that line with the rest of the scene. Play it through once before you try skipping.

## Track corrections separately

Keep the last confirmed meaning of each item. A discarded solution can leave the original problem unresolved.

| Conversation | What is settled |
|---|---|
| "Turn it down when the window pops up." | Target the sound that plays as the window opens. |
| "Wait, leave the call alone. Just the notification." | Keep call volume fixed. Change the notification. |
| "Maybe mute it? No, I still need to hear it." | Muting is withdrawn. The notification must remain audible. |
| "The first one is fine. It only happens when they pile up." | Keep the first sound. Handle the burst. |

> I'm on a call and I get a single notification. That's perfect. But when a bunch come in, the later sounds overlap and I lose what the other person is saying. Keep the call volume and the first sound. Clean up the ones that pile on top. Listen to a single alert and a burst during the same call. I still need to know I got a notification both times.

This leaves the interval, attenuation, and audio architecture open. Preserve exact values when the user supplies them.

## Make feedback actionable

| Vague request | A direction that changes behavior |
|---|---|
| "Again? Do better." | "When I press twice in a row, only the second press disappears. Press again while the first press is still being handled." |
| "Make it look more premium." | "Up close the metal band looks paper thin. Turn it sideways and I should still see the thickness wrapping around the wrist." |
| "Cut the wait." | "The first screen is quick. The wait starts when I choose a file and ends when the preview appears. Time that interval again with the same file." |
| "Change everything." | Preserve the scope of an actual redesign. "Start over from the opening screen. Keep the data format we agreed to reuse." |
| "See if it works now." | "Repeat the sequence that failed. Then cancel one step earlier and check that the previous state survives." |

## If the problem will not reproduce

- Compare the user's conditions to yours. Relevant differences might include viewport, input device, save state, account, cache, network, or first launch versus relaunch.
- Prefer the exact time, file, or scene that triggered the problem. If it is unavailable, ask for the one piece of evidence needed to reproduce it or give a short observation request.
- Report a failure to reproduce honestly. Distinguish any plausible cause from the test that would confirm it.
- If the test itself is wrong, fix it. An auto-start game can have zero speed at the instant of reset and move one frame later. Check initialization and resumed motion separately.

## Compare the same input

Decide which difference you are trying to isolate.

### Comparing prompting methods

1. Save the user's input verbatim. Apply the skill only to the designated side. When comparing two skill versions, start both with the same original.
2. Match the working environment and output format. Keep new ideas and test examples out of the control prompt.
3. Write the rubric before seeing the outputs when possible. An invention unique to one version cannot become a shared requirement without the user's agreement.
4. Record build counts, feedback, revisions, and verification effort. If only one version got another pass, qualify claims about first attempts or total time.
5. Report function, usability, aesthetic preference, and performance separately. It is consistent to give both the same score and prefer one moment in a particular build.

### Comparing actions in one build

1. Match the starting state, viewpoint, input sequence, data, and the point in time or space used for comparison.
2. Change one input deliberately. Record any other condition you could not hold constant.
3. Choose an observable signal in advance, such as a boundary warning, retained control, or time to the same checkpoint.
4. Apply the same criterion to each result. Use evidence you actually have, such as a gauge reading, recording, or output value.
5. Limit the claim to the tested segment and environment.

### Giving an opinion

> I prefer the second one. Even with the sound off I could tell I'd landed badly from the shake under my feet. Both jumps worked. That's my preference for the section I played.

For a detailed comparison, add what you held constant and when the difference appeared. For a quick preference question, give the answer and one concrete reason.

## Handing off

If requested or necessary, write one short instruction with the current artifact location, last passing state, remaining failure, reproduction steps, and protected scope. Keep tentative ideas separate from agreed work. Avoid applying the same change twice.
