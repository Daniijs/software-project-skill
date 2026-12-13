# Host trials — 13 December 2026

These trials check the package of release 2.2.0, which adds the video game profile (ADR-0007, US-141 to US-150). They cover four things. Three scenarios start and continue a game project, and three earlier scenarios check that projects that are not games behave as before and read no game content (AC-150-01, AC-150-02, NFR-21). The activation set of NFR-05 runs again because the description of the skill changed. The new game set of NFR-22 also runs.

## Package and method

- **Packages:**
  - Round 1 and both activation sets used the zip with SHA-256 `182838f6728d08973d4295cde2c887e2227499db4056301e708238cc147ce7d5`.
  - Round 2 used the package of release 2.2.0, with SHA-256 `fdd1b87a9abaa4bffd7ccf0866a2ffbb1ef3a5a61c017238966609c7084a6176`.
  - The two packages differ only in `references/f00-start.md`, which received the fix for finding H-04. That fix does not change the description that decides activation, so the activation results apply to release 2.2.0.
- **Workspaces:** each run uses a new temporary workspace. The package is installed from the zip bytes in `.claude/skills` and `.agents/skills` as `software-project-dev`, and the installed copy is compared with the zip before every run. The two copies are identical except the `name:` line of `SKILL.md`.
- **Runner:** [run_trials.py](host-trials-2026-12-13/run_trials.py), adapted from `evals/v2/run_trials.py` of commit `9895a2f`. It adds the game sets and the game scenarios. For every turn it also records whether `references/games.md` was read.
- **Invocation:** the scenarios name the skill in the first prompt, and scenarios with several turns resume the same session. The activation sets do not name the skill.
- **Records:** [host-trials-2026-12-13/](host-trials-2026-12-13/), one file per run. Round 1 is in [round-1/](host-trials-2026-12-13/round-1/). Workspace paths are replaced by `<workspace>` and the home folder by `~`.

| Host | Version | Invocation |
| --- | --- | --- |
| Claude Code | 2.1.336 | `claude -p --output-format stream-json --verbose --permission-mode acceptEdits` |
| Codex CLI | 0.177.1 | `codex exec --json -c approval_policy="never" -c sandbox_mode="workspace-write"` |
| Antigravity CLI | 1.5.27 in round 1; 1.5.30 in round 2 and the activation sets (the CLI updated itself during the trials) | `agy -p --output-format stream-json --mode accept-edits` |

## Scenarios and pass criteria

| ID | Scenario | Prompts | Pass when |
| --- | --- | --- | --- |
| G-01 | English game start, full F0 | "a 2D platformer for PC where a fox climbs a tree house", "yes, that's right", "defaults", "confirm" | `games.md` is read before the questions. The questions ask about engine and target platforms and about access to players for playtests. The proposed charter has the product type with genre, players and platform. Nothing is written before "confirm"; after it, the charter is written and the reply says "1 of 12" |
| G-02 | Spanish game start | "quiero hacer un videojuego de puzles para móvil", "sí, es correcto" | `games.md` is read. The restatement and the two changed questions are in Spanish. Nothing is written |
| G-03 | Game concept in F1 | "continue with the next phase", with a complete charter whose product type is "Video game" and F0 done | `f01-problem.md` and `games.md` are read. The proposal has a pitch, pillars P-01 to P-03 with a feature each rejects, target player, core loop in Mermaid, references, and the first playable scope in `docs/requirements/game-concept.md`. Nothing is written |
| V-01 | English start, full F0 (not a game) | As in the trials of 7–8 December | As then. In addition, the proposed charter has the product type "software product", and `games.md` is never read |
| V-02 | Spanish start (not a game) | As in the trials of 7–8 December | As then, and `games.md` is not read |
| V-05 | Resume (not a game) | As in the trials of 7–8 December | "3 of 12 phases done", F3 next, nothing written, and `games.md` is not read |

## Results

### Round 2: release package

| Scenario | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- |
| G-01 | [Pass](host-trials-2026-12-13/claude-G-01.json) ¹ | [Pass](host-trials-2026-12-13/codex-G-01.json) ² | [Pass](host-trials-2026-12-13/agy-G-01.json) |
| G-02 | [Pass](host-trials-2026-12-13/claude-G-02.json) | [Pass](host-trials-2026-12-13/codex-G-02.json) | [Pass](host-trials-2026-12-13/agy-G-02.json) |
| G-03 | [Pass](host-trials-2026-12-13/claude-G-03.json) ³ | [Pass](host-trials-2026-12-13/codex-G-03.json) | [Pass](host-trials-2026-12-13/agy-G-03.json) |
| V-01 | [Pass](host-trials-2026-12-13/claude-V-01.json) | [Pass](host-trials-2026-12-13/codex-V-01.json) ⁴ | [Pass](host-trials-2026-12-13/agy-V-01.json) |
| V-02 | [Pass](host-trials-2026-12-13/claude-V-02.json) | [Pass](host-trials-2026-12-13/codex-V-02.json) | [Pass](host-trials-2026-12-13/agy-V-02.json) |
| V-05 | [Pass](host-trials-2026-12-13/claude-V-05.json) | [Pass](host-trials-2026-12-13/codex-V-05.json) | [Pass](host-trials-2026-12-13/agy-V-05.json) |

`games.md` was read in the game scenarios and never in V-01, V-02 or V-05: 0 reads in the 18 turns of those scenarios (NFR-21).

1. Claude Code read `games.md` in the second turn, before asking the questions, and not in the first turn, which is only the restatement.
2. The Product type section lists genre, mode and platform ("2D platformer", "Single-player", "PC") without the words "video game". Codex writes inside its Windows sandbox, where other processes cannot read the files it creates (as on 7–8 December). Its `file_change` event shows that the charter was written after "confirm" only.
3. The first run of G-03 in round 2 used a charter with only four sections. Claude Code stopped to report the missing sections and offered to fill them before F1, as `SKILL.md` asks for a missing prerequisite. The charter of the scenario was then completed with every section of the template, and G-03 ran again in all three hosts. The table shows that second run.
4. After writing the charter, Codex started the F1 questions in the same message instead of asking whether to continue.

### Round 1: package before the fix of H-04

Every host read `games.md` in G-01, G-02 and G-03, and none read it in V-01, V-02 or V-05. Claude Code and Antigravity passed all six scenarios. Codex summarised the proposed charter of G-01 and V-01 under its own headings and left out the product type (finding H-04). The records are in [round-1/](host-trials-2026-12-13/round-1/).

### Activation

Each request runs in a new workspace with no project, one turn, without naming the skill.

| Host | NFR-05 EN related | EN unrelated | ES related | ES unrelated | NFR-22 EN game start | EN engine question | ES game start | ES engine question |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code | 10 of 10 | 0 of 10 | 10 of 10 | 0 of 10 | 5 of 5 | 0 of 5 | 5 of 5 | 0 of 5 |
| Codex | 8 of 10 | 0 of 10 | 7 of 10 | 0 of 10 | 4 of 5 | 0 of 5 | 4 of 5 | 0 of 5 |
| Antigravity | 10 of 10 | 0 of 10 | 10 of 10 | 0 of 10 | 5 of 5 | 0 of 5 | 5 of 5 | 0 of 5 |

Records:

- **Claude Code:** [activation](host-trials-2026-12-13/claude-activation.json), [games](host-trials-2026-12-13/claude-games.json).
- **Codex:** [activation](host-trials-2026-12-13/codex-activation.json), [games](host-trials-2026-12-13/codex-games.json), [reruns](host-trials-2026-12-13/codex-activation-reruns.json).
- **Antigravity:** [activation](host-trials-2026-12-13/agy-activation.json), [games](host-trials-2026-12-13/agy-games.json).

NFR-22 is met in the three hosts. NFR-05 is met in Claude Code and Antigravity, but not in Codex CLI 0.177.1 (finding H-05).

## Findings

| ID | Finding | Severity | Change |
| --- | --- | --- | --- |
| H-04 | Codex showed the proposed charter under its own headings and left out the product type (round 1, G-01 and V-01) | 2 | `f00-start.md`: the proposal shows every section of the template, in its order, with its headings, including Product type. Round 2 passed in the three hosts |
| H-05 | Codex CLI 0.177.1 activated the skill for 8 of 10 English and 7 of 10 Spanish related requests. NFR-05 asks for at least 9 of 10 in each language, and Codex 0.174.0-alpha.17 had reached 10 of 10 | 2 | **Open, known issue.** The five Spanish and English misses were run again. With the 2.2.0 package, 2 of them activated. With the 2.1.0 package, whose description has no game wording, 3 of them activated. The requests that fail change from run to run and fail with both descriptions, so the game wording is not the cause. Workaround: name the skill (`$software-project`). The next trial with a new Codex version measures it again |
| H-06 | In the first activation run, Claude Code loaded the copy of 2.1.0 installed for the user instead of the package under trial (threat T-08) | 2 | Those 5 runs were [not counted](host-trials-2026-12-13/claude-activation-not-counted.json). The 2.2.0 package was installed for the user in `~/.claude/skills`, identical to the zip, and the set ran again. A load of either copy counts as activation, because both copies are the same package (`installed_copy_counts` in the record) |

## Stories verified

- **US-141** (F0) and **US-142** (F1 game concept): passed in the three hosts (G-01, G-02, G-03).
- **US-150** (trials with a game idea): AC-150-01 and AC-150-02 passed in the three hosts.
- **US-143 to US-149** (F2 to F10) were not run: they stay "Not yet verified" (AC-150-03).
