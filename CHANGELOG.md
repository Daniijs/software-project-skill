# Changelog

All notable changes are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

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
