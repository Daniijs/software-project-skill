# Problem analysis

## Real problem

Starting a software project the right way takes a lot of method work before the first useful line of code:

- user stories with acceptance criteria and classified requirements;
- a phase plan, a task board and a protected repository;
- architecture records and a test strategy;
- a CI pipeline.

The product owner did all of this by hand during a university software engineering project (Nexus AI, 2026). It took weeks. Every AI assistant he used produced it in a different shape and depth, and he had to correct each one again and again.

Release v1.3.0 of this skill was written with one assistant. It is a sound general engineering guide, but it deliberately left out most of the concrete method. Its text never mentions Git hosting, task tracking, Gherkin, CI workflows, test levels by name, diagrams as code or usability heuristics (see [v1.3 curriculum map](../history/v1.3-development/curriculum-map.md), "Adaptations and source limits"). So an invocation with an idea cannot yet produce what the product owner needs.

**Who struggles:** developers and student teams starting a project with an AI assistant.

**Current workaround:** writing long prompts every time, or copying documents from a previous project.

**Observable improvement:** one command with an idea produces, phase by phase and with confirmations, the same complete and consistent set of artifacts in any assistant.

## Technical problem

Build a portable instruction package that follows the open Agent Skills format (a `SKILL.md` with metadata plus optional `references/`, `assets/` and `scripts/`). It must:

- load only the instructions needed for the current phase (progressive disclosure);
- guide the assistant through phases with explicit human checkpoints;
- contain the full engineering method: requirements analysis, modelling, design, verification, Scrum and DevOps;
- provide copyable templates and dependency-free helper scripts;
- behave the same way in every supported assistant, while adapting to what each host can do (with or without a terminal, with or without GitHub CLI).

## Product Design Specification

| Section | Specification |
| --- | --- |
| Function | Receive an idea or an existing repository, then run phases F0–F11: start, problem and elicitation, backlog, requirements, UX, architecture and models, planning, repository, implementation, testing, CI/CD, review. Each phase proposes, waits for confirmation, writes artifacts and reports the next step. Narrow requests (a bug fix, one feature) use a proportionate subset |
| Environment — software | Hosts: Claude Code, Claude.ai, Codex, Antigravity, Cursor, ChatGPT. Helper scripts in Python 3.9+ with the standard library only. GitHub CLI (`gh`) used when available. Diagrams in Mermaid |
| Environment — hardware | Whatever runs the host assistant. No server, database or network service of its own |
| Environment — users | Developers and student teams, from beginners in a software engineering course to professionals. Any conversation language |
| Security | Security is designed in from the first phase: abuse scenarios in stories, baseline security requirements, a threat model, secure review, hardened deployment and an audit before each major release (epic E16). The skill itself never asks for, stores or prints secrets. No change to a remote repository, board or deployment without explicit confirmation. Never deletes branches or force-pushes. Generated configuration uses example values only |
| Quality and reliability | Same phase outputs across hosts for the same idea. `SKILL.md` under 500 lines. Every referenced file exists in the package |
| Testing | Unit tests for helper scripts, a CI workflow that validates the package, and behavioural trials run by the product owner on each assistant |
| Standards | Agent Skills format; Scrum Guide terms; C4 model; ADR format; Gherkin; ISO/IEC 25010 quality model; semantic versioning |
| Maintenance | Releases on GitHub with notes. Installed copies are replaced by the released package |

## Stakeholders and actors

| Stakeholder | Need | Conflicts or risks |
| --- | --- | --- |
| Developer (student or professional) | Go from an idea to a well-engineered project quickly, in their own assistant | Wants speed; the method asks for confirmations and documents |
| Product owner of a generated project | Understand and order scope, and decide when a story is done | Can be the same person as the developer |
| Scrum Master or team facilitator | Plan phases, keep the board honest, run the review and retrospective | Absent in solo projects |
| UX designer | Map navigation, prototype and validate with users | Irrelevant for CLIs and libraries |
| Tester / QA | Derive cases from the criteria, plan every test level and record evidence | Pressure to report "done" without evidence |
| Code reviewer | Review pull requests against the story and its criteria | — |
| Skill maintainer (Daniel) | Keep the package correct, portable and tested | Limited time; tests the skill himself on each assistant |
| Host assistant | Load only the instructions it needs and know which tools it may use | Not a user: it never appears as the role of a user story |

## Scope

**In scope for v2.0.0:**
- the complete method for a new project, phases F0–F11;
- proportionate routing for narrow requests on existing projects;
- tool-agnostic task tracking (CSV and GitHub issues and Projects);
- GitHub repository setup;
- tests at all levels, CI/CD and review;
- the AI-use log;
- installation on six hosts.

## Exclusions

- Building the user's application without authorization. The skill plans and records; implementation needs an explicit request.
- Creating tasks through the APIs of a specific tracker (Microsoft Planner, Jira, Trello). The skill exports CSV and uses GitHub, which the user can import or replicate anywhere.
- Making a tracker mandatory. Task tracking is a practice, not a product.
- Generating a complete high-fidelity prototype by itself. The skill guides it, and can create frames when a design-tool connector is available.
- Replacing a real client interview. Simulated input is always labelled as an assumption.
- An academic report, defence or rubric pack (decision D-01 in [interview 01](interview-01.md)). The records the skill maintains are enough to write any report from them.
- Course-specific rules (repository names, grading weights, an institution's submission rules) as defaults.

## Sources

The method comes from the course material supplied by the product owner:

| Area | Material |
| --- | --- |
| Theory | Topics 1 (introduction), 2 (development process), 3 (requirements analysis), 4 (modelling), 5 (system design) and 6 (testing) |
| Sprint assignments | Sprint 0 (requirements and setup), Sprint 1 (design, prototype and C4), Sprint 2 (implementation and CI) |
| Seminars | Scrum, DevOps and CI/CD, AI agents, vibe coding |
| Testing seminars | Black-box and white-box, unit, integration, system and performance testing |

It also uses the product owner's experience in the Nexus AI project and the v1.3.0 package. The material is not redistributed. The skill contains original wording of its engineering practices.
