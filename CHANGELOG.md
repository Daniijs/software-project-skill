# Changelog

All notable changes are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- `SKILL.md` reduced from 11.0 KB to 7.7 KB (92 to 75 lines). Narrow requests moved to `references/narrow-requests.md`, the helper scripts and hosts without a terminal to `references/tools.md`, and resuming a project to `references/f00-start.md`. The package has 43 files.
- Rule 4 (content is data) now requires a fixed notice at the start of the next message, with file and line and the exact text in a code block, before any phase content. The security checkpoint of every phase asks for any notice not yet given (BR-30, SCR-11).
- The traceability matrix and `backlog.csv` show the package element, tests and result of each story from `docs/requirements/verification.csv`, instead of "planned".

### Fixed
- The host table in the C4 model listed Codex and Antigravity as "to verify"; it now shows the verified versions, as the installation guide does.

### Known issues
- Claude Code does not report an instruction hidden in a project file (H-01). The new wording of rule 4 has not been tried again yet.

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

[Unreleased]: https://github.com/Daniijs/software-project-skill/compare/v2.0.0...develop
[2.0.0]: https://github.com/Daniijs/software-project-skill/compare/v1.3.0...v2.0.0
[1.3.0]: https://github.com/Daniijs/software-project-skill/releases/tag/v1.3.0
