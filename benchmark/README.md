# Does the rewrite help?

[View the bar chart](performance.png) · [Inspect all 540 scores](scores.csv) · [Read the prompts and tests](tasks.json) · [Recalculate](check.py)

The measured outcome is **the share of generated JavaScript answers that passed all six tests for their task**. The experiment used Korean prompts and the **first** Korean edition of Prompt Like xQc. The detailed edition and its English translation came later. This experiment gives no estimated gain for the English release.

![Original and skill prompts yielded pass rates of 12.2% and 26.7% on Qwen, and 7.8% and 8.9% on Gemma.](performance.png)

## Results by model

| Model | Original | Skill rewrite | Difference | Paired 95% interval | Tasks better / tied / worse |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B | 11/90 (12.22%) | 24/90 (26.67%) | +14.44 pp | 0.00 to +28.89 pp | 14 / 11 / 5 |
| Gemma 3 4B IT | 7/90 (7.78%) | 8/90 (8.89%) | +1.11 pp | −7.78 to +11.11 pp | 2 / 25 / 3 |

Here pp means percentage points. The calculations use the counts before rounding. Gemma passed just one more answer. Its results varied across the tasks, and the interval includes both gains and losses. Qwen's interval reaches zero.

On Qwen, adding emphasis alone passed **8/90** (8.89%). A neutral technical rewrite that kept the skill's examples and constraints passed **25/90** (27.78%). The data do not establish a benefit from imitating a speaking style. The clearest practical reason to try this method is that it can make a requirement easier to check.

## Design

- **30 custom tasks.** Ten game rules, ten interface behaviors and ten data transformations. The original prompts already specified the required behavior. Some included corrections or easy-to-miss exceptions.
- **One rewrite per task.** A separate Codex session received the original request and the early skill, without the answers or tests. The same wording was reused across seeds. Some examples in the rewritten prompts happened to overlap individual test inputs.
- **Four conditions for Qwen.** The original (`raw`), emphatic phrasing around the original (`tone`), and the skill rewrite (`skill`) ran in shuffled order. An evaluator prepared the additional technical rewrite (`neutral`) before aggregating scores. It ran in its own shuffled block. The versions differ in wording, examples and length.
- **Two conditions for Gemma.** An exploratory repeat of `raw` and `skill` using the same prompts, tasks, seeds and tests. This comparison was chosen before inspecting totals by condition, after some unlabelled answers had been seen.
- **Matched trials.** Seeds 41, 73 and 107 in fresh contexts, 90 answers per model and condition. Qwen generated 360 answers and Gemma 180. This yields 540 answers across 30 distinct tasks. No follow-up retries are included.
- **Generation.** Local llama.cpp b13726 on CPU, Q4_K_M weights, temperature 0.6, top-p 0.95, top-k 20, repeat penalty 1.0 and a 512-token response limit. Qwen thinking was off. Model revisions and settings are in [tasks.json](tasks.json). Rewriting cost is outside this comparison.

## Scoring and uncertainty

The Korean system instruction asked for a single `function solve(x)` returning a value with no external libraries or I/O. A single enclosing code fence was removed when present. A fresh function scope received each input. JSON values, types and array order had to match all six expected outputs. Parse errors, timeouts and memory failures failed the set. A thrown exception failed its input. Truncated answers were evaluated as generated.

For each task, subtract the original pass count from the skill pass count over the same three seeds. Resample the 30 task differences with replacement, keeping seeds together. The script calculates the exact distribution of resampled sums by convolution and reports the 2.5th and 97.5th percentiles in percentage points. The intervals describe uncertainty for this small, hand-selected task set. There was no multiple-comparison adjustment.

### Recalculate from the saved observations

From the root of a downloaded copy, run this with Python 3.

```sh
python benchmark/check.py
```

The script validates the 540 rows and matched conditions, then recomputes the rates, intervals and task counts. It uses the standard library and runs no generated code. Recalculation does not regenerate model responses or independently regrade the original code.

- [scores.csv](scores.csv) holds one row per model, task, seed and condition. `pass` equals 1 only for six correct answers.
- [tasks.json](tasks.json) preserves the system message, original Korean prompt variants, generation settings and six input / expected-output pairs per task. Gemma reused the original and skill variants.
- [clips.csv](clips.csv) indexes 100 reviewed clips by ID, role, sampled listening window and link. Several clips can come from a single broadcast. The [annotated guide](../skills/prompt-like-xqc/references/observations.md) explains 47 of those samples. No stream footage is bundled.

## Two other comparisons

The original and detailed Korean skills each passed 13/13 writing criteria across three prompts about driving, a mobile game correction and data filtering. Each version produced one response per prompt. The resulting driving games A, B and C also tied on six basic functional checks. The later Dustline race was separate.

See [the driving prompts and playtests](../games/PROMPTS.md). None of these results measure fun, frame rate, visual quality, or general Codex performance.
