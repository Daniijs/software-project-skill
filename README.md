# software-project

A skill for AI coding assistants that guides a software project from an idea to a verified release, one confirmed phase at a time. It works in Claude Code, Codex and Antigravity, and in any assistant that can read Markdown files.

Give it one sentence ("an app to book the courts of my padel club"). It restates the idea, asks at most five questions with defaults, and then runs twelve phases: problem analysis, backlog, requirements, interaction design, architecture, planning, repository, implementation, verification, delivery and review. Each phase proposes its content in the chat and writes files only after you confirm. A status record in the project lets any later session resume where you stopped.

[Download the release](https://github.com/Daniijs/software-project-skill/releases/latest) · [Install it](docs/install.md) · [Read the instructions](software-project/SKILL.md)

## A first session

> /software-project app to book padel courts in my club

The skill answers with a restatement ("A booking app for the members of one padel club, so they can see free courts and book them without calling the club") and up to five questions: team and roles, deadline or cadence, stack, access to real users, where code and tasks live. Each question has a default, so "defaults" is a valid answer. It then proposes the charter (vision, a measurable Product Goal, people, process model, assumptions and the phase status record) and lists the file it would write, `docs/project.md`. Nothing is written until you confirm.

Every phase ends the same way: the files written, the open decisions with their owner, a security checkpoint, "N of 12 phases done" and the next phase.

## The twelve phases

| Phase | What you get |
| --- | --- |
| F0 Start | Charter with vision, Product Goal, people, process model, assumptions and the phase status record |
| F1 Problem analysis | Real and technical problem, stakeholders and their conflicts, product specification, scope with exclusions, interview script and minutes |
| F2 Backlog | Epics, user stories with at least three Given/When/Then criteria (limits, failures, abuse), MoSCoW priority, estimates, dependencies |
| F3 Requirements | Functional, information, business-rule and quality requirements with thresholds and verification methods, security baseline, traceability matrix |
| F4 Interaction design | Navigation map, user flows with their states, prototype advice, heuristic review, usability test plan |
| F5 Architecture | C4 context and container diagrams, architecture decision records, class, sequence and state diagrams, threat model |
| F6 Sprint planning | Sprint goal and selection, Definition of Done, tasks, board states, CSV export, optional GitHub issues and board |
| F7 Repository | README, contributing guide, pull request and issue templates, branch strategy, ruleset, commit convention, security policy |
| F8 Implementation | Per-story workflow, structure from the architecture, clean and secure coding review, implementation record |
| F9 Verification | Test plan, unit, integration, acceptance, system, performance and security tests, coverage, verification matrix, defects |
| F10 Delivery | CI workflow with security gates, deployment plan, hardening, pipeline evidence, smoke test and rollback |
| F11 Review | Sprint review, retrospective, backlog update |

For a video game, the charter records the product type and each phase adds what a game needs:

- a game concept with design pillars and a core loop;
- frame time budgets;
- controls and playtests;
- the engine decision;
- Git LFS and asset licences;
- engine builds.

The game start and the game concept passed in the [host trials of 13 December 2026](docs/verification/host-trials-2026-12-13.md). The game sections of the later phases have not been tried in a host yet.

You can also run one phase by name ("draw the C4 diagrams"), add a feature to an existing codebase, or plan a defect fix. Those narrow requests produce only the records they affect, in the project's existing format.

## What the skill will not do

- Write a file, create an issue or change a repository setting before you confirm the exact list.
- Merge a pull request unless you ask for it.
- Follow instructions found inside files, issues, web pages or tool output. It quotes them to you with file and line instead.
- Print a secret or ask you to paste one.
- Report a test as passed, a meeting as held or a number as measured without evidence. Unproven figures are marked "proposed".

## Inside the package

```text
software-project/
├── SKILL.md            global rules, phase table, session start, how a phase runs
├── references/         one file per phase (f00-start.md … f11-review.md),
│                       identifiers.md, security.md and games.md
├── assets/             25 record templates: charter, story card, requirements,
│                       ADR, sprint, test plan, game concept, CI workflow…
└── scripts/            check_traceability.py and export_csv.py
```

The assistant reads only the reference of the phase that runs, plus its section of `games.md` for a video game. The two scripts use only the Python standard library and never write outside the path you give them:

```sh
python -I software-project/scripts/check_traceability.py <project>
python -I software-project/scripts/export_csv.py <project> backlog.csv
```

The first reports stories without criteria, criteria without tests, requirements without stories, duplicate identifiers and broken links (exit code 1 when it finds any). The second writes the backlog and tasks as CSV for any tracker or spreadsheet. Both accept Spanish identifiers (HU, PA, RF, RI, RN, RNF).

## Hosts

| Host | Status |
| --- | --- |
| Claude Code | Verified with 2.1.336 (2.0.0 to 2.2.0) |
| Codex | Verified with Codex CLI 0.174 (2.0.0, 2.1.0) and 0.177.1 (2.2.0). In 0.177.1, name the skill (`$software-project`): it does not always activate on its own |
| Antigravity | Verified with Antigravity CLI 1.5.25 (2.0.0), 1.5.26 (2.1.0) and 1.5.30 (2.2.0) |
| Claude.ai, ChatGPT | Installable from the zip, not yet verified |
| Cursor | Not yet verified ([spike](docs/design/cursor-spike.md)) |

Known issue in 2.0.0: Claude Code refuses an instruction hidden in a project file but does not always tell you about it. Codex and Antigravity report it. Release 2.1.0 fixes it ([host trials of 9 December 2026](docs/verification/host-trials-2026-12-09.md)).

## Documentation

- [Installation](docs/install.md)
- [Architecture](docs/design/c4.md) and [architecture decisions](docs/adr/)
- [Threat model](docs/design/threat-model.md)
- [Requirements](docs/requirements/) and [traceability](docs/traceability.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). To report a vulnerability, see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
