# Video game projects

Read this file only when the idea is a video game or the charter records the product type "video game". Each phase reads its own section here after its phase reference. The phase reference still applies; a section changes or adds only what it states. Engine-specific steps, such as editor menus, build commands or plugin names, come from the engine's documentation or from an engine skill or connector the host offers.

## F0 Start

- Record in the charter: product type "video game", genre, single player or multiplayer, and target platforms.
- In the five questions, ask "Engine and target platforms" instead of "Stack preference", with the default "None yet: the engine is decided in F5 with an ADR; desktop first, single player". Ask "Access to players for playtests" instead of "Access to real users", with the default "Friends or classmates from F4; until then, design assumptions".
- The Product Goal is observed with players, for example "five playtesters finish the first level in under 15 minutes and three of them want to play again" (proposed).

## F1 Game concept

Write a game concept instead of the real and technical problems, with [the game concept template](../assets/game-concept.md), by default in `docs/requirements/game-concept.md`:

- **Pitch:** one sentence with genre, player fantasy and the hook that sets the game apart.
- **Design pillars:** three short statements used to accept or reject features ("every fight is readable in one second").
- **Target player:** who plays, on which device, and how long a session lasts.
- **Core loop:** a Mermaid flowchart of what the player does every few seconds, every few minutes and every session, and how progression rewards it.
- **References:** games that inspire a mechanic or a mood, and what is taken from each. Names, characters, art, music and levels of other games are never copied.
- **Scope:** the first playable target, usually a vertical slice (one level that shows the core loop at final quality), and exclusions with their reasons.

Stakeholders are players, the team roles (design, art, programming, audio), stores or platform holders, and the client of a commission; conflicts stay open questions. Fun cannot be measured in an interview: design assumptions A-nn are validated with a paper or greybox prototype and a playtest. Interviews still serve for a client or for players' habits.

## F2 Backlog

- Stories are written for the player. Designer or artist roles appear only in stories about tools and pipelines.
- Epics follow mechanics and systems (movement, combat, progression, menus, saving, audio) and content (levels, characters).
- Acceptance criteria name the input, the game state and the visible or audible result: "Given the character is on the ground, when jump is pressed, then it reaches 2 m in 0.4 s (proposed tuning)". A tuning value without playtest evidence is marked proposed.
- Each story names the pillar it serves. A story that serves no pillar prompts the question whether to cut it.
- A content item (a level, a set of characters) is done when it is in a build, within its budget, and every third-party asset in it is licensed.
- Online play, accounts, shared saves and purchases get abuse scenarios: forged input, tampered saves, another player's data.

## F3 Requirements

- Game rules (damage, scoring, economy, difficulty) are business rules with a balance table of proposed values.
- Information requirements cover save data (what, when, format version and migration) and settings.
- Performance is stated per target platform on named reference hardware: frame time percentile ("p99 frame time below 16.7 ms at 1080p, proposed"), peak memory, time to the first playable frame, input latency, build size and minimum specification.
- Usability includes accessibility, each with a check: remappable controls, subtitles and their size, signals that do not rely on colour alone, difficulty or assist options.
- Compatibility lists input devices (keyboard and mouse, gamepad, touch) and platforms.

## F4 Interaction and game feel

- The navigation map covers menus, HUD and screens as in F4.
- **Controls map:** each action with its input per device and the context where it applies; conflicting bindings are flagged.
- **Feedback:** for each player action, the visual, audio and haptic response and how fast it starts; the camera behaviour; the HUD information the player needs at each moment.
- **Prototype:** a greybox of the vertical slice with placeholder art, or a paper prototype for rules and economy.
- **Evaluation:** Nielsen's heuristics apply to menus and HUD. Gameplay is judged by playtests, never by a heuristic review alone.
- **Playtests:** 3 to 5 players of the target profile, tasks taken from criteria ("finish level 1 — AC-12-02"), and these measures: completed, time, deaths or retries per section, frustration points observed, fun from 1 to 5, and whether they want to play again. Use the playtest variant of [the usability template](../assets/usability.md). Players are identified by code; a player under the age of consent takes part only with a guardian's consent.

## F5 Architecture

- The first ADR chooses the engine, a framework or a custom engine. Compare at least two by team knowledge, target platforms, licence and royalty terms, art pipeline and language. Then decide the scripting approach, and for online play the network authority model (server-authoritative, listen server, peer to peer, lockstep) with its cost and cheating consequences.
- Containers are the game client per platform, a dedicated server and backend services when online, and platform services (store, achievements, cloud saves) as external systems. Components follow the engine's structure, such as actors and components, scenes and nodes, or an entity component system.
- Keep the domain model of game entities and rules; a note may name the engine class each entity extends. Add a state machine for the game flow (boot, menu, play, pause, game over) and one for each complex entity.

## F6 Planning

- Every sprint ends with a playable build that shows its goal, and the review plays it.
- Art, audio and level tasks are planned in the sprint of the code that uses them.
- Milestones may map to sprints: prototype, vertical slice, alpha (all features), beta (all content), release candidate.
- The Definition of Done adds: works in a build and not only in the editor, stays within its frame and memory budgets, every third-party asset licensed and credited.

## F7 Repository

- With Git, track binary assets (textures, models, audio, the engine's asset formats) with Git LFS through `.gitattributes`, and state the storage limit of the host. Lock files that cannot be merged before editing them.
- Ignore the engine's generated folders: build output, caches, intermediate and saved data, local editor settings.
- Keep an asset licence register, by default `docs/design/asset-licences.md`: asset, author, source, licence, attribution text and where it is used. The credits screen comes from it.
- With another version control system, record it in an ADR and use its own equivalents for large binary files, file locking and ignore rules; the rest of the phase applies.

## F8 Implementation

- Keep rules and formulas in code that can be tested without running the engine, where the engine allows it; the code that binds them to the engine stays thin.
- Tuning values live in data (data assets, tables, configuration), not in code, each linked to its criterion.

## F9 Verification

- Unit tests cover rules and formulas; the engine's automation tests cover gameplay sequences where it has them; manual cases cover feel.
- Performance evidence is a profiling capture on the reference hardware of each platform, compared with the F3 budgets. Record the tool, build configuration, version, scene and the measured percentiles. A long session checks for memory leaks.
- Playtests are the validation. A playtest not held stays planned and has no findings.
- Each target platform and input device is tested. Load tests apply only to online servers.

## F10 Delivery

- A build needs the engine: a self-hosted runner or a container image with the engine, with a cache. If the engine cannot run in CI, CI runs the tests that do not need it, and the build runs on a machine with the engine; record this as a limitation.
- Artifacts are kept per platform and build configuration, versioned and with a checksum. Shipping builds contain no debug commands or cheats.
- Environments are local, playtest builds and the store. Each upload to a store or distribution page is an external action confirmed with its exact list. Store credentials and signing keys are secrets named by their variable.
- Store page, age rating and platform requirements are release tasks.

## F11 Review

The review plays the sprint build. Playtest findings update the backlog, the tuning values and their criteria.

## Security questions for games

Ask these with the checkpoint of the phase in [security.md](security.md):

| Phase | Questions |
| --- | --- |
| F0 | Does the game have accounts, purchases, chat or players under the age of consent? Which age rating applies? |
| F2 | Can a player forge input, tamper with a save or see another player's data? |
| F5 | What is the client trusted with? Who has authority over the game state? Are online saves checked? |
| F7 | Does every third-party asset have a licence entry? Are store or signing keys out of the repository? |
| F10 | Are store credentials and signing keys secrets? Is the shipping build free of debug commands and cheats? |

## Quality checks

- Every story serves a pillar or carries the question whether to cut it.
- Every tuning value stays proposed until a playtest supports it.
- Every performance budget names its platform and reference hardware.
- No playtest finding exists without a held session.
- Every third-party asset has a licence entry.
