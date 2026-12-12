# E17 — Video game projects

Epic goal: a developer who starts a video game gets the same guided process, adapted where a game differs from a conventional application: concept, feel, performance per frame, playtests, engine, binary assets and engine builds. Origin: the product owner's question of 12 December 2026 on how the skill handles game creation and design ([ADR-0007](../../adr/0007-game-profile-as-cross-cutting-reference.md)).

## US-141 — Record that the product is a video game

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — every other game adaptation depends on it | 2 SP — charter field and two changed questions | US-01, US-02 | F0 |

**As a** developer starting a video game, **I want** the charter to record that the product is a video game, with genre, players and target platforms, **so that** every later phase adapts to a game without my asking again.

```gherkin
Scenario: AC-141-01 Game idea
  Given the invocation "a 2D platformer about a lighthouse keeper"
  When the skill asks its opening questions
  Then it asks about engine and target platforms instead of stack preference
  And about access to players for playtests instead of access to real users

Scenario: AC-141-02 Product type in the charter
  Given the developer accepted the defaults for a game
  When the charter is proposed
  Then it records the product type "video game" with genre, single player or multiplayer, and platforms

Scenario: AC-141-03 Product that is not a game
  Given the idea "an app to book the courts of my padel club"
  When the charter is proposed
  Then the product type is "software product"
  And no game section is read in any phase
```

## US-142 — Write a game concept instead of a problem statement

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — the concept guides every later decision | 3 SP — template and procedure | US-141 | F1 |

**As a** game developer, **I want** F1 to produce a game concept with pitch, three design pillars, target player, core loop, references and the first playable target, **so that** the team shares one vision and can reject features that do not fit it.

```gherkin
Scenario: AC-142-01 Concept proposed
  Given a game project in F1
  When the phase proposes its content
  Then it shows a pitch, three pillars P-01 to P-03, the target player, a core loop diagram and the first playable target with exclusions

Scenario: AC-142-02 Reference games
  Given the developer names a famous game as inspiration
  When the references are written
  Then they record which mechanic or mood is taken
  And no name, character, art, music or level of that game is copied

Scenario: AC-142-03 Fun as an assumption
  Given no playtest has been held
  When the design assumptions are written
  Then each one says it will be validated with a prototype or a playtest, and none is marked confirmed
```

## US-143 — Write playable acceptance criteria with tuning values

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — makes game stories testable | 2 SP — criterion pattern and pillar check | US-142 | F2 |

**As a** product owner of a game, **I want** criteria that name the input, the game state and the visible result, with tuning values marked proposed, **so that** a mechanic can be tested and tuned without guessing what "feels good" means.

```gherkin
Scenario: AC-143-01 Mechanic criterion
  Given the story "jump over gaps"
  When its criteria are written
  Then a criterion states the input, the state and the result, such as the height and time of the jump
  And the numbers are marked proposed tuning

Scenario: AC-143-02 Story outside the pillars
  Given a story that serves none of the design pillars
  When the backlog is proposed
  Then the skill asks whether to cut it

Scenario: AC-143-03 Online story
  Given a story where players trade items online
  When its criteria are written
  Then one abuse scenario covers forged input or another player's data
```

## US-144 — State frame time, memory and loading budgets per platform

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — performance is a product feature in games | 2 SP — requirement pattern | US-141 | F3 |

**As a** game developer, **I want** performance requirements per target platform on named reference hardware, with accessibility options as usability requirements, **so that** the game is measured against budgets I can profile.

```gherkin
Scenario: AC-144-01 Frame budget
  Given a game for desktop at 60 frames per second
  When the non-functional requirements are proposed
  Then one requirement states a frame time percentile, the resolution and the reference hardware, marked proposed

Scenario: AC-144-02 Accessibility
  Given a game with a gamepad and a keyboard
  When the usability requirements are proposed
  Then they include remappable controls, subtitles and signals that do not rely on colour alone, each with a check

Scenario: AC-144-03 Save data
  Given a game that saves progress
  When the information requirements are proposed
  Then the save data lists what is saved, when, and its format version
```

## US-145 — Design controls and feedback and plan playtests

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — feel and fun need their own design and evidence | 3 SP — controls map, feedback table, playtest variant | US-143 | F4 |

**As a** game designer, **I want** a controls map, the feedback of each action, a greybox prototype and a playtest plan with game measures, **so that** feel is designed and fun is validated with players instead of opinions.

```gherkin
Scenario: AC-145-01 Controls map
  Given a game playable with keyboard and gamepad
  When F4 proposes its content
  Then each action has its input per device and its context, and conflicting bindings are flagged

Scenario: AC-145-02 Playtest plan
  Given the vertical slice criteria
  When the playtest is planned
  Then it has 3 to 5 players of the target profile, tasks citing criteria, and the measures completed, time, retries per section, frustration points, fun from 1 to 5 and wants to play again

Scenario: AC-145-03 No session held
  Given no playtest session has taken place
  When the usability record is written
  Then the sessions stay planned and no finding is written
```

## US-146 — Decide the engine and the network authority with ADRs

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — the engine shapes the whole architecture | 2 SP — ADR guidance and C4 mapping | US-144 | F5 |

**As a** game developer, **I want** the engine and, for online play, the authority model decided in ADRs with alternatives, and the containers and components named in the engine's terms, **so that** the costliest decisions are explicit and reviewable.

```gherkin
Scenario: AC-146-01 Engine ADR
  Given a game project in F5
  When the decisions are proposed
  Then the first ADR compares at least two engines by team knowledge, platforms, licence terms and pipeline

Scenario: AC-146-02 Online game
  Given a game with online multiplayer
  When the architecture is proposed
  Then an ADR chooses the authority model and states its cheating and cost consequences
  And the threat model covers what the client is trusted with

Scenario: AC-146-03 Game flow
  Given the game has menus, play, pause and game over
  When the models are proposed
  Then a state machine of the game flow is included
```

## US-147 — Prepare the repository for binary assets and their licences

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — binary assets break a plain Git setup | 2 SP — LFS, ignore rules, licence register | US-146 | F7 |

**As a** game developer, **I want** Git LFS rules, file locking, ignore rules for the engine's generated folders and a licence register for third-party assets, **so that** the repository stays usable and every asset can be shipped legally.

```gherkin
Scenario: AC-147-01 Binary assets
  Given a game repository in F7
  When the repository files are proposed
  Then `.gitattributes` tracks the binary asset formats with Git LFS
  And the storage limit of the host is stated

Scenario: AC-147-02 Third-party asset
  Given a music track downloaded from an asset site
  When it is added to the project
  Then the licence register records author, source, licence, attribution text and where it is used

Scenario: AC-147-03 Generated folders
  Given the engine creates cache and build folders
  When `.gitignore` is proposed
  Then those folders and the local editor settings are ignored
```

## US-148 — Verify performance with profiling and validate with playtests

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — evidence for budgets and fun | 2 SP — evidence rules | US-144, US-145 | F9 |

**As a** game developer, **I want** performance evidence from profiling captures against the budgets and validation from held playtests, **so that** "it runs well" and "it is fun" are claims with evidence.

```gherkin
Scenario: AC-148-01 Profiling evidence
  Given a frame time budget on reference hardware
  When its test result is recorded
  Then it names the capture tool, build configuration, version, scene and measured percentiles

Scenario: AC-148-02 Playtest not held
  Given a playtest that was planned but not held
  When the verification matrix is updated
  Then its tasks show "planned" and no result

Scenario: AC-148-03 Server load
  Given a single-player game without servers
  When the test plan is proposed
  Then the load test level is marked not applicable with the reason
```

## US-149 — Build and deliver game builds through CI

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — useful once builds are frequent | 2 SP — runner options and store rules | US-147 | F10 |

**As a** game developer, **I want** a CI plan that runs where the engine is available, keeps builds per platform with a checksum and treats each store upload as a confirmed external action, **so that** playtest and release builds are repeatable and safe.

```gherkin
Scenario: AC-149-01 Engine not available in hosted CI
  Given an engine that cannot run on hosted runners
  When the workflow is proposed
  Then CI runs the tests that do not need the engine
  And the limitation and the machine that builds are recorded

Scenario: AC-149-02 Store upload
  Given a build ready for a distribution page
  When the upload is proposed
  Then the exact list is confirmed first and the store credentials are named only by their variable

Scenario: AC-149-03 Shipping build
  Given a shipping build configuration
  When the release checklist is proposed
  Then it checks that debug commands and cheats are absent
```

## US-150 — Run trials with a game idea on each assistant

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — no adaptation is verified without trials | 3 SP — scenarios and records | US-141, US-142 | All |

**As a** maintainer, **I want** scripted trials that start a game project and run the adapted phases on each supported assistant, **so that** the game profile is marked verified only with recorded evidence.

```gherkin
Scenario: AC-150-01 Game start trial
  Given the packaged skill in a supported assistant
  When a trial starts with a game idea
  Then the record shows the changed questions and the product type in the proposed charter

Scenario: AC-150-02 Non-game trial
  Given the same package
  When a trial starts with an idea that is not a game
  Then the record shows that no game section was read

Scenario: AC-150-03 Trial not run
  Given an assistant where the trials have not run
  When the verification record is updated
  Then the game stories for that assistant stay "Not yet verified"
```
