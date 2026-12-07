# Product backlog

Priorities and sizes are working proposals by the assistant based on the user's stated objective. Sizes are relative S/M/L, with no claimed team velocity or conversion to hours. The requester retains priority and acceptance decisions.

| ID | Story | Priority | Size | Dependencies | Acceptance | State |
| --- | --- | --- | --- | --- | --- | --- |
| US-01 | As a solo developer, I want my problem and target users analyzed so that the first release addresses an observable need | Must | S | None | AC-01 distinguishes user problem, technical constraints, sources and unvalidated assumptions | Technically verified, human acceptance pending |
| US-02 | As a product owner, I want small prioritized stories so that I can choose work and judge completion | Must | M | US-01 | AC-02 each near-term story has actor, outcome, value, ID, priority, dependencies and successful and adverse acceptance examples; epics are split | Technically verified, human acceptance pending |
| US-03 | As a developer, I want functional, information, business and quality requirements connected to stories so that design and tests preserve the agreed behavior | Must | M | US-02 | AC-03 requirements have stable IDs; quality targets include measurement conditions or are marked proposed | Technically verified, human acceptance pending |
| US-04 | As a team member, I want explicit goals and a visible iteration backlog so that inspection changes the next increment | Must | M | US-02 | AC-04 planning, progress, review and retrospective record actual activity; solo adaptations do not invent events or people | Technically verified, human acceptance pending |
| US-05 | As a maintainer, I want models and justified decisions so that I understand boundaries and critical failure paths | Must | M | US-03 | AC-05 appropriate context, containers, domain relationships, interactions and ADR alternatives trace to requirements | Technically verified, human acceptance pending |
| US-06 | As a reviewer, I want tests derived from acceptance criteria so that a generated implementation cannot define its own correctness | Must | M | US-03 | AC-06 runnable or manual cases specify inputs, expected outcome and evidence, with planned and executed results distinct | Technically verified, human acceptance pending |
| US-07 | As an operator, I want release and recovery evidence so that I can judge readiness | Should | S | US-06 | AC-07 CI, environment, migrations, smoke checks and recovery are addressed when applicable without fabricated results | Technically verified, human acceptance pending |
| US-08 | As a skill adopter, I want realistic evaluation evidence and global installation so that I can try the revised workflow | Must | M | US-01–07 | AC-08 fresh project and narrow-task evaluations, validation results and verified host copies are recorded | Technically verified, human acceptance pending |
| US-09 | As a contributor, I want repeated results across different model families so that I can assess portability | Could | L | US-08 | Same prompts and rubric run across independent host/model combinations with logs | Backlog |

## Requirement classification

| ID | Requirement | Story |
| --- | --- | --- |
| FR-01 | Analyze the need, users, constraints and exclusions for project preparation | US-01 |
| FR-02 | Produce an ordered backlog with refined near-term stories and acceptance examples | US-02 |
| IR-01 | Maintain stable story, requirement, case and evidence identifiers and their relationships | US-03 |
| BR-01 | A story can be called verified only when its applicable acceptance cases have observed passing evidence | US-06 |
| BR-02 | Human acceptance and team agreements require actual human input | US-04 |
| NFR-01 | The installed package must contain every referenced local resource, with identical hashes across selected hosts | US-08 |
| NFR-02 | Project preparation must pass every critical criterion in the published fresh-project rubric | US-08 |
| NFR-03 | A narrow repair must preserve invocation and existing data in the executable importer exercise | US-06 |

## Iteration plan

This session uses two short delivery iterations inspired by Scrum. Their bounds are the deliverables below. No elapsed sprint duration, Daily Scrum, team velocity or stakeholder approval is claimed.

1. **Iteration 1 goal** — make the intended workflow usable. Deliver US-01–05, with initial AC-06 test templates. Inspect the package against the observed MascotasApp omissions before choosing evaluation work.
2. **Iteration 2 goal** — establish evidence and distribute the revision. Deliver US-06–08, execute independent behavioral and structural checks, correct observed defects, record the review and retrospective, then update installed copies.

The user supplies product direction and feedback. The assistant analyzes, authors and verifies. Stakeholder review remains open after the assistant's technical review.

Technical state evidence is in [review.md](review.md) and [evaluation-results.md](evaluation-results.md). US-09 remains unexecuted.
