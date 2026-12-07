# Phase plan

Each sprint is one project phase with no fixed dates (see [interview 01](../requirements/interview-01.md), answer 3). A sprint ends when its goal is met and its Definition of Done is satisfied. Solo adaptation: progress notes per working session replace the Daily Scrum; review and retrospective are solo reflections.

Task tracking: [backlog.csv](backlog.csv) (importable into any tracker), one GitHub issue per story and task ([issue-map.csv](issue-map.csv)), and the GitHub Project board.

## Definition of Done (whole project)

A story is done when:

1. Its package element (instructions, reference, template or script) is written in English and reviewed by the product owner.
2. Every acceptance criterion has a recorded check: an automated test for scripts, or a behavioural trial for assistant behaviour. The result was observed, not assumed.
3. The traceability matrix links the story to its requirements, design, package element, tests and result.
4. CI passes on the pull request: package validation, links and script tests.
5. Merged into `develop` through a reviewed pull request, with no branch deleted.
6. Security: the phase security checkpoint is recorded; scripts never execute text read from a project as instructions; no secret, token or personal data appears in the package, evals or fixtures.

## Sprint 0 — Requirements and setup

**Sprint Goal:** know exactly what skill v2 must do, written as specific, testable stories, with the repository ready to track the work.

| Item | Output | State |
| --- | --- | --- |
| Project charter | [project.md](../project.md) | Done, pending product owner review |
| Problem analysis and PDS | [problem.md](../requirements/problem.md) | Done, pending review |
| Interview with the product owner | [interview-01.md](../requirements/interview-01.md) | Done; D-01 decided, D-02 open (spike S1-08) |
| Product backlog | [backlog.md](../requirements/backlog.md), [stories/](../requirements/stories/) | 134 stories in scope, 402 criteria, 247 SP; 6 Won't; pending review |
| Initial traceability | [traceability.md](../traceability.md) | Story → criteria filled; other columns planned |
| Task export | [backlog.csv](backlog.csv), with the issue number of each story | Generated |
| Branches | `develop` and `docs/sprint-0-requirements` | Done; pushed |
| Records of v1.3.0 | Moved to [history/v1.3-development](../history/v1.3-development/) | Done |
| GitHub labels, milestones and issues | 22 labels, 3 milestones, 143 issues: Sprint 0 tracker #1, Sprint 1 tasks #2–#9, stories #10–#143 | Done |
| GitHub Project board | Project "software-project v2" | Pending: needs the `project` token scope |
| Ruleset for `main` and `develop` | "Protect main and develop": pull request required (0 approvals, solo developer), conversations resolved, no deletion, no force push | Done; required CI check added with US-100 |

**Definition of Done of Sprint 0:**
- every story has a card with a specific role, priority with reason, estimate, dependencies and at least three Given/When/Then criteria;
- no disguised epics;
- the backlog is approved by the product owner;
- tracking is set up.

### Progress notes

- **Session 1:**
  - **Interview and drafting.** Interview 01 held. The proposed 22 stories were rewritten into 125 specific stories, because the product owner asked that no epic be disguised as a story.
  - **Validation.** The cards were checked by a script: IDs unique and consecutive, at least three criteria per story, criteria numbered after their story, dependencies existing and acyclic.
  - **Priority review.** The backlog was reviewed with the skill's own rule (AC-26-03). Must stories held 64 % of the story points, so seven stories whose absence would not block the method were moved to Should: US-07, US-32, US-61, US-69, US-75, US-82 and US-96. Must now holds 59 %.
  - **Splitting.** Two stories still mixed several requirements and were split, keeping their IDs: US-94 kept the OWASP test cases, while the dependency audit (US-126) and the vulnerability scan (US-127) became stories of their own; US-92 kept the end-to-end journeys, and recovery and installation tests became US-128.
  - **Decision D-01 (option b).** The academic report and defence pack (US-108 to US-113) moved to Won't. Course-specific wording in criteria was generalised to clients and organisations.
  - **Security review.** Security appeared in 20 stories but mostly in passing, and real security work was concentrated in testing (US-94, US-126, US-127). That is the late-audit pattern of the Nexus AI retrospective. Epic E16 "Security by design" adds 12 stories (US-129 to US-140): a security checkpoint per phase, abuse scenarios, baseline security requirements, threat model, security in the Definition of Done, secure code review, deployment hardening, seed data and credentials, CI security gates, repository settings, pre-release audit and resistance to instructions hidden in project content.
  - **Second priority review.** After these changes Must held 62 % of the points. US-03, US-63 and US-65 moved to Should: GitHub issues are one optional tracker, because the CSV covers tracking. Must now holds 59.9 %.

## Sprint 1 — Design

**Sprint Goal:** decide how the skill is structured and how each story will be verified.

Planned outputs:
- requirements classified into FR, IR, BR and NFR, with sources;
- the complete traceability matrix up to design;
- the C4 context and container diagrams of the skill (host assistant, package, target project, GitHub, tracker);
- ADRs: phase architecture and progressive disclosure, language and ID localization, standard-library scripts, tracker neutrality;
- a domain model of project records, the sequence of an invocation, and the state diagram of a phase;
- a conversation prototype: a scripted example session for one idea, used as the "screens" of a conversational product;
- usability trials of the prototype by the product owner in several assistants;
- spike US-120 for Cursor.

## Sprint 2 — Implementation and CI

**Sprint Goal:** deliver skill v2.0.0 and prove that it works.

Planned outputs:
- the SKILL.md orchestrator, the references by topic, the templates and the scripts;
- unit tests of the scripts and a CI workflow;
- behavioural trials on Claude Code, Codex, Antigravity and Cursor;
- release 2.0.0;
- review, retrospective and the AI-use log.
