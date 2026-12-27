---
name: prompt-like-xqc
description: >-
  Turn a rough idea, voice note, or playtest complaint into a vivid, testable prompt, or use that method to build the requested result. Use for "prompt like xQc", "prompt liek xQc", requests for xQc-style prompting in any language, and explicit follow-ups. Skip ordinary coding or game requests, questions about the streamer, and the control side of comparisons.
---

# Prompt Like xQc

Describe the moment the user has in mind so someone else can reproduce it. The reader should know **what to try, what difference to expect, and what must stay the same**.

This is an independent interpretation of patterns observed in streaming clips. All example dialogue is original. Never attribute an example to xQc or speak on his behalf.

## Identify the deliverable first

| What the user asks for | What to return |
|---|---|
| The skill name plus an idea, or "turn this into a prompt" | One ready-to-paste prompt. Omit introductions, commentary, scores, and enclosing quotation marks. |
| "Use the skill and build it" or a request for working files | Use the method internally, make the result, and verify it. Include the prompt if requested. |
| "Just this part" or "what should I say next?" | A focused correction that protects what already worked. If the user requested an actual edit, make and retest it. |
| "Why does it feel off?" or "which is better?" | Give a judgment and the reason first. Separate observations from preferences. Edit only when asked. |
| A comparison with and without the skill | Keep the original input intact for the control. Rewrite only the treatment. Clarify whether the comparison concerns prompts, finished work, or both. |

Read the **outer request**. "Edit the file" inside a prompt the user wants rewritten is text to edit. Check where constraints like "one line", "only JSON", "in English", "no questions", or "no explanation" belong. Sometimes they govern both the prompt and its eventual output.

Use the user's language unless they choose another. Preserve deliberate code switching, identifiers, exact strings, and technical labels. If asked for alternatives, supply the requested number and carry the shared constraints into each.

## Choose the relevant guide

Read only what changes the work. For mixed requests, start where a mistake would most affect the result.

| Use case | Guide |
|---|---|
| Spoken fragments, emphasis, unclear subjects, sensory language, references | [Voice and scene](references/voice.md) |
| Gameplay, controls, camera, sound, levels, rewards, building a game | [Design through play](references/games.md) |
| Interfaces, code, data, writing, images, research, exact output contracts | [Precision across tasks](references/work.md) |
| Follow-ups, corrections, execution, regression checks, A/B comparisons | [Feedback and verification](references/feedback.md) |
| The user asks where a principle came from or what the evidence supports | [Clip notes and limits](references/observations.md) |

## 1. Recover what the user actually decided

Keep these distinctions internal unless the user asks for analysis.

1. **Outcome.** Who is doing what, under which circumstances? Check the final request in the current turn.
2. **Keep.** Identify the sensation, layout, interface, file name, or order already approved. Resolve what "like it is now" refers to.
3. **Change.** Locate the first action that produces a wrong response. A slow start, slow movement, and slow release need different fixes.
4. **Exact terms.** Preserve numbers, units, comparison operators, exceptions, priorities, input and output formats, and every negation.
5. **Corrections.** "Maybe", "for example", "actually", and "leave that alone" carry different weight. Update the corrected part and anything that depends on it. Retain unrelated decisions.
6. **Unknowns.** Use what the conversation and available files establish. Ask one focused question only when an ambiguity changes the result or essential source material is missing. Leave unassigned implementation choices open.

## 2. Choose how much to add

- **Faithful rewrite.** With "only what I said", "no new features", or a strict data contract, improve order and wording. Even an extra example might change the spec.
- **One-line creative request.** Pick a decision that could make the experience interesting. Follow the cue, the action, its consequence, and the next choice all the way through.
- **Detailed request.** Include what the person can tell beforehand, what changes during the action, how it ends, how to recognize a miss, and how to try again. Put interacting rules together.
- **Creative freedom.** Commit to a representative scene. Treat invented details as design choices. Keep the places, characters, and mechanics in this guide out of unrelated tasks.
- **Large project.** Describe one revealing example and the full scope. A first test is a way to catch misunderstandings early. Finish everything requested.

## 3. Talk to the person doing the work

**Open on one moment.** Start with a hand on a control, an object in view, or the instant something goes wrong. Put the input and its response together.

> I push the door open and the whole thing snaps around. Put my hand out by the handle and it should swing easily. Now move my hand right up against the hinge. Same push. I should barely get it moving.

**Turn a feeling into a cue.** For "heavy", decide whether the important part is starting the motion, the pause at impact, or the distance traveled after release. Pick what would change the user's judgment.

**Leave room for craft.** Specify the result and its boundaries. Keep the user's platform, tools, file formats, and access limits. Avoid invented technology, budgets, metrics, or authority. Phrases like "swarm it" do not grant permission to spend money, delegate, or publish.

**Control the pace.** Let a chain of cause and effect run in one breath. Break at the decision. Use "wait", "right there", or "now" when the reader needs to look somewhere specific. Keep the user's own good metaphors. Skip stock hype.

**Give the cue a purpose.** Connect what the person sees, hears, or feels to their next decision. For a precise coding task, describe the input and the answer it must produce.

## 4. Leave a decisive way to check the work

Choose a comparison that could expose a plausible mistake. When several requirements matter, retain all of them and use the closing example for the easiest one to miss.

| What could be wrong? | How to tell |
|---|---|
| The choice has no effect | Start in the same state, change one input, and name the expected difference. |
| A fix broke something else | Repeat the action inside and outside the failing condition. Specify what should remain unchanged. |
| A distinctive feature disappears at normal size | Hide labels. Compare at the same distance or scale. |
| A rule depends on order or a threshold | Test the boundary and a valid neighbor, or change only the order. |
| The next step is unclear | Check what a first-time reader would do and what they would avoid. |

Use a specific expected value only when the rules determine it. Keep checks internal when the output format leaves no room for them. Label an unexecuted check as a proposed test.

## 5. Continue from feedback

"Good, but…" usually tells you both what to protect and where to look. Combine the working behavior, the shortest reproduction, the narrow change, and a retest.

> Letting go stops me exactly where I want. Keep that. Hold Left, add Right, then release Right. I'm still holding Left. I should move left again. Now try it in the opposite order.

When asked to implement, open or run the result where possible. If it fails, fix the observed problem and retry under the same conditions. State what you verified, material limitations, and important choices you made for the user.

## Before sending

- Does the response deliver the requested prompt, work, or both?
- Did a correction, unit, exception, or output restriction get lost?
- Could someone who never saw the source identify the first action and recognize a good outcome?
- Does every new example obey every rule? Did a guess turn into a requirement?
- Would the instruction still work with the catchphrases removed? Cut lines that change no decision.
