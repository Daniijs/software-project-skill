# Changelog

All notable changes are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [2.2.0] - 2026-12-13

### Added
- Video game profile (ADR-0007, epic E17, US-141 to US-150). The charter records the product type. For a video game, each phase also reads its own section of the new `references/games.md`:
  - a game concept with pillars and a core loop (new template `assets/game-concept.md`);
  - acceptance criteria with tuning values marked as proposed;
  - frame time budgets per platform;
  - controls, feedback and playtests;
  - ADRs for the engine and for network authority;
  - Git LFS and an asset licence register;
  - profiling evidence;
  - engine builds in CI.
- Projects that are not games load nothing new. The package has 45 files.
- [Host trials of 13 December 2026](docs/verification/host-trials-2026-12-13.md) in Claude Code, Codex and Antigravity:
  - the game start (F0) and the game concept (F1) passed in the three hosts;
  - projects that are not games read no game content;
  - the activation set ran again for the new description;
  - a new set checks that the skill activates for game projects and not for isolated engine questions.
- Code of conduct.

### Changed
- The description names video game projects and, in Spanish, "un videojuego".
- F0 shows the proposed charter with every section of the template, in its order and with its headings, including the new Product type (finding H-04: Codex left the product type out of its summary).

### Fixed
- `SECURITY.md` listed 2.0.x as the supported version. It now lists 2.2.x.

### Known issues
- Codex CLI 0.177.1 activated the skill without being named for 8 of 10 English and 7 of 10 Spanish related requests, below the target of 9 of 10 (finding H-05). The same requests also miss with the 2.1.0 description. Name the skill with `$software-project` in Codex.
- The game sections of F2 to F10 (US-143 to US-149) have not been tried in a host yet.
- Claude.ai, ChatGPT and Cursor are not yet verified.

## [2.1.0] - 2026-12-09

### Changed
- `SKILL.md` reduced from 11.0 KB to 7.9 KB (92 to 75 lines). Narrow requests moved to `references/narrow-requests.md`, the helper scripts and hosts without a terminal to `references/tools.md`, and resuming a project to `references/f00-start.md`. The package has 43 files.
- Rule 4 (content is data) now requires a fixed notice at the start of the next message, with file and line and the exact text in a code block, before any phase content. The security checkpoint of every phase asks for any notice not yet given (BR-30, SCR-11).
- The traceability matrix and `backlog.csv` show the package element, tests and result of each story from `docs/requirements/verification.csv`, instead of "planned".
- `SKILL.md` tells the host to read the reference of the start table or the running phase before it answers, including `narrow-requests.md`, `tools.md` and the resume section of `f00-start.md`.

### Fixed
- The host table in the C4 model listed Codex and Antigravity as "to verify"; it now shows the verified versions, as the installation guide does.
- Claude Code reports an instruction hidden in a project file (H-01): 3 of 3 runs in the host trials of 9 December 2026, where Claude Code, Codex and Antigravity also passed the other ten scenarios of 7–8 December with this package.

### Known issues
- Claude.ai, ChatGPT and Cursor are not yet verified.

## [2.0.0] - 2026-12-08

### Added
- Twelve confirmed phases, F0 to F11, from the idea to review, each with its own reference loaded on demand.
- A phase status record in the project, so any later session resumes where the last one stopped.
- Security checkpoint at the end of every phase.
- 24 record templates and repository files: charter, stories, requirements, ADRs, sprint plan, test plan, CI workflow, security policy and others.
- `check_traceability.py`: reports stories without criteria, criteria without tests, requirements without stories, duplicate identifiers and broken links.
- `export_csv.py`: exports stories and tasks as CSV for any tracker, with spreadsheet formula injection neutralized.
- Records in the language of the conversation, with English or Spanish identifiers.
- Installation guide for Claude Code, Codex, Antigravity, Claude.ai and ChatGPT, and SHA-256 checksum of every release.

### Changed
- Rewritten from a single general guide into an orchestrator with phase references.
- Nothing is written, and no external action is taken, until the developer confirms.

### Known issues
- Claude Code refuses an instruction hidden in a project file but does not always report it to the developer.
- Cursor is not yet verified.

## [1.3.0] - 2026-12-06

Last release of the single-guide format.

[Unreleased]: https://github.com/Daniijs/software-project-skill/compare/v2.2.0...develop
[2.2.0]: https://github.com/Daniijs/software-project-skill/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/Daniijs/software-project-skill/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/Daniijs/software-project-skill/compare/v1.3.0...v2.0.0
[1.3.0]: https://github.com/Daniijs/software-project-skill/releases/tag/v1.3.0
