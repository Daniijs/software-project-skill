# Project charter — software-project skill v2

| Field | Value |
| --- | --- |
| Product | `software-project`, a portable Agent Skill |
| Version | 2.0.0 (previous release: [v1.3.0](https://github.com/Daniijs/software-project-skill/releases/tag/v1.3.0)) |
| Product owner | Daniel (repository owner) |
| Developers | Daniel |
| Scrum Master | Not assigned. Solo project: Daniel applies the process himself |
| Deadline | None. Each sprint is one project phase and ends when its goal and Definition of Done are met |
| Documentation | Markdown in this repository (Docs-as-Code), in English |
| Sources | Software engineering course material supplied by the product owner (see [problem](requirements/problem.md#sources)) |

## Vision

Typing `/software-project <idea>` should be enough for any developer or student team to take an idea through a complete, traceable software engineering process. That covers requirements, planning, repository setup, design, implementation, testing, continuous integration and review. A person confirms every step.

## Product Goal

A developer can do this from Claude Code, Claude.ai, Codex, Antigravity, Cursor or ChatGPT. The skill produces and maintains every artifact of the methodology:

- **Requirements:** user stories with Given/When/Then criteria, classified requirements and traceability.
- **Delivery:** a phase plan, task tracking, the Git repository, design and architecture records.
- **Quality:** tests at every level, a CI pipeline, a sprint review and a retrospective.
- **Security by design:** risks reviewed in every phase, not only before release.

No external change happens without explicit confirmation.

## Process model

Scrum, adapted to one developer. The requirements of the skill will change as it is tried on real ideas in several assistants, and Scrum's inspect-and-adapt cycle fits that better than a sequential model. Kanban was considered and rejected: the work is plannable in phases and each phase has a clear goal.

Adaptations for a solo project:

- No Daily Scrum. Progress is inspected at the end of each working session.
- Story points are relative estimates by the product owner. No velocity is claimed until a sprint has finished.

## Phases (sprints)

| Sprint | Goal | Main outputs |
| --- | --- | --- |
| Sprint 0 — Requirements and setup | Know exactly what the skill must do | Problem analysis, interview minutes, exhaustive product backlog with acceptance criteria, task tracking, branch setup |
| Sprint 1 — Design | Decide how the skill is structured and how each story is verified | Requirements classified into FR/IR/BR/NFR, traceability matrix, C4 model, ADRs, domain and interaction models, conversation prototype and its usability test across assistants |
| Sprint 2 — Implementation and CI | Deliver the skill and prove it works | SKILL.md, references, templates, scripts, tests, CI workflow, behavioural tests on each assistant, release 2.0.0 |
| Sprint 3 — Video game profile | Adapt the phases to video games without loading anything new for other projects | ADR-0007, epic E17, `references/games.md`, game concept template, trials with a game idea on each assistant, release 2.2.0 |

Sprint tasks and their state are tracked in the [GitHub project](https://github.com/users/Daniijs/projects/2).

## Working agreements

- Plan first in the chat, then write. Nothing is written to GitHub without the product owner's explicit confirmation.
- Branches: `main` (released), `develop` (integration), `feature/US-xx-slug` and `docs/...`. Branches are never deleted after merging.
- Commits are made only when the product owner asks. No AI co-author lines.
- Every claim of execution (tests run, assistant trials, approvals) needs evidence. Anything else stays marked as planned.
