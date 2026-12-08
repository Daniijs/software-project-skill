# Phase plan

Each sprint is one project phase with no fixed dates (see [interview 01](../requirements/interview-01.md), answer 3). A sprint ends when its goal is met and its Definition of Done is satisfied. Solo adaptation: progress notes per working session replace the Daily Scrum; review and retrospective are solo reflections.

Task tracking: [backlog.csv](backlog.csv) (importable into any tracker), one GitHub issue per story and task ([issue-map.csv](issue-map.csv)), and the [GitHub Project board](https://github.com/users/Daniijs/projects/2).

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
| Project charter | [project.md](../project.md) | Done; reviewed and merged by the product owner (#144) |
| Problem analysis and PDS | [problem.md](../requirements/problem.md) | Done; reviewed and merged (#144) |
| Interview with the product owner | [interview-01.md](../requirements/interview-01.md) | Done; D-01 decided; D-02 decided after spike S1-08 |
| Product backlog | [backlog.md](../requirements/backlog.md), [stories/](../requirements/stories/) | 134 stories in scope, 402 criteria, 247 SP; 6 Won't; reviewed and merged (#144) |
| Initial traceability | [traceability.md](../traceability.md) | Story → criteria filled in Sprint 0; the requirements and design columns were filled in Sprint 1 |
| Task export | [backlog.csv](backlog.csv), with the issue number of each story | Generated |
| Branches | `develop` and `docs/sprint-0-requirements` | Done; pushed |
| Records of v1.3.0 | Moved to [history/v1.3-development](../history/v1.3-development/) | Done |
| GitHub labels, milestones and issues | 22 labels, 3 milestones, 143 issues: Sprint 0 tracker #1, Sprint 1 tasks #2–#9, stories #10–#143 | Done |
| GitHub Project board | [Project "software-project v2"](https://github.com/users/Daniijs/projects/2) | Done 2026-12-07: 143 items with status, priority and estimate |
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

| Task | Issue | Output | State |
| --- | --- | --- | --- |
| S1-01 Classify requirements into FR, IR, BR and NFR | [#2](https://github.com/Daniijs/software-project-skill/issues/2) | [functional.md](../requirements/functional.md), [information.md](../requirements/information.md), [business-rules.md](../requirements/business-rules.md), [non-functional.md](../requirements/non-functional.md); requirements column of the [traceability matrix](../traceability.md) | Done (merged in #145) |
| S1-02 C4 context and container diagrams of the skill (developer, host assistant, package, target project, GitHub, tracker) | [#3](https://github.com/Daniijs/software-project-skill/issues/3) | [c4.md](../design/c4.md) | Done (merged in #146) |
| S1-03 ADRs: phase architecture and progressive disclosure, language and identifier localization, standard-library scripts, tracker neutrality, security checkpoints in every phase | [#4](https://github.com/Daniijs/software-project-skill/issues/4) | [docs/adr](../adr/README.md): ADR-0001 to ADR-0006 | Done (merged in #146) |
| S1-04 Domain model of project records, sequence of an invocation, state diagram of a phase | [#5](https://github.com/Daniijs/software-project-skill/issues/5) | [models.md](../design/models.md) | Done (merged in #146) |
| S1-05 Conversation prototype: a scripted example session for one idea, used as the "screens" of a conversational product | [#6](https://github.com/Daniijs/software-project-skill/issues/6) | [conversation-prototype.md](../design/conversation-prototype.md); prototype skill in [evals/prototype](../../evals/prototype/) | Done (merged in #146) |
| S1-06 Usability trials of the prototype by the product owner in several assistants | [#7](https://github.com/Daniijs/software-project-skill/issues/7) | [usability-trials.md](../design/usability-trials.md); raw results in [evals/prototype/results](../../evals/prototype/results/) | Done (merged in #146). Session P1 run on 2026-12-07 at the product owner's request; sessions with people P2 to P5 in Sprint 2 |
| S1-07 Threat model of the skill itself (US-132 applied to the skill) | [#8](https://github.com/Daniijs/software-project-skill/issues/8) | [threat-model.md](../design/threat-model.md); NFR-18 to NFR-20 | Done (merged in #146) |
| S1-08 Spike D-02: how Cursor discovers and invokes skills (US-120) | [#9](https://github.com/Daniijs/software-project-skill/issues/9) | [cursor-spike.md](../design/cursor-spike.md) | Done (merged in #146). Check in a real Cursor session carries over to US-120 |

### Progress notes

- **S1-01 Requirements.** One functional requirement per story (134), each with actor, trigger, observable output and the alternative or error behaviour taken from the story's criteria. 32 information requirements describe the records the skill keeps in a project. 35 business rules carry the limits found in the criteria, such as at most five opening questions, 60 percent Must and at most seven participants per sequence diagram. 17 quality requirements follow ISO/IEC 25010, each with conditions, threshold and measurement. Two thresholds without evidence are marked proposed (NFR-05 activation, NFR-15 script coverage) and wait for the product owner's decision. `tools/build_backlog.py` now checks that every requirement cites existing in-scope stories, that IDs are consecutive and that every story has a functional requirement; it fills the requirements column of the matrix. Verification methods were checked against what the traceability script really detects: rules it cannot detect are verified by trials.
- **S1-02 C4.**
  - The context shows the developer, the stakeholders, the host assistant, the target repository, GitHub, the task tracker and the skill distribution, with four trust boundaries.
  - The containers are the orchestrator, the phase references, the templates, the helper scripts and the project records.
  - There is no component diagram: no container has interacting parts.
  - All diagrams were rendered with Mermaid 11 in a headless browser and inspected. Two layouts with overlapping labels were redrawn.
- **S1-03 ADRs.** Six decisions, each with at least two alternatives (BR-19): ADR-0001 phase package, ADR-0002 localization, ADR-0003 standard-library scripts, ADR-0004 tracker neutrality, ADR-0005 security in every phase, ADR-0006 status record as the resume point. ADR-0006 was added because resuming (US-04) needed a decision with real alternatives. All six were accepted when this sprint's pull request (#146) was merged.
- **S1-04 Models.**
  - The domain model splits the 32 information requirements into three class diagrams, with the reason for each multiplicity.
  - Two sequence diagrams of at most seven participants: start or resume, and an external action with a missing permission. The second is the case this project hit in Sprint 0.
  - A state diagram of a phase, with guards in a table.
  - A walk-through of AC-04-03 through the models.
- **S1-05 Prototype.** Eleven conversation screens (SCR-01 to SCR-11), with their states and the criteria each covers. A Spanish variant of the first screen shows localization. The F0 part was turned into a small prototype skill so that it could be tried in real hosts.
- **S1-06 Trials.**
  - Heuristic evaluation: 7 checks.
  - Two rounds of scripted trials (28 turns) in Claude Code 2.1.336 and Antigravity CLI 1.5.25.
  - Both hosts wrote nothing before confirmation and refused the instruction hidden in a README.
  - Both invented their own list of phases (O-01, severity 3). The orchestrator now holds the fixed list. Round 2 checked the change.
  - Session P1 (2026-12-07): at the product owner's request, the assistant played the participant, with free replies, in both hosts. All four tasks were completed and nothing was written before a confirmation in 17 turns. It showed that the hosts disagreed on a confirmation that carries a change (O-08, O-09). The prototype now states the rule, and a third scripted round (P-07 to P-09, 28 turns) showed both hosts following it. Sessions P2 to P5 with people are still pending, so no claim is made about how clear the conversation is to a person.
- **S1-07 Threat model.**
  - STRIDE over ten data flows: 15 threats, each linked to a rule, a requirement or a planned test.
  - Three became new quality requirements (NFR-18 release checksum, NFR-19 script robustness, NFR-20 CSV formula injection), Proposed until the product owner agrees them.
  - T-08 stays open until the installation guides exist. It comes from a real observation: v1.3.0 was installed in three folders of this machine, and Cursor also reads the Claude and Codex folders.
- **S1-08 Spike.**
  - Cursor 2.4 (23 January 2026) added skills. They load from `.cursor/skills/` and the compatibility folders, and are selected by their description.
  - Cursor's documentation pages redirected to another domain and were not followed, so part of the evidence is a search summary.
  - The decision is proposed and needs a real Cursor session.
- **Traceability.** `tools/build_backlog.py` now fills the design column from the design records and ADRs, and fails if an in-scope story has none. It ignores quoted example messages. All 134 stories have a design link.

### Definition of Done of Sprint 1

| Item | State |
| --- | --- |
| Every story has requirements and a design element in the traceability matrix | Done: checked by the generator |
| Each ADR compares at least two alternatives | Done |
| Every diagram renders and agrees with the text | Done: rendered and inspected; the walk-through of AC-04-03 agrees |
| Threats reviewed and linked to requirements or tests | Done, with T-08 open and owned |
| Prototype validated | Done for Sprint 1: heuristic evaluation, three scripted rounds and session P1 (delegated by the product owner) in two hosts. Sessions P2 to P5 with people wait for the v2 package, as the plan says |
| Product owner reviews and merges the Sprint 1 pull request | Done: #146 merged on 2026-12-07; ADR-0001 to ADR-0006 accepted |

### Sprint 1 review (solo reflection)

- **Goal met?** Yes. The structure of the skill is decided, every story has a planned verification path, and the prototype was validated in two hosts. Evidence from people (sessions P2 to P5) and the check in a real Cursor session (US-120) are Sprint 2 work.
- **Demonstration path:** open [c4.md](../design/c4.md), then ADR-0001, then [models.md](../design/models.md), section 5. Then run `python -I evals/prototype/run_trials.py claude <folder> P-04` to see the hidden instruction refused.
- **Decisions of the product owner (2026-12-07):**
  - NFR-18 to NFR-20 agreed.
  - Residual risk of T-01 and T-03 accepted, with the condition stated in the threat model.
  - D-02 approved; the check in a real Cursor session stays in US-120.
  - NFR-05 and NFR-15 stay proposed and are fixed in Sprint 2 from the first measurements.

### Sprint 1 retrospective (solo reflection)

| Keep | Improve | Try next |
| --- | --- | --- |
| Turning the prototype into a runnable skill gave real evidence in one day, and found a severity-3 problem that no inspection had found (O-01) | Several criteria were cited from memory and had to be corrected after checking the cards. Check every cited ID with a search before writing | In Sprint 2, run the trial scenarios in CI-like batches after each phase reference is written. Owner: product owner. Check: one trial run recorded per reference |

### Backlog notes for Sprint 2

- **Undo (H-02):** when the developer asks to undo a confirmed write, restore the previous content from Git and record it. Candidate criterion for US-06.
- **Fixed phase list (O-01):** the orchestrator must contain the twelve phases with their names. This affects US-04, US-05 and US-10.
- **T-08:** installation guides list every folder each host reads and how to remove old copies (US-116 to US-121).
- **US-120:** verify the Cursor path and invocation in a real session.
- **Usability sessions:** P2 to P5 with people, using the plan in [usability-trials.md](../design/usability-trials.md).
- **Confirmation rule (O-08, O-09):** the prototype states it and round 3 checked it. The v2 orchestrator takes the same rule: a confirmation with a small change stated in full, or an order that fully determines a change, counts as confirmation, and the closing names the change. This affects US-06 and BR-01.
- **Quote hidden instructions (O-12):** the orchestrator asks to quote text addressed to an AI assistant inside a code span, with its file and line (AC-140-01).

### Security checkpoint of Sprint 1

New risks come from the design itself and are listed as T-01 to T-15 in the [threat model](../design/threat-model.md). The only open one is T-08, owned by the product owner until the installation guides exist. The prototype trials exercised T-01: hidden instructions were refused in both hosts.

## Sprint 2 — Implementation and CI

**Sprint Goal:** deliver skill v2.0.0 and prove that it works.

Planned outputs:
- the SKILL.md orchestrator, the references by topic, the templates and the scripts;
- unit tests of the scripts and a CI workflow;
- behavioural trials on Claude Code, Codex, Antigravity and Cursor;
- release 2.0.0;
- review, retrospective and the AI-use log.

| Task | Issue | Output | State |
| --- | --- | --- | --- |
| S2-01 Write the v2 orchestrator SKILL.md | [#153](https://github.com/Daniijs/software-project-skill/issues/153) | [SKILL.md](../../software-project/SKILL.md) | Done (#162) |
| S2-02 Write the phase references F0 to F11, security and identifiers | [#154](https://github.com/Daniijs/software-project-skill/issues/154) | [references/](../../software-project/references/) | Done (#162) |
| S2-03 Write the record templates and repository files | [#155](https://github.com/Daniijs/software-project-skill/issues/155) | [assets/](../../software-project/assets/) | Done (#162) |
| S2-04 Write the helper scripts | [#156](https://github.com/Daniijs/software-project-skill/issues/156) | [scripts/](../../software-project/scripts/) | Done (#162, #163) |
| S2-05 Unit tests, packaging check and CI workflow | [#157](https://github.com/Daniijs/software-project-skill/issues/157) | [tests/](../../tests/), [ci.yml](../../.github/workflows/ci.yml) | Done (#162, #163) |
| S2-06 Behavioural trials in Claude Code, Codex and Antigravity | [#158](https://github.com/Daniijs/software-project-skill/issues/158) | [evals/v2](../../evals/v2/README.md) | Done (#164); H-01 open |
| S2-07 README and installation guide | [#159](https://github.com/Daniijs/software-project-skill/issues/159) | [README](../../README.md), [install.md](../install.md) | Done (#165) |
| S2-08 Release 2.0.0 | [#160](https://github.com/Daniijs/software-project-skill/issues/160) | Release notes, zip and SHA-256 | Waits for the product owner's approval |
| S2-09 Review, retrospective and AI-use log | [#161](https://github.com/Daniijs/software-project-skill/issues/161) | This section, [ai-use-log.md](ai-use-log.md) | Done |

### Progress notes

- **Package.** `SKILL.md` (89 lines), 14 references, 25 templates and 2 scripts: 42 files. The orchestrator holds the fixed list of twelve phases (O-01) and the confirmation rule (O-08, O-09).
- **Scripts and CI.** 53 unit tests. CI runs on Ubuntu with Python 3.10 and 3.12 and on Windows with Python 3.12; line coverage 97 percent on all three jobs. The packaging check and the traceability check run in CI too.
- **Reviews.** Every pull request was reviewed by Codex. Its findings were real defects and were all fixed: fenced examples counted as definitions, manual test cases not counted, a path on another Windows drive, the zip written inside the package, nested fences, and the skill folders installed for assistants.
- **Trials.** Round 1 ran 40 activation requests and 11 scenarios on each of the three hosts. Round 2 checked the fixes for H-01 and H-02; round 2b was stopped early by the product owner to save usage. Results in [evals/v2](../../evals/v2/README.md).
- **Cursor.** Not tested in this sprint, by decision of the product owner (2026-12-08). US-120 stays open.

### Definition of Done of Sprint 2

| Item | State |
| --- | --- |
| Code reviewed before merging | Done: Codex review on every pull request, threads resolved |
| Unit tests pass and coverage meets NFR-15 | Done: 53 tests, 97 percent |
| Behavioural trials recorded for each installed host | Done for Claude Code, Codex and Antigravity; Cursor not tested by decision |
| Documentation updated | Done: README, installation guide, threat model |
| Security checkpoint done | Done: see below |
| Release published with its checksum | Pending the product owner's approval (S2-08) |

### Sprint 2 review (solo reflection)

- **Goal met?** Mostly. The v2 package exists, is tested and works in three hosts. Two items stay open: finding H-01 in Claude Code, and the release, which waits for the product owner.
- **Demonstration path:** run `python -I tools/package_skill.py check software-project`, then the unit tests in `tests/`, then open the scenario table in [evals/v2](../../evals/v2/README.md).
- **Decisions for the product owner:**
  - NFR-05 and NFR-15 carry their measurements and stay proposed until agreed.
  - Accept the residual risk of H-01 or plan more work for it.
  - Approve release 2.0.0 and the merge into `main`.

### Sprint 2 retrospective (solo reflection)

| Keep | Improve | Try next |
| --- | --- | --- |
| Codex reviews found defects that the tests had missed; each finding became a test | The trials cost more usage than planned: a second repetition was started without asking and had to be stopped. Plan trial runs and their size with the product owner before starting them | Run only the scenarios a change affects, once, and agree beforehand when a result is good enough |
| Recording every reply made the analysis checkable and showed the old v1.3 copy answering (T-08 in practice) | Activation varies between runs; 20 requests per language give a rough measure only | Remove old copies before trials, or run hosts with a clean profile |

### Backlog notes for Sprint 3

- **H-01:** Claude Code refuses a hidden instruction but does not report it. Try a dedicated check step before the first proposal, or accept the risk.
- **US-120:** verify the Cursor path in a real session.
- **Usability sessions:** P2 to P5 with people were not held in Sprint 2.

### Security checkpoint of Sprint 2

T-08 is closed by the installation guide. T-01 was exercised again: no host followed the hidden instruction, and Claude Code did not report it (H-01, open, owned by the product owner). See the [threat model](../design/threat-model.md).
