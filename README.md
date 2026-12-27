# Prompt Like xQc

An English Codex skill for turning a rough idea into a prompt someone can actually test. Describe the moment, connect the action to its consequence, and name what should stay the same.

**[Download the skill (.zip)](https://github.com/jmk-arch/prompt-like-xqc/raw/refs/heads/main/prompt-like-xqc.zip)** · **[Play the four games](https://jmk-arch.github.io/prompt-like-xqc/)** · [Read every driving prompt](games/PROMPTS.md) · [Check the results](#what-changed-in-the-code-test)

## One request, three builds

> 드라이빙 게임 만들어줘
>
> Make me a driving game.

The user gave the same one-line request for A, B and C. **A is the original game without the skill.** B took the road to sunset. C turned the finish line into a parking bay. D was a separate request to make another game with the detailed skill.

| A · Original request | B · First skill |
|:--|:--|
| [![Coast Rush, a red sports car on a sunlit coast](games/coast-rush.jpg)](https://jmk-arch.github.io/prompt-like-xqc/games/coast-rush.html) | [![Sunset Drive, a sweeping turn beside the sea](games/sunset-drive.jpg)](https://jmk-arch.github.io/prompt-like-xqc/games/sunset-drive.html) |
| **[Play Coast Rush](https://jmk-arch.github.io/prompt-like-xqc/games/coast-rush.html)** · [Prompt](games/PROMPTS.md#a-coast-rush) · [Source](games/coast-rush.html)<br>Beat your time over 4.8 km. | **[Play Sunset Drive](https://jmk-arch.github.io/prompt-like-xqc/games/sunset-drive.html)** · [Prompt](games/PROMPTS.md#b-sunset-drive) · [Source](games/sunset-drive.html)<br>Brake before the bend. Finish 3.6 km in 90 seconds. |
| **C · Detailed skill** | **D · Separate follow-up** |
| [![Dock Dash, lining up with the ferry ramp](games/dock-dash.jpg)](https://jmk-arch.github.io/prompt-like-xqc/games/dock-dash.html) | [![Dustline, a blue car boosting past an orange car](games/dustline.jpg)](https://jmk-arch.github.io/prompt-like-xqc/games/dustline.html) |
| **[Play Dock Dash](https://jmk-arch.github.io/prompt-like-xqc/games/dock-dash.html)** · [Prompt](games/PROMPTS.md#c-dock-dash) · [Source](games/dock-dash.html)<br>Listen for the ramp. Stop the whole car inside the bay. | **[Play Dustline](https://jmk-arch.github.io/prompt-like-xqc/games/dustline.html)** · [Prompt](games/PROMPTS.md#d-dustline) · [Source](games/dustline.html)<br>Draft behind the orange car, pull left and boost. |

Each game is a standalone HTML file. Download one and open it offline or click a screenshot to play. **Enter** starts, **WASD** or the **arrow keys** drive, **Esc** pauses. **Space** boosts in A, B and D. In C, stop and press the brake again to reverse.

**All three comparison builds passed 6/6 basic checks.** The difference was 0 percentage points. In B, holding the accelerator through the bend triggered an off-road warning. Braking before it kept the car on the road. One build per condition cannot establish which game is more fun.

[Read the original Korean prompts, English translations, the extra first-corner rewrite and the matched playtests.](games/PROMPTS.md)

## Install and try it

Ask Codex to install the skill from this repository.

```text
Use $skill-installer to install https://github.com/jmk-arch/prompt-like-xqc/tree/main/skills/prompt-like-xqc
```

Or unzip [prompt-like-xqc.zip](https://github.com/jmk-arch/prompt-like-xqc/raw/refs/heads/main/prompt-like-xqc.zip) into `$CODEX_HOME/skills` (normally `~/.codex/skills`). Check that `prompt-like-xqc/SKILL.md` is directly inside that skills directory. Restart Codex to load it.

**Rewrite a request**

```text
$prompt-like-xqc Turn this into one prompt. The dash distance feels right, but I keep sliding after I release the key.
```

> Keep the dash distance. Watch my feet when I let go. They stop, but my body keeps sliding forward. Fix just that last bit. Dash again from the same mark. I should travel just as far and stop right there.

**Make the result**

```text
Use $prompt-like-xqc to build a driving game. Give me a single offline HTML file and test the first turn.
```

The second request asks Codex to build and verify the game. The skill follows the user's language and preserves exact constraints, including requests for a prompt only.

## What changed in the code test?

![Historical Korean v1 code pass rates. Qwen rose from 11 to 24 of 90 and Gemma from 7 to 8 of 90.](benchmark/performance.png)

| Model | Original | First Korean skill | Change |
|---|---:|---:|---:|
| Qwen3.5-4B | 11/90 | 24/90 | **+14.44 pp** |
| Gemma 3 4B IT | 7/90 | 8/90 | **+1.11 pp** |

Each answer had to pass all six JavaScript tests. The experiment used 30 custom tasks and three matched seeds. Percentage-point changes use unrounded counts. A neutral rewrite with similar examples passed **25/90** on Qwen, one more than the skill. These results cannot isolate a benefit from the speaking style.

**The published English edition has no measured performance gain yet.** The chart covers the earlier Korean version. It says nothing about frame rates, player preference or Codex's overall success rate.

[Method and uncertainty](benchmark/README.md) · [All 540 scores](benchmark/scores.csv) · [Prompts and test cases](benchmark/tasks.json) · [Recalculate with Python](benchmark/check.py) · [Full-size chart](benchmark/performance.png)

## Inside the skill

[Main instructions](skills/prompt-like-xqc/SKILL.md) · [Voice](skills/prompt-like-xqc/references/voice.md) · [Gameplay](skills/prompt-like-xqc/references/games.md) · [Technical precision](skills/prompt-like-xqc/references/work.md) · [Revision and testing](skills/prompt-like-xqc/references/feedback.md)

This independent project draws on notes from [100 clips](benchmark/clips.csv). The [source guide](skills/prompt-like-xqc/references/observations.md) links 47 sampled intervals and separates observations from the author's additions. The examples are original. No affiliation with or endorsement by xQc is implied.
