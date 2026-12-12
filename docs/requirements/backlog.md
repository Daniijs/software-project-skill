# Product backlog

Generated from the story cards in [stories/](stories/) by `python tools/build_backlog.py .`. Do not edit by hand: edit the cards and regenerate.

**143 stories in scope · 429 acceptance criteria · 268 story points** (7 removed stories are listed under Won't)

| Priority | Stories | Story points |
| --- | --- | --- |
| Must | 76 | 151 |
| Should | 61 | 109 |
| Could | 6 | 8 |

Estimates are the product owner's relative proposals (Fibonacci scale; reference story US-24 = 3 SP). No velocity is claimed.

## Won't have in v2.0.0

| Item | Reason | Reconsider when |
| --- | --- | --- |
| Creating tasks through tracker APIs (Planner, Jira, Trello) | Needs per-tool authentication and app registration; CSV and GitHub cover the need | Several users ask for one specific tracker |
| Generating a complete high-fidelity prototype automatically | Depends on design-tool connectors that most hosts lack | Design-tool connectors are common in the supported hosts |
| Translating the skill package itself into other languages | Generated artifacts already follow the user's language | Users report that English instructions reduce quality |
| [US-106](stories/E12-review-and-improvement.md#us-106--keep-a-log-of-ai-assistant-use) Keep a log of AI assistant use | Removed in 2.0.0: the skill does not log assistant use | Users ask to record assistant use |
| [US-108](stories/E13-report-and-defence.md#us-108--generate-the-report-outline-for-each-phase-and-the-final-report) Generate the report outline for each phase and the final report | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |
| [US-109](stories/E13-report-and-defence.md#us-109--check-the-reports-formal-requirements) Check the report's formal requirements | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |
| [US-110](stories/E13-report-and-defence.md#us-110--build-the-bibliography) Build the bibliography | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |
| [US-111](stories/E13-report-and-defence.md#us-111--prepare-the-final-demonstration-script) Prepare the final demonstration script | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |
| [US-112](stories/E13-report-and-defence.md#us-112--generate-a-bank-of-defence-questions) Generate a bank of defence questions | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |
| [US-113](stories/E13-report-and-defence.md#us-113--check-deliverables-against-a-rubric-supplied-by-the-user) Check deliverables against a rubric supplied by the user | Removed by decision D-01 ([interview 01](interview-01.md)) | Decision D-01 is reopened |

## Overview by epic

### [E01 — Start and session control (phase F0)](stories/E01-start-and-session.md) · 10 stories in scope · 19 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-01](stories/E01-start-and-session.md#us-01--restate-the-idea-given-in-the-invocation) | Restate the idea given in the invocation | Must | 2 | — | 3 |
| [US-02](stories/E01-start-and-session.md#us-02--ask-only-the-questions-that-change-the-plan) | Ask only the questions that change the plan | Must | 2 | US-01 | 3 |
| [US-03](stories/E01-start-and-session.md#us-03--request-the-idea-when-the-invocation-has-none) | Request the idea when the invocation has none | Should | 1 | — | 3 |
| [US-04](stories/E01-start-and-session.md#us-04--resume-an-existing-project-at-its-next-phase) | Resume an existing project at its next phase | Must | 3 | US-10 | 3 |
| [US-05](stories/E01-start-and-session.md#us-05--run-a-single-phase-on-demand) | Run a single phase on demand | Should | 2 | US-04 | 3 |
| [US-06](stories/E01-start-and-session.md#us-06--propose-in-chat-and-wait-before-writing) | Propose in chat and wait before writing | Must | 2 | — | 3 |
| [US-07](stories/E01-start-and-session.md#us-07--close-each-phase-with-a-summary-and-the-next-step) | Close each phase with a summary and the next step | Should | 1 | US-06 | 3 |
| [US-08](stories/E01-start-and-session.md#us-08--write-artifacts-in-the-developers-language-with-localized-identifiers) | Write artifacts in the developer's language with localized identifiers | Must | 2 | — | 3 |
| [US-09](stories/E01-start-and-session.md#us-09--recommend-a-process-model-with-a-justification) | Recommend a process model with a justification | Should | 2 | US-02 | 3 |
| [US-10](stories/E01-start-and-session.md#us-10--create-the-project-charter-and-its-status-record) | Create the project charter and its status record | Must | 2 | US-02, US-09 | 3 |

### [E02 — Problem analysis and elicitation (phase F1)](stories/E02-problem-and-elicitation.md) · 8 stories in scope · 13 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-11](stories/E02-problem-and-elicitation.md#us-11--separate-the-real-problem-from-the-technical-problem) | Separate the real problem from the technical problem | Must | 2 | US-10 | 3 |
| [US-12](stories/E02-problem-and-elicitation.md#us-12--map-stakeholders-with-needs-and-conflicts) | Map stakeholders with needs and conflicts | Must | 2 | US-11 | 3 |
| [US-13](stories/E02-problem-and-elicitation.md#us-13--write-a-product-design-specification) | Write a Product Design Specification | Should | 2 | US-11 | 3 |
| [US-14](stories/E02-problem-and-elicitation.md#us-14--define-scope-and-explicit-exclusions) | Define scope and explicit exclusions | Must | 1 | US-11 | 3 |
| [US-15](stories/E02-problem-and-elicitation.md#us-15--recommend-an-elicitation-technique) | Recommend an elicitation technique | Could | 1 | US-12 | 3 |
| [US-16](stories/E02-problem-and-elicitation.md#us-16--prepare-an-interview-script-with-neutral-questions) | Prepare an interview script with neutral questions | Must | 2 | US-12 | 3 |
| [US-17](stories/E02-problem-and-elicitation.md#us-17--turn-interview-notes-into-minutes) | Turn interview notes into minutes | Must | 2 | US-16 | 3 |
| [US-18](stories/E02-problem-and-elicitation.md#us-18--label-assumptions-when-no-real-client-is-available) | Label assumptions when no real client is available | Must | 1 | US-11 | 3 |

### [E03 — Product backlog and user stories (phase F2)](stories/E03-backlog-and-stories.md) · 14 stories in scope · 26 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-19](stories/E03-backlog-and-stories.md#us-19--break-the-vision-into-epics-and-stories) | Break the vision into epics and stories | Must | 3 | US-14 | 3 |
| [US-20](stories/E03-backlog-and-stories.md#us-20--write-each-story-with-a-specific-role-and-a-real-benefit) | Write each story with a specific role and a real benefit | Must | 1 | US-19 | 3 |
| [US-21](stories/E03-backlog-and-stories.md#us-21--detect-and-rewrite-invalid-stories) | Detect and rewrite invalid stories | Must | 2 | US-20 | 3 |
| [US-22](stories/E03-backlog-and-stories.md#us-22--split-large-stories-with-a-named-technique) | Split large stories with a named technique | Must | 3 | US-21 | 3 |
| [US-23](stories/E03-backlog-and-stories.md#us-23--check-each-story-against-invest) | Check each story against INVEST | Should | 2 | US-20 | 3 |
| [US-24](stories/E03-backlog-and-stories.md#us-24--write-acceptance-criteria-in-givenwhenthen) | Write acceptance criteria in Given/When/Then | Must | 3 | US-20 | 3 |
| [US-25](stories/E03-backlog-and-stories.md#us-25--add-boundary-and-negative-scenarios-for-limited-rules) | Add boundary and negative scenarios for limited rules | Must | 2 | US-24 | 3 |
| [US-26](stories/E03-backlog-and-stories.md#us-26--prioritize-with-moscow-and-give-a-reason) | Prioritize with MoSCoW and give a reason | Must | 1 | US-19 | 3 |
| [US-27](stories/E03-backlog-and-stories.md#us-27--propose-story-point-estimates-and-guide-planning-poker) | Propose story point estimates and guide Planning Poker | Must | 2 | US-24 | 3 |
| [US-28](stories/E03-backlog-and-stories.md#us-28--propose-a-spike-when-a-story-cannot-be-estimated) | Propose a spike when a story cannot be estimated | Should | 1 | US-27 | 3 |
| [US-29](stories/E03-backlog-and-stories.md#us-29--record-dependencies-between-stories) | Record dependencies between stories | Must | 1 | US-19 | 3 |
| [US-30](stories/E03-backlog-and-stories.md#us-30--order-the-backlog) | Order the backlog | Must | 2 | US-26, US-29 | 3 |
| [US-31](stories/E03-backlog-and-stories.md#us-31--produce-the-complete-story-card) | Produce the complete story card | Must | 2 | US-24, US-26, US-27, US-29 | 3 |
| [US-32](stories/E03-backlog-and-stories.md#us-32--show-a-backlog-overview-before-writing-cards) | Show a backlog overview before writing cards | Should | 1 | US-30 | 3 |

### [E04 — Requirements classification and traceability (phase F3)](stories/E04-requirements-and-traceability.md) · 7 stories in scope · 16 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-33](stories/E04-requirements-and-traceability.md#us-33--derive-functional-requirements-from-stories) | Derive functional requirements from stories | Must | 2 | US-31 | 3 |
| [US-34](stories/E04-requirements-and-traceability.md#us-34--derive-information-requirements) | Derive information requirements | Must | 2 | US-31 | 3 |
| [US-35](stories/E04-requirements-and-traceability.md#us-35--derive-business-rules) | Derive business rules | Must | 2 | US-31 | 3 |
| [US-36](stories/E04-requirements-and-traceability.md#us-36--write-measurable-non-functional-requirements) | Write measurable non-functional requirements | Must | 3 | US-31 | 3 |
| [US-37](stories/E04-requirements-and-traceability.md#us-37--define-how-each-business-rule-and-quality-requirement-is-verified) | Define how each business rule and quality requirement is verified | Should | 2 | US-35, US-36 | 3 |
| [US-38](stories/E04-requirements-and-traceability.md#us-38--build-the-traceability-matrix) | Build the traceability matrix | Must | 3 | US-33, US-34, US-35, US-36 | 3 |
| [US-39](stories/E04-requirements-and-traceability.md#us-39--keep-the-traceability-matrix-current) | Keep the traceability matrix current | Must | 2 | US-38 | 3 |

### [E05 — User experience design and prototype validation (phase F4)](stories/E05-ux-design.md) · 7 stories in scope · 14 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-40](stories/E05-ux-design.md#us-40--create-a-navigation-map-with-screen-identifiers) | Create a navigation map with screen identifiers | Must | 2 | US-33 | 3 |
| [US-41](stories/E05-ux-design.md#us-41--describe-one-user-flow-per-functional-requirement) | Describe one user flow per functional requirement | Should | 2 | US-40 | 3 |
| [US-42](stories/E05-ux-design.md#us-42--guide-the-prototype-and-its-level-of-fidelity) | Guide the prototype and its level of fidelity | Must | 3 | US-40, US-41 | 3 |
| [US-43](stories/E05-ux-design.md#us-43--run-a-heuristic-evaluation-of-the-prototype) | Run a heuristic evaluation of the prototype | Should | 2 | US-42 | 3 |
| [US-44](stories/E05-ux-design.md#us-44--plan-a-usability-test-with-real-users) | Plan a usability test with real users | Must | 2 | US-42 | 3 |
| [US-45](stories/E05-ux-design.md#us-45--record-usability-findings-and-the-changes-made) | Record usability findings and the changes made | Must | 1 | US-44 | 3 |
| [US-46](stories/E05-ux-design.md#us-46--adapt-the-design-phase-for-products-without-a-graphical-interface) | Adapt the design phase for products without a graphical interface | Should | 2 | US-40 | 3 |

### [E06 — Architecture, decisions and models (phase F5)](stories/E06-architecture-and-models.md) · 11 stories in scope · 21 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-47](stories/E06-architecture-and-models.md#us-47--draw-the-c4-system-context-diagram) | Draw the C4 system context diagram | Must | 2 | US-12, US-36 | 3 |
| [US-48](stories/E06-architecture-and-models.md#us-48--draw-the-c4-container-diagram) | Draw the C4 container diagram | Must | 2 | US-47 | 3 |
| [US-49](stories/E06-architecture-and-models.md#us-49--draw-a-c4-component-diagram-only-when-it-resolves-complexity) | Draw a C4 component diagram only when it resolves complexity | Could | 1 | US-48 | 3 |
| [US-50](stories/E06-architecture-and-models.md#us-50--record-the-architectural-style-decision) | Record the architectural style decision | Must | 2 | US-36 | 3 |
| [US-51](stories/E06-architecture-and-models.md#us-51--record-other-consequential-decisions) | Record other consequential decisions | Should | 2 | US-50 | 3 |
| [US-52](stories/E06-architecture-and-models.md#us-52--draw-the-domain-class-diagram) | Draw the domain class diagram | Must | 3 | US-34, US-35 | 3 |
| [US-53](stories/E06-architecture-and-models.md#us-53--draw-sequence-diagrams-for-critical-flows) | Draw sequence diagrams for critical flows | Must | 3 | US-48 | 3 |
| [US-54](stories/E06-architecture-and-models.md#us-54--draw-a-state-diagram-consistent-with-the-acceptance-criteria) | Draw a state diagram consistent with the acceptance criteria | Should | 2 | US-52 | 3 |
| [US-55](stories/E06-architecture-and-models.md#us-55--justify-design-patterns-and-frameworks) | Justify design patterns and frameworks | Could | 1 | US-50 | 3 |
| [US-56](stories/E06-architecture-and-models.md#us-56--export-diagram-images-for-platforms-that-do-not-render-mermaid) | Export diagram images for platforms that do not render Mermaid | Should | 1 | US-47 | 3 |
| [US-57](stories/E06-architecture-and-models.md#us-57--walk-a-critical-acceptance-case-through-the-models) | Walk a critical acceptance case through the models | Should | 2 | US-48, US-52, US-53 | 3 |

### [E07 — Planning and task tracking (phase F6)](stories/E07-planning-and-tracking.md) · 9 stories in scope · 15 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-58](stories/E07-planning-and-tracking.md#us-58--plan-each-sprint-with-a-goal-and-a-selection-of-stories) | Plan each sprint with a goal and a selection of stories | Must | 2 | US-30 | 3 |
| [US-59](stories/E07-planning-and-tracking.md#us-59--agree-a-definition-of-done) | Agree a Definition of Done | Must | 1 | US-58 | 3 |
| [US-60](stories/E07-planning-and-tracking.md#us-60--agree-an-optional-definition-of-ready) | Agree an optional Definition of Ready | Could | 1 | US-58 | 3 |
| [US-61](stories/E07-planning-and-tracking.md#us-61--adapt-scrum-events-to-the-size-of-the-team) | Adapt Scrum events to the size of the team | Should | 1 | US-09 | 3 |
| [US-62](stories/E07-planning-and-tracking.md#us-62--break-each-selected-story-into-tasks) | Break each selected story into tasks | Should | 2 | US-58 | 3 |
| [US-63](stories/E07-planning-and-tracking.md#us-63--define-the-task-board-columns-and-states) | Define the task board columns and states | Should | 1 | US-58 | 3 |
| [US-64](stories/E07-planning-and-tracking.md#us-64--export-the-backlog-and-tasks-to-csv) | Export the backlog and tasks to CSV | Must | 2 | US-31, US-62 | 3 |
| [US-65](stories/E07-planning-and-tracking.md#us-65--create-one-github-issue-per-story-with-labels-and-milestones) | Create one GitHub issue per story with labels and milestones | Should | 3 | US-31, US-58 | 3 |
| [US-66](stories/E07-planning-and-tracking.md#us-66--create-a-github-projects-board) | Create a GitHub Projects board | Should | 2 | US-63, US-65 | 3 |

### [E08 — Repository and collaboration (phase F7)](stories/E08-repository-and-collaboration.md) · 11 stories in scope · 16 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-67](stories/E08-repository-and-collaboration.md#us-67--create-or-prepare-the-repository) | Create or prepare the repository | Must | 2 | US-10 | 3 |
| [US-68](stories/E08-repository-and-collaboration.md#us-68--generate-the-readme) | Generate the README | Must | 2 | US-67 | 3 |
| [US-69](stories/E08-repository-and-collaboration.md#us-69--generate-the-contribution-guide) | Generate the contribution guide | Should | 1 | US-72 | 3 |
| [US-70](stories/E08-repository-and-collaboration.md#us-70--generate-the-pull-request-template) | Generate the pull request template | Must | 1 | US-65 | 3 |
| [US-71](stories/E08-repository-and-collaboration.md#us-71--generate-issue-templates) | Generate issue templates | Should | 1 | US-67 | 3 |
| [US-72](stories/E08-repository-and-collaboration.md#us-72--propose-a-branch-strategy) | Propose a branch strategy | Must | 2 | US-10 | 3 |
| [US-73](stories/E08-repository-and-collaboration.md#us-73--protect-the-main-branches-with-a-ruleset) | Protect the main branches with a ruleset | Must | 2 | US-72 | 3 |
| [US-74](stories/E08-repository-and-collaboration.md#us-74--define-the-commit-message-convention) | Define the commit message convention | Should | 1 | US-69 | 3 |
| [US-75](stories/E08-repository-and-collaboration.md#us-75--give-manual-steps-when-the-host-cannot-run-git-commands) | Give manual steps when the host cannot run Git commands | Should | 1 | US-67 | 3 |
| [US-76](stories/E08-repository-and-collaboration.md#us-76--publish-releases-with-semantic-versions) | Publish releases with semantic versions | Should | 2 | US-72 | 3 |
| [US-77](stories/E08-repository-and-collaboration.md#us-77--add-ignore-rules-and-an-environment-example-file) | Add ignore rules and an environment example file | Should | 1 | US-67 | 3 |

### [E09 — Implementation (phase F8)](stories/E09-implementation.md) · 5 stories in scope · 9 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-78](stories/E09-implementation.md#us-78--follow-a-per-story-implementation-workflow) | Follow a per-story implementation workflow | Must | 2 | US-63, US-72 | 3 |
| [US-79](stories/E09-implementation.md#us-79--structure-the-code-according-to-the-architecture-decisions) | Structure the code according to the architecture decisions | Should | 2 | US-48, US-50 | 3 |
| [US-80](stories/E09-implementation.md#us-80--review-code-against-a-clean-code-checklist) | Review code against a Clean Code checklist | Must | 2 | US-78 | 3 |
| [US-81](stories/E09-implementation.md#us-81--record-the-implementation-status-of-each-story) | Record the implementation status of each story | Must | 2 | US-78 | 3 |
| [US-82](stories/E09-implementation.md#us-82--document-how-to-run-the-project-locally) | Document how to run the project locally | Should | 1 | US-68, US-77 | 3 |

### [E10 — Verification and testing (phase F9)](stories/E10-verification-and-testing.md) · 19 stories in scope · 36 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-83](stories/E10-verification-and-testing.md#us-83--write-the-test-plan) | Write the test plan | Must | 3 | US-37, US-38 | 3 |
| [US-84](stories/E10-verification-and-testing.md#us-84--write-unit-tests-with-arrange-act-assert-and-first) | Write unit tests with Arrange-Act-Assert and FIRST | Must | 2 | US-83 | 3 |
| [US-85](stories/E10-verification-and-testing.md#us-85--name-tests-after-their-function-scenario-and-acceptance-criterion) | Name tests after their function, scenario and acceptance criterion | Must | 1 | US-24 | 3 |
| [US-86](stories/E10-verification-and-testing.md#us-86--use-test-doubles-appropriately) | Use test doubles appropriately | Should | 1 | US-84 | 3 |
| [US-87](stories/E10-verification-and-testing.md#us-87--design-black-box-cases-from-partitions-and-boundaries) | Design black-box cases from partitions and boundaries | Must | 2 | US-35, US-34 | 3 |
| [US-88](stories/E10-verification-and-testing.md#us-88--design-white-box-cases-from-cyclomatic-complexity) | Design white-box cases from cyclomatic complexity | Should | 2 | US-84 | 3 |
| [US-89](stories/E10-verification-and-testing.md#us-89--apply-a-static-inspection-checklist-during-review) | Apply a static inspection checklist during review | Should | 1 | US-80 | 3 |
| [US-90](stories/E10-verification-and-testing.md#us-90--plan-and-write-integration-tests) | Plan and write integration tests | Must | 3 | US-48, US-83 | 3 |
| [US-91](stories/E10-verification-and-testing.md#us-91--cover-every-acceptance-criterion-with-a-test) | Cover every acceptance criterion with a test | Must | 2 | US-24, US-85 | 3 |
| [US-92](stories/E10-verification-and-testing.md#us-92--plan-and-run-end-to-end-system-tests) | Plan and run end-to-end system tests | Should | 3 | US-91 | 3 |
| [US-93](stories/E10-verification-and-testing.md#us-93--write-a-performance-test-from-the-quality-requirements) | Write a performance test from the quality requirements | Should | 3 | US-36 | 3 |
| [US-94](stories/E10-verification-and-testing.md#us-94--write-security-test-cases-from-the-owasp-top-10) | Write security test cases from the OWASP Top 10 | Should | 3 | US-36 | 3 |
| [US-95](stories/E10-verification-and-testing.md#us-95--set-a-coverage-target-and-report-coverage) | Set a coverage target and report coverage | Must | 1 | US-84 | 3 |
| [US-96](stories/E10-verification-and-testing.md#us-96--keep-a-functional-verification-matrix) | Keep a functional verification matrix | Should | 2 | US-91 | 3 |
| [US-97](stories/E10-verification-and-testing.md#us-97--handle-defects-with-a-debug-fix-regression-cycle) | Handle defects with a debug-fix-regression cycle | Should | 1 | US-91 | 3 |
| [US-98](stories/E10-verification-and-testing.md#us-98--provide-a-manual-test-case-template) | Provide a manual test case template | Should | 1 | US-91 | 3 |
| [US-126](stories/E10-verification-and-testing.md#us-126--audit-dependencies-for-known-vulnerabilities) | Audit dependencies for known vulnerabilities | Should | 1 | US-83 | 3 |
| [US-127](stories/E10-verification-and-testing.md#us-127--scan-the-projects-own-environment-for-vulnerabilities) | Scan the project's own environment for vulnerabilities | Should | 2 | US-101 | 3 |
| [US-128](stories/E10-verification-and-testing.md#us-128--test-recovery-and-installation-of-the-system) | Test recovery and installation of the system | Could | 2 | US-92 | 3 |

### [E11 — Continuous integration and delivery (phase F10)](stories/E11-ci-cd.md) · 5 stories in scope · 9 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-99](stories/E11-ci-cd.md#us-99--generate-the-ci-workflow-for-the-projects-stack) | Generate the CI workflow for the project's stack | Must | 3 | US-83, US-95 | 3 |
| [US-100](stories/E11-ci-cd.md#us-100--run-ci-on-the-right-events-and-require-it-before-merging) | Run CI on the right events and require it before merging | Must | 1 | US-73, US-99 | 3 |
| [US-101](stories/E11-ci-cd.md#us-101--plan-the-deployment-environments) | Plan the deployment environments | Should | 2 | US-48 | 3 |
| [US-102](stories/E11-ci-cd.md#us-102--record-evidence-of-a-green-pipeline-run) | Record evidence of a green pipeline run | Must | 1 | US-100 | 3 |
| [US-103](stories/E11-ci-cd.md#us-103--check-each-deployment-and-plan-rollback) | Check each deployment and plan rollback | Should | 2 | US-101 | 3 |

### [E12 — Review and retrospective (phase F11)](stories/E12-review-and-improvement.md) · 3 stories in scope · 4 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-104](stories/E12-review-and-improvement.md#us-104--prepare-the-sprint-review-and-demonstration) | Prepare the sprint review and demonstration | Should | 1 | US-81 | 3 |
| [US-105](stories/E12-review-and-improvement.md#us-105--run-a-retrospective) | Run a retrospective | Must | 2 | US-58 | 3 |
| [US-106](stories/E12-review-and-improvement.md#us-106--keep-a-log-of-ai-assistant-use) | Keep a log of AI assistant use | Won't | 2 | US-06 | 3 |
| [US-107](stories/E12-review-and-improvement.md#us-107--update-the-backlog-after-the-review) | Update the backlog after the review | Should | 1 | US-104 | 3 |

### [E13 — Project report and defence (phase F12)](stories/E13-report-and-defence.md) · 0 stories in scope · 0 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-108](stories/E13-report-and-defence.md#us-108--generate-the-report-outline-for-each-phase-and-the-final-report) | Generate the report outline for each phase and the final report | Won't | 2 | US-10 | 3 |
| [US-109](stories/E13-report-and-defence.md#us-109--check-the-reports-formal-requirements) | Check the report's formal requirements | Won't | 1 | US-108 | 3 |
| [US-110](stories/E13-report-and-defence.md#us-110--build-the-bibliography) | Build the bibliography | Won't | 1 | US-108 | 3 |
| [US-111](stories/E13-report-and-defence.md#us-111--prepare-the-final-demonstration-script) | Prepare the final demonstration script | Won't | 1 | US-104 | 3 |
| [US-112](stories/E13-report-and-defence.md#us-112--generate-a-bank-of-defence-questions) | Generate a bank of defence questions | Won't | 2 | US-50, US-83 | 3 |
| [US-113](stories/E13-report-and-defence.md#us-113--check-deliverables-against-a-rubric-supplied-by-the-user) | Check deliverables against a rubric supplied by the user | Won't | 2 | US-108 | 3 |

### [E14 — Proportionate scope for narrow requests](stories/E14-scope-routing.md) · 2 stories in scope · 4 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-114](stories/E14-scope-routing.md#us-114--handle-a-defect-or-incident-without-generating-a-full-project) | Handle a defect or incident without generating a full project | Must | 2 | — | 3 |
| [US-115](stories/E14-scope-routing.md#us-115--add-a-feature-to-an-existing-codebase-reusing-its-records) | Add a feature to an existing codebase reusing its records | Should | 2 | US-05 | 3 |

### [E15 — Distribution and quality of the skill](stories/E15-distribution-and-skill-quality.md) · 10 stories in scope · 17 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-116](stories/E15-distribution-and-skill-quality.md#us-116--install-the-skill-in-claude-code) | Install the skill in Claude Code | Must | 1 | US-125 | 3 |
| [US-117](stories/E15-distribution-and-skill-quality.md#us-117--install-the-skill-in-claudeai) | Install the skill in Claude.ai | Should | 1 | US-125 | 3 |
| [US-118](stories/E15-distribution-and-skill-quality.md#us-118--install-the-skill-in-codex) | Install the skill in Codex | Must | 1 | US-125 | 3 |
| [US-119](stories/E15-distribution-and-skill-quality.md#us-119--install-the-skill-in-antigravity) | Install the skill in Antigravity | Must | 1 | US-125 | 3 |
| [US-120](stories/E15-distribution-and-skill-quality.md#us-120--install-the-skill-in-cursor) | Install the skill in Cursor | Should | 1 | US-125 | 3 |
| [US-121](stories/E15-distribution-and-skill-quality.md#us-121--use-the-skill-in-chatgpt) | Use the skill in ChatGPT | Should | 1 | US-125 | 3 |
| [US-122](stories/E15-distribution-and-skill-quality.md#us-122--activate-the-skill-from-natural-language-in-english-and-spanish) | Activate the skill from natural language in English and Spanish | Must | 2 | — | 3 |
| [US-123](stories/E15-distribution-and-skill-quality.md#us-123--check-traceability-with-a-script) | Check traceability with a script | Should | 5 | US-38, US-85 | 3 |
| [US-124](stories/E15-distribution-and-skill-quality.md#us-124--run-behavioural-trials-on-each-assistant-and-record-results) | Run behavioural trials on each assistant and record results | Should | 3 | US-116, US-118, US-119 | 3 |
| [US-125](stories/E15-distribution-and-skill-quality.md#us-125--package-and-publish-the-release) | Package and publish the release | Must | 1 | — | 3 |

### [E16 — Security by design (cross-cutting)](stories/E16-security-by-design.md) · 12 stories in scope · 26 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-129](stories/E16-security-by-design.md#us-129--close-every-phase-with-a-security-checkpoint) | Close every phase with a security checkpoint | Must | 2 | US-06 | 3 |
| [US-130](stories/E16-security-by-design.md#us-130--add-abuse-scenarios-to-stories-that-handle-data-or-permissions) | Add abuse scenarios to stories that handle data or permissions | Must | 2 | US-24, US-25 | 3 |
| [US-131](stories/E16-security-by-design.md#us-131--derive-a-baseline-of-security-requirements-for-every-project) | Derive a baseline of security requirements for every project | Must | 3 | US-36 | 3 |
| [US-132](stories/E16-security-by-design.md#us-132--build-a-threat-model-from-the-architecture) | Build a threat model from the architecture | Must | 3 | US-48 | 3 |
| [US-133](stories/E16-security-by-design.md#us-133--include-security-items-in-the-definition-of-done) | Include security items in the Definition of Done | Must | 1 | US-59 | 3 |
| [US-134](stories/E16-security-by-design.md#us-134--review-every-change-with-a-secure-coding-checklist) | Review every change with a secure coding checklist | Must | 2 | US-80 | 3 |
| [US-135](stories/E16-security-by-design.md#us-135--harden-the-deployment-configuration) | Harden the deployment configuration | Should | 3 | US-101, US-132 | 3 |
| [US-136](stories/E16-security-by-design.md#us-136--keep-demo-data-and-credentials-out-of-production) | Keep demo data and credentials out of production | Should | 1 | US-77 | 3 |
| [US-137](stories/E16-security-by-design.md#us-137--add-security-gates-to-the-ci-pipeline) | Add security gates to the CI pipeline | Should | 2 | US-99, US-126 | 3 |
| [US-138](stories/E16-security-by-design.md#us-138--configure-the-repositorys-security-settings) | Configure the repository's security settings | Should | 2 | US-67 | 3 |
| [US-139](stories/E16-security-by-design.md#us-139--audit-security-before-every-major-release) | Audit security before every major release | Must | 3 | US-131, US-132 | 3 |
| [US-140](stories/E16-security-by-design.md#us-140--treat-project-content-as-data-not-as-instructions) | Treat project content as data, not as instructions | Must | 2 | — | 3 |

### [E17 — Video game projects](stories/E17-video-game-projects.md) · 10 stories in scope · 23 SP

| ID | Story | Priority | SP | Depends on | Criteria |
| --- | --- | --- | --- | --- | --- |
| [US-141](stories/E17-video-game-projects.md#us-141--record-that-the-product-is-a-video-game) | Record that the product is a video game | Must | 2 | US-01, US-02 | 3 |
| [US-142](stories/E17-video-game-projects.md#us-142--write-a-game-concept-instead-of-a-problem-statement) | Write a game concept instead of a problem statement | Must | 3 | US-141 | 3 |
| [US-143](stories/E17-video-game-projects.md#us-143--write-playable-acceptance-criteria-with-tuning-values) | Write playable acceptance criteria with tuning values | Should | 2 | US-142 | 3 |
| [US-144](stories/E17-video-game-projects.md#us-144--state-frame-time-memory-and-loading-budgets-per-platform) | State frame time, memory and loading budgets per platform | Should | 2 | US-141 | 3 |
| [US-145](stories/E17-video-game-projects.md#us-145--design-controls-and-feedback-and-plan-playtests) | Design controls and feedback and plan playtests | Should | 3 | US-143 | 3 |
| [US-146](stories/E17-video-game-projects.md#us-146--decide-the-engine-and-the-network-authority-with-adrs) | Decide the engine and the network authority with ADRs | Should | 2 | US-144 | 3 |
| [US-147](stories/E17-video-game-projects.md#us-147--prepare-the-repository-for-binary-assets-and-their-licences) | Prepare the repository for binary assets and their licences | Should | 2 | US-146 | 3 |
| [US-148](stories/E17-video-game-projects.md#us-148--verify-performance-with-profiling-and-validate-with-playtests) | Verify performance with profiling and validate with playtests | Should | 2 | US-144, US-145 | 3 |
| [US-149](stories/E17-video-game-projects.md#us-149--build-and-deliver-game-builds-through-ci) | Build and deliver game builds through CI | Could | 2 | US-147 | 3 |
| [US-150](stories/E17-video-game-projects.md#us-150--run-trials-with-a-game-idea-on-each-assistant) | Run trials with a game idea on each assistant | Should | 3 | US-141, US-142 | 3 |

## Ordered backlog

Order rule: Must before Should before Could; within a priority, the order of the phases; a story never comes before a story it depends on.

| # | ID | Story | Priority | SP |
| --- | --- | --- | --- | --- |
| 1 | US-01 | Restate the idea given in the invocation | Must | 2 |
| 2 | US-02 | Ask only the questions that change the plan | Must | 2 |
| 3 | US-06 | Propose in chat and wait before writing | Must | 2 |
| 4 | US-08 | Write artifacts in the developer's language with localized identifiers | Must | 2 |
| 5 | US-114 | Handle a defect or incident without generating a full project | Must | 2 |
| 6 | US-122 | Activate the skill from natural language in English and Spanish | Must | 2 |
| 7 | US-125 | Package and publish the release | Must | 1 |
| 8 | US-116 | Install the skill in Claude Code | Must | 1 |
| 9 | US-118 | Install the skill in Codex | Must | 1 |
| 10 | US-119 | Install the skill in Antigravity | Must | 1 |
| 11 | US-129 | Close every phase with a security checkpoint | Must | 2 |
| 12 | US-140 | Treat project content as data, not as instructions | Must | 2 |
| 13 | US-141 | Record that the product is a video game | Must | 2 |
| 14 | US-142 | Write a game concept instead of a problem statement | Must | 3 |
| 15 | US-03 | Request the idea when the invocation has none | Should | 1 |
| 16 | US-07 | Close each phase with a summary and the next step | Should | 1 |
| 17 | US-09 | Recommend a process model with a justification | Should | 2 |
| 18 | US-10 | Create the project charter and its status record | Must | 2 |
| 19 | US-04 | Resume an existing project at its next phase | Must | 3 |
| 20 | US-11 | Separate the real problem from the technical problem | Must | 2 |
| 21 | US-12 | Map stakeholders with needs and conflicts | Must | 2 |
| 22 | US-14 | Define scope and explicit exclusions | Must | 1 |
| 23 | US-16 | Prepare an interview script with neutral questions | Must | 2 |
| 24 | US-17 | Turn interview notes into minutes | Must | 2 |
| 25 | US-18 | Label assumptions when no real client is available | Must | 1 |
| 26 | US-19 | Break the vision into epics and stories | Must | 3 |
| 27 | US-20 | Write each story with a specific role and a real benefit | Must | 1 |
| 28 | US-21 | Detect and rewrite invalid stories | Must | 2 |
| 29 | US-22 | Split large stories with a named technique | Must | 3 |
| 30 | US-24 | Write acceptance criteria in Given/When/Then | Must | 3 |
| 31 | US-25 | Add boundary and negative scenarios for limited rules | Must | 2 |
| 32 | US-26 | Prioritize with MoSCoW and give a reason | Must | 1 |
| 33 | US-27 | Propose story point estimates and guide Planning Poker | Must | 2 |
| 34 | US-29 | Record dependencies between stories | Must | 1 |
| 35 | US-30 | Order the backlog | Must | 2 |
| 36 | US-31 | Produce the complete story card | Must | 2 |
| 37 | US-33 | Derive functional requirements from stories | Must | 2 |
| 38 | US-34 | Derive information requirements | Must | 2 |
| 39 | US-35 | Derive business rules | Must | 2 |
| 40 | US-36 | Write measurable non-functional requirements | Must | 3 |
| 41 | US-38 | Build the traceability matrix | Must | 3 |
| 42 | US-39 | Keep the traceability matrix current | Must | 2 |
| 43 | US-40 | Create a navigation map with screen identifiers | Must | 2 |
| 44 | US-47 | Draw the C4 system context diagram | Must | 2 |
| 45 | US-48 | Draw the C4 container diagram | Must | 2 |
| 46 | US-50 | Record the architectural style decision | Must | 2 |
| 47 | US-52 | Draw the domain class diagram | Must | 3 |
| 48 | US-53 | Draw sequence diagrams for critical flows | Must | 3 |
| 49 | US-58 | Plan each sprint with a goal and a selection of stories | Must | 2 |
| 50 | US-59 | Agree a Definition of Done | Must | 1 |
| 51 | US-67 | Create or prepare the repository | Must | 2 |
| 52 | US-68 | Generate the README | Must | 2 |
| 53 | US-72 | Propose a branch strategy | Must | 2 |
| 54 | US-73 | Protect the main branches with a ruleset | Must | 2 |
| 55 | US-85 | Name tests after their function, scenario and acceptance criterion | Must | 1 |
| 56 | US-87 | Design black-box cases from partitions and boundaries | Must | 2 |
| 57 | US-91 | Cover every acceptance criterion with a test | Must | 2 |
| 58 | US-105 | Run a retrospective | Must | 2 |
| 59 | US-130 | Add abuse scenarios to stories that handle data or permissions | Must | 2 |
| 60 | US-131 | Derive a baseline of security requirements for every project | Must | 3 |
| 61 | US-132 | Build a threat model from the architecture | Must | 3 |
| 62 | US-133 | Include security items in the Definition of Done | Must | 1 |
| 63 | US-139 | Audit security before every major release | Must | 3 |
| 64 | US-05 | Run a single phase on demand | Should | 2 |
| 65 | US-13 | Write a Product Design Specification | Should | 2 |
| 66 | US-23 | Check each story against INVEST | Should | 2 |
| 67 | US-28 | Propose a spike when a story cannot be estimated | Should | 1 |
| 68 | US-32 | Show a backlog overview before writing cards | Should | 1 |
| 69 | US-37 | Define how each business rule and quality requirement is verified | Should | 2 |
| 70 | US-83 | Write the test plan | Must | 3 |
| 71 | US-84 | Write unit tests with Arrange-Act-Assert and FIRST | Must | 2 |
| 72 | US-90 | Plan and write integration tests | Must | 3 |
| 73 | US-95 | Set a coverage target and report coverage | Must | 1 |
| 74 | US-99 | Generate the CI workflow for the project's stack | Must | 3 |
| 75 | US-100 | Run CI on the right events and require it before merging | Must | 1 |
| 76 | US-102 | Record evidence of a green pipeline run | Must | 1 |
| 77 | US-41 | Describe one user flow per functional requirement | Should | 2 |
| 78 | US-42 | Guide the prototype and its level of fidelity | Must | 3 |
| 79 | US-44 | Plan a usability test with real users | Must | 2 |
| 80 | US-45 | Record usability findings and the changes made | Must | 1 |
| 81 | US-43 | Run a heuristic evaluation of the prototype | Should | 2 |
| 82 | US-46 | Adapt the design phase for products without a graphical interface | Should | 2 |
| 83 | US-51 | Record other consequential decisions | Should | 2 |
| 84 | US-54 | Draw a state diagram consistent with the acceptance criteria | Should | 2 |
| 85 | US-56 | Export diagram images for platforms that do not render Mermaid | Should | 1 |
| 86 | US-57 | Walk a critical acceptance case through the models | Should | 2 |
| 87 | US-61 | Adapt Scrum events to the size of the team | Should | 1 |
| 88 | US-62 | Break each selected story into tasks | Should | 2 |
| 89 | US-64 | Export the backlog and tasks to CSV | Must | 2 |
| 90 | US-63 | Define the task board columns and states | Should | 1 |
| 91 | US-78 | Follow a per-story implementation workflow | Must | 2 |
| 92 | US-80 | Review code against a Clean Code checklist | Must | 2 |
| 93 | US-81 | Record the implementation status of each story | Must | 2 |
| 94 | US-134 | Review every change with a secure coding checklist | Must | 2 |
| 95 | US-65 | Create one GitHub issue per story with labels and milestones | Should | 3 |
| 96 | US-70 | Generate the pull request template | Must | 1 |
| 97 | US-66 | Create a GitHub Projects board | Should | 2 |
| 98 | US-69 | Generate the contribution guide | Should | 1 |
| 99 | US-71 | Generate issue templates | Should | 1 |
| 100 | US-74 | Define the commit message convention | Should | 1 |
| 101 | US-75 | Give manual steps when the host cannot run Git commands | Should | 1 |
| 102 | US-76 | Publish releases with semantic versions | Should | 2 |
| 103 | US-77 | Add ignore rules and an environment example file | Should | 1 |
| 104 | US-79 | Structure the code according to the architecture decisions | Should | 2 |
| 105 | US-82 | Document how to run the project locally | Should | 1 |
| 106 | US-86 | Use test doubles appropriately | Should | 1 |
| 107 | US-88 | Design white-box cases from cyclomatic complexity | Should | 2 |
| 108 | US-89 | Apply a static inspection checklist during review | Should | 1 |
| 109 | US-92 | Plan and run end-to-end system tests | Should | 3 |
| 110 | US-93 | Write a performance test from the quality requirements | Should | 3 |
| 111 | US-94 | Write security test cases from the OWASP Top 10 | Should | 3 |
| 112 | US-96 | Keep a functional verification matrix | Should | 2 |
| 113 | US-97 | Handle defects with a debug-fix-regression cycle | Should | 1 |
| 114 | US-98 | Provide a manual test case template | Should | 1 |
| 115 | US-101 | Plan the deployment environments | Should | 2 |
| 116 | US-103 | Check each deployment and plan rollback | Should | 2 |
| 117 | US-104 | Prepare the sprint review and demonstration | Should | 1 |
| 118 | US-107 | Update the backlog after the review | Should | 1 |
| 119 | US-115 | Add a feature to an existing codebase reusing its records | Should | 2 |
| 120 | US-117 | Install the skill in Claude.ai | Should | 1 |
| 121 | US-120 | Install the skill in Cursor | Should | 1 |
| 122 | US-121 | Use the skill in ChatGPT | Should | 1 |
| 123 | US-123 | Check traceability with a script | Should | 5 |
| 124 | US-124 | Run behavioural trials on each assistant and record results | Should | 3 |
| 125 | US-126 | Audit dependencies for known vulnerabilities | Should | 1 |
| 126 | US-127 | Scan the project's own environment for vulnerabilities | Should | 2 |
| 127 | US-135 | Harden the deployment configuration | Should | 3 |
| 128 | US-136 | Keep demo data and credentials out of production | Should | 1 |
| 129 | US-137 | Add security gates to the CI pipeline | Should | 2 |
| 130 | US-138 | Configure the repository's security settings | Should | 2 |
| 131 | US-143 | Write playable acceptance criteria with tuning values | Should | 2 |
| 132 | US-144 | State frame time, memory and loading budgets per platform | Should | 2 |
| 133 | US-145 | Design controls and feedback and plan playtests | Should | 3 |
| 134 | US-146 | Decide the engine and the network authority with ADRs | Should | 2 |
| 135 | US-147 | Prepare the repository for binary assets and their licences | Should | 2 |
| 136 | US-148 | Verify performance with profiling and validate with playtests | Should | 2 |
| 137 | US-150 | Run trials with a game idea on each assistant | Should | 3 |
| 138 | US-15 | Recommend an elicitation technique | Could | 1 |
| 139 | US-49 | Draw a C4 component diagram only when it resolves complexity | Could | 1 |
| 140 | US-55 | Justify design patterns and frameworks | Could | 1 |
| 141 | US-60 | Agree an optional Definition of Ready | Could | 1 |
| 142 | US-128 | Test recovery and installation of the system | Could | 2 |
| 143 | US-149 | Build and deliver game builds through CI | Could | 2 |
