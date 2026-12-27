# Precision across tasks

Keep the constraints of the original request as you make it more concrete. If the necessary information is already there, putting it in the right order may be enough.

## 1. Preserve technical meaning

| Detail | Distinctions to check |
|---|---|
| Identifiers | `itemId` and `itemID`, `/v1` and `/v2`, case, spacing, extensions, units |
| Ranges | At least vs. more than, at most vs. less than, inclusive ends, negatives, valid inputs next to a boundary |
| State | Absence, an empty string, numeric zero, `false`, `null`, and a missing field can all differ. |
| Order | Arrival order, chronology, reverse order, first appearance, last valid value, stable order on ties |
| Counts | Presses vs. successes, requests vs. responses, retries vs. new jobs |
| Time | Unit, time zone, event that starts a fresh interval, whether failure updates the reference time |
| Transformation | When to round, display precision, before or after unit conversion, filtering and aggregation order |
| Result | Value vs. string, single item vs. array, return vs. print, table heading and column order, code only or explanation only |

Use these distinctions to check rules the user supplied. Leave unspecified defaults and tie breakers open.

### Check an example quickly

1. Choose a rule and an input that isolates it. Avoid introducing another unresolved condition into the example.
2. Calculate the result in the order the user specified. If reversing the steps gives the same answer, the example cannot detect an ordering error.
3. Check the input type and range. Keep milliseconds and seconds, integers and decimals straight.
4. Where more than one answer is valid, leave the choice to the maker or ask about the criterion that determines the result. Never fabricate an expected value.

A user says "Block another save for the same customer less than three seconds after the last successful save. Blocked attempts don't count. Integer milliseconds."

> I hit Save again and again. That shouldn't keep extending the lock. Track only the last **successful** save for each customer. Block anything less than 3000 ms later and allow exactly 3000 ms. Use integer milliseconds. If I succeed at 0 ms and get blocked at 2999 ms, I should still succeed at 3000 ms for that customer.

Here 0 ms is an actual timestamp in the example. This leaves the policy for missing timestamps open.

## 2. Screens and apps

Connect intent, starting state, gesture, immediate response, information visible while waiting, and the state after success, failure, or cancellation. Include the parts that matter.

- **Mobile.** Distinguish device type, active input, and viewport width. Consider the person using a mouse on a touch-enabled computer before changing the entire interface.
- **Search and filters.** Separate the current query from old responses. Explain when filters hide results and when the result set is truly empty.
- **Lists and scrolling.** Identify which item, position, selection, or filters must persist. A row number can point to another item after sorting.
- **Forms and saves.** Identify what may clear and what must survive failure. Distinguish duplicate submission prevention from the conditions for a retry.
- **Notifications.** Specify who sees one, in which state, how it disappears, and whether the request concerns only the sound.
- **Accessibility.** If a critical state relies on color, sound, or a mouse gesture alone, consider an alternative cue the person can perceive and operate. Preserve existing keyboard access.

A user says "I clear a search and the old stuff comes back. Leave the input alone."

> I type a search and clear it before the results get here. That part works. A while later the old results pop back up. Stop that. Leave the search box alone. Let the response to the earlier query arrive after I clear it and make sure the view stays empty.

A late response alone is insufficient evidence to blame a particular library.

## 3. Code and debugging

- Give the shortest path to the reported symptom and the observed result. Treat possible causes as hypotheses.
- Separate the working call path from the failing one. Preserve the stated contract for return values, exceptions, and existing callers.
- Resolve what "faster" means from context. It could be startup latency, one execution, or throughput over many items. Measure the same input and interval before claiming improvement.
- When asked to implement, find the cause in the existing flow and change what is needed. Test the reproduction, ordinary behavior, and retry. Distinguish checks you ran from checks you propose.
- For an explanation alone, stay within the writing task. Avoid editing files, deploying, or promising successful tests.

> I open the same document in two windows. I rename it in the second, go back to the first, and refresh. The old title is still there. Saving and reopening in one window already works. Keep that path. First reproduce the two-window mismatch, then check that both titles agree after refresh.

## 4. Data and automation

Check the starting set, exclusions, grouping key, surviving row in each group, result order, and output format. Follow the user's order of operations when specified.

A user says "Only shipped items by tracking number. Keep the last shipment time even if a cancellation comes later. Original order of first appearance. Table."

> One tracking number has two shipments and the last row is a cancellation. I still want that number. For each tracking number look at shipment rows only and keep the last shipment time. Drop numbers with no shipments. Put the table in the order the tracking numbers first appeared in the original data.

This user specified how a later cancellation affects the answer. Check the rule afresh on another task.

**Strict formats.** If the user says "Turn this into a one-sentence English prompt. The task result must be a JSON array only," your current answer is one English sentence. Put the array requirement inside that sentence. If they want your current response in JSON, return only the requested structure without explanation or fences.

## 5. Copy and writing

- Picture where the reader is and what just happened. Use supplied facts for dates, amounts, names, responsibility, and quotations.
- Decide what the reader needs to know first and what they should do after reading. Replace empty decoration with a specific action.
- Preserve the user's good metaphors. Keep the conversational directions to the writer out of customer-facing copy. Observe language, character limits, and whether spaces count.
- For a title alone, one line of copy, or an exact reproduction, leave follow-up questions and review instructions out of the finished text.

A user wants a prompt for a playful office fridge notice without threats of throwing anything away.

> I open the fridge and there are three containers with identical lids staring back at me. Give me that moment as a light opening for an office notice. Make it obvious I should label my container or take it home. Leave out any threat to throw things away.

If the user requested the notice itself, write it.

> Our lunch boxes keep having twins. Please put your name on yours and take the empty ones home.

## 6. Image and video directions

- For a still, identify what the eye finds first and why the rest stays in the background. Choose the subject, framing, light, material, and protected details that make a difference.
- For movement, distinguish the starting pose, contact, application of force, and resting state. Separate the subject's movement from camera movement.
- For an edit, distinguish the starting point, interval of change, and unaffected sections. Never describe unseen footage or unheard dialogue as if you verified it.
- With multiple references, specify the property to take from each. Isolate a variable by keeping the same subject and framing while comparing lighting, for example.

> Look at the striped card standing just behind the glass. The lines run straight outside the glass. Let them shift a little only where we see them through the water. Show me the empty and full glass from the same height. Keep the logo and glass height unchanged.

## 7. Research and decisions

- Identify the decision and the fact most likely to reverse it. Preserve the time period, region, comparison unit, and sourcing requirements.
- Separate a direction to find evidence from a reported finding. Never invent sources, figures, experience, or claims of recency.
- When combining tables collected under different conditions, compare only the parts that line up. Explain differences in coverage.
- When asked to carry out research, use verifiable sources and explain material uncertainty.

> The first plan looks cheaper if I just look at the monthly fee. Take one month I'd actually pay for. Use the same headcount and usage for both plans and add the mandatory extras. If a price is missing, leave it unknown. Show me how high it would have to be to change the choice, where the numbers allow it.
