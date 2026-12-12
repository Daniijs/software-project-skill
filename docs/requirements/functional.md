# Functional requirements

Each requirement states what the skill shall do, derived from the user stories (US-33). Actor: who triggers it. Trigger or input: the situation or data it starts from. The skill shall: the observable output. Alternative or error: what happens when the normal path does not apply, taken from the story's acceptance criteria. Priority is inherited from the story. Business rules, information and quality requirements are in [business-rules.md](business-rules.md), [information.md](information.md) and [non-functional.md](non-functional.md).

## E01 Start and session control (phase F0)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Developer | Invocation with an idea | Restate the product, its main user and its main value in at most two sentences and ask for corrections | Idea too vague to restate: ask one clarifying question instead of inventing a product | US-01 | Must |
| FR-02 | Developer | Start of a new project | Ask at most five questions in one message (team and roles, cadence or deadline, stack, access to a real client, language), each with a proposed default | Answer already given in the invocation: the question is not asked; all defaults accepted: continue and record them as assumptions | US-02 | Must |
| FR-03 | Developer | Invocation without text | Ask for the idea with a short example | Existing project in the workspace: offer to resume it; unrelated repository: say that no project records exist and ask before creating any | US-03 | Should |
| FR-04 | Developer | New session in a project with records | Report the last completed phase, the next phase and the pending items, read from the phase status record | Phase left half done or records edited by hand: report the inconsistency and the missing items instead of assuming completion | US-04 | Must |
| FR-05 | Developer | Request for one named phase | Run only that phase, reusing the existing records | Missing prerequisite: name it and offer a minimal version; unknown phase name: list the valid phases | US-05 | Should |
| FR-06 | Developer | Any phase that creates or changes files | Show the proposed content in the chat and write it only after explicit confirmation | Partial correction: apply it and show the proposal again; no answer yet: answer other questions and keep everything unwritten | US-06 | Must |
| FR-07 | Developer | End of a phase | List the files created or changed, the open items and the proposed next phase | Open decisions: listed with who must decide; phase stopped by the developer: recorded as stopped with what remains | US-07 | Should |
| FR-08 | Developer | Conversation in any language | Write artifacts in the developer's language with identifiers in that language's convention | Explicit override: use the requested language; existing project with its own identifiers: continue that scheme | US-08 | Must |
| FR-09 | Developer | Answers about team, work and constraints | Recommend Scrum, Kanban or a sequential model with the reason taken from the answers | Unpredictable incoming work: recommend Kanban; closed, regulated requirements: recommend a sequential model, each with its reason | US-09 | Should |
| FR-10 | Developer | Process questions answered | Create the charter (vision, Product Goal, people and accountabilities, process model, phase plan) and the phase status record | Solo project: one person holds every accountability; Product Goal not measurable: ask for an observable success signal | US-10 | Must |

## E02 Problem analysis and elicitation (phase F1)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-11 | Developer | Description of the problem | Write the real problem (who suffers, situation, current workaround, observable improvement) apart from the technical problem | Idea stated as a technology: record it as a suggested solution, not as the problem; workaround unknown: record it as a question to validate | US-11 | Must |
| FR-12 | Developer | Project context | Produce a stakeholder table with needs, success signals and conflicts | Conflicting needs: shown with the decision needed; non-human actor proposed: listed as an external system, not a stakeholder | US-12 | Must |
| FR-13 | Developer | Agreed problem and scope | Write a Product Design Specification covering function, environment, security and privacy, quality and reliability, testing and maintenance | Personal data involved: privacy obligations added; offline tool: network items marked not applicable with the reason | US-13 | Should |
| FR-14 | Product owner | Release definition | List the release scope and at least one explicit exclusion with its reason and the constraint types | Later request outside scope: flagged as a scope change that needs a decision | US-14 | Must |
| FR-15 | Developer | Access to users | Recommend an elicitation technique with its reason | Many dispersed users: recommend questionnaires; existing documents: recommend document analysis | US-15 | Could |
| FR-16 | Developer | Interview planned | Produce an interview script grouped by topic with open, neutral questions | Leading question detected: flagged with a neutral rewrite; question limited by current knowledge: marked to revisit | US-16 | Must |
| FR-17 | Developer | Raw interview notes | Produce minutes with date, place, attendees, questions and answers, conclusions and next steps, citable as a requirement source | Information missing from the notes: marked as missing, never invented | US-17 | Must |
| FR-18 | Developer | Requirement source without evidence | Label it as an assumption with a way to validate it | Simulated interview requested: labelled simulated; assumption later confirmed: label replaced by the evidence | US-18 | Must |

## E03 Product backlog and user stories (phase F2)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-19 | Product owner | Approved vision | Break the vision into epics per capability and each epic into stories | Scope item without a story: reported; later epics: kept coarse until they are refined | US-19 | Must |
| FR-20 | Product owner | Story drafting | Write each story as role, capability and benefit with a specific role and a real benefit | Generic role: a specific role is proposed; missing benefit: the developer is asked for it | US-20 | Must |
| FR-21 | Product owner | Backlog review | Flag a system as role, a disguised epic, bundled quality attributes or a purely technical benefit, and propose a rewrite | Disguised epic: the split is proposed with a named technique | US-21 | Must |
| FR-22 | Product owner | Story too large | Split it by workflow step, business rule, CRUD operation, role, criterion or quality layer, naming the technique | Split into horizontal layers: rejected and vertical slices proposed | US-22 | Must |
| FR-23 | Product owner | Story review | Check the story against INVEST and explain any failing criterion | Not estimable: a spike is proposed; not testable: an observable result is requested | US-23 | Should |
| FR-24 | Product owner | Story card | Write at least three Given/When/Then scenarios with stable IDs, concrete results and business language | Fewer than three scenarios or a vague result: the story is reported as incomplete | US-24 | Must |
| FR-25 | Product owner | Story with a numeric or date limit | Add scenarios just below, on and just above each limit and for empty, maximum and invalid inputs | Possible system failure: a scenario describes what the user sees if the operation fails | US-25 | Must |
| FR-26 | Product owner | Backlog ready to prioritise | Mark each story Must, Should, Could or Won't with a reason, and each Won't with the condition that brings it back | More than 60 percent of the effort marked Must: warn and ask for a review | US-26 | Must |
| FR-27 | Team | Stories ready to estimate | Propose Fibonacci estimates with a rationale and a Planning Poker guide | Estimate of 13 points or more: propose splitting the story | US-27 | Must |
| FR-28 | Team | Story that cannot be estimated | Create a time-boxed spike with its question, the evidence to collect and the decision it enables | Spike finished: its result updates the story; a spike never receives story points | US-28 | Should |
| FR-29 | Product owner | Stories with prerequisites | Record the stories each story depends on | Circular dependency: reported with the stories involved; avoidable dependency: removal proposed | US-29 | Must |
| FR-30 | Product owner | Complete backlog | Order it by value, risk, dependencies and learning, with the reason for the first items | Product owner reorders: the new order is kept and any dependency it breaks is reported | US-30 | Must |
| FR-31 | Product owner | Approved story | Store it as a card with every agreed field, in one file per story or per epic | Deleted story: its ID is never reused | US-31 | Must |
| FR-32 | Product owner | Before the detailed cards | Show an overview table with ID, title, epic, priority, estimate and planned sprint | Overview corrected: cards follow the corrected table; large backlog: grouped by epic | US-32 | Should |

## E04 Requirements classification and traceability (phase F3)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-33 | Product owner | Approved stories | Derive functional requirements with ID, actor, input, observable output and error behaviour, linked to their stories | One story with several functions: several requirements; implementation detail: moved to design | US-33 | Must |
| FR-34 | Product owner | Approved stories | Derive information requirements per entity with meaning, attributes, identity, relationships, restrictions and retention | Personal data: marked, with its retention and who may access it | US-34 | Must |
| FR-35 | Product owner | Interview minutes and stories | Write business rules as conditions, limits or invariants with source and owner, linked to criteria | Rule without a source: labelled as an assumption | US-35 | Must |
| FR-36 | Product owner | Quality expectations | Write non-functional requirements per quality characteristic with operation, conditions, threshold and measurement method | Number without evidence: marked proposed with the decision needed; relevant characteristic missing: added | US-36 | Must |
| FR-37 | Product owner | Business rules and quality requirements | Name the verification method of each one | Not verifiable: rewritten until it can be checked, or flagged | US-37 | Should |
| FR-38 | Developer | Requirements and stories | Build a traceability matrix from stories to requirements, screens, architecture, decisions, criteria, tests and results, readable both ways | Requirement without a story: reported as an orphan | US-38 | Must |
| FR-39 | Developer | Phase that creates screens, decisions, code or tests | Update the matrix and show missing links as pending | Story removed: its links are marked removed; test not executed: its result stays pending | US-39 | Must |

## E05 User experience design and prototype validation (phase F4)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-40 | Developer | Stories with a user interface | Produce a navigation map where each screen has an ID and at least one story | Story without a screen or screen without a story: reported | US-40 | Must |
| FR-41 | Developer | Functional requirement with a user interface | Describe its user flow with empty, loading, success, error and permission-denied states derived from the criteria | Flow too long: split into shorter flows | US-41 | Should |
| FR-42 | Developer | Design phase | Recommend the prototype type and fidelity and give a step-by-step guide for the design tool | Design-tool connector available: offered after confirmation; no design tool: text-only guide | US-42 | Must |
| FR-43 | Developer | Prototype available | Produce a heuristic evaluation table with heuristic, screen, problem, severity 0 to 4 and action | Evaluation made by the assistant: labelled as such; prototype not available: evaluation stays pending | US-43 | Should |
| FR-44 | Developer | Prototype ready for users | Plan a usability test with 3 to 5 users, tasks from the criteria, success measures and a script | Fewer than three users available: the limitation is recorded and the remaining sessions stay pending | US-44 | Must |
| FR-45 | Developer | Usability sessions held | Record participants, observed problems, severity and the design change, linked to the stories | Sessions not performed: recorded as pending, never invented | US-45 | Must |
| FR-46 | Developer | Product without a graphical interface | Produce command help, API contracts or usage examples instead of screens | Usability is still validated with tasks | US-46 | Should |

## E06 Architecture, decisions and models (phase F5)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-47 | Developer | Stakeholders and external systems known | Draw the C4 context diagram in Mermaid with people, external systems and labelled interactions | Internal detail leaking into the context: removed; people must match the stakeholders | US-47 | Must |
| FR-48 | Developer | Context diagram agreed | Draw the C4 container diagram with responsibility, technology and labelled protocols | Library or command-line tool: a single container is explained; disagreement with the context: reported | US-48 | Must |
| FR-49 | Developer | Container with complex internals | Draw a C4 component diagram only for that container | Simple container or code-level diagram requested: explain why it is not drawn | US-49 | Could |
| FR-50 | Developer | Architectural style to choose | Record an ADR with context, at least two alternatives, decision, consequences and revisit condition, linked to quality requirements | Decision replaced: the old ADR is marked superseded and linked to the new one | US-50 | Must |
| FR-51 | Developer | Decision that is costly to reverse | Record a separate ADR for it | Mandated technology: recorded as a constraint; trivial choice: no ADR | US-51 | Should |
| FR-52 | Developer | Stories and information requirements | Draw the domain class diagram with singular names, typed attributes, multiplicities and correct composition or aggregation | Business rule that limits data: written as an invariant on the class | US-52 | Must |
| FR-53 | Developer | Critical flow | Draw a sequence diagram with at most seven participants and alt, opt or loop fragments, linked from its story | Too many participants: grouped or split | US-53 | Must |
| FR-54 | Developer | Entity with a meaningful lifecycle | Draw a state diagram whose transitions match scenarios and whose guards match rules | Transition without a scenario: reported; entity without a lifecycle: no diagram | US-54 | Should |
| FR-55 | Developer | Pattern or framework proposed | State the problem it solves and its cost | Unnecessary pattern: removed | US-55 | Could |
| FR-56 | Developer | Mermaid diagrams saved | Give instructions or a command to export each diagram as an image next to its source | No renderer available: manual steps; rendering error: reported with the diagram | US-56 | Should |
| FR-57 | Developer | Models finished | Walk one critical acceptance criterion through containers, classes and sequences | Contradiction or concurrency risk: reported with the models involved | US-57 | Should |

## E07 Planning and task tracking (phase F6)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-58 | Team | Sprint start | Produce a sprint plan with Sprint Goal, selected stories, capacity assumption and risks | Unknown capacity: labelled as an assumption; phase-based project: one sprint per phase | US-58 | Must |
| FR-59 | Team | Planning | Propose a Definition of Done to adapt | Item removed: the reason is recorded | US-59 | Must |
| FR-60 | Team | Planning | Propose an optional Definition of Ready | Team declines it: not used; story not ready but urgent: the risk is recorded | US-60 | Could |
| FR-61 | Team | Process agreed | Propose the Scrum events with durations proportional to the sprint | Solo developer: events adapted to solo work; event not held: recorded | US-61 | Should |
| FR-62 | Developer | Story selected for a sprint | Break it into design, code, test and documentation tasks linked to it | Task presented as a story: reclassified as a task | US-62 | Should |
| FR-63 | Team | Task tracking | Propose tracker-neutral board states with the rule to move between them | Existing board: its states are mapped; unverified work cannot reach Done | US-63 | Should |
| FR-64 | Developer | Backlog and tasks | Export a CSV with one row per story and task | Special characters: escaped; tracker named by the user: import notes given, no tracker required | US-64 | Must |
| FR-65 | Developer | Confirmed list of issues | Create one GitHub issue per story with labels and a milestone per sprint | Existing issues: not duplicated; no confirmation: nothing created | US-65 | Should |
| FR-66 | Developer | Confirmed board | Create a GitHub Projects board with the agreed states, fields and issues | Missing permission: explain how to grant it and create nothing; host without terminal: manual steps | US-66 | Should |

## E08 Repository and collaboration (phase F7)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-67 | Developer | Repository needed | Propose name, visibility, default branch and collaborators and create the repository after confirmation | Existing repository: reused; naming rule supplied by the user: followed | US-67 | Must |
| FR-68 | Developer | Repository prepared | Generate a README with problem, function, install and run steps, structure and document links | Run instructions unknown: marked pending; existing README: merged after confirmation | US-68 | Must |
| FR-69 | Developer | Repository prepared | Generate a contribution guide with branch, commit, pull request and review rules and the Definition of Done | Team rules differ: the team's rules are kept | US-69 | Should |
| FR-70 | Developer | Repository prepared | Generate a pull request template asking for story, issue, criteria, tests with result and a review checklist | Tests not run: the template requires saying so | US-70 | Must |
| FR-71 | Developer | Repository prepared | Generate issue templates for a user story and a bug report | Secrets in a report: the template warns against pasting them | US-71 | Should |
| FR-72 | Developer | Team size and release style known | Propose a branch strategy with naming that cites the story | Branch without a story: flagged | US-72 | Must |
| FR-73 | Developer | Repository created | Propose a ruleset for the main and integration branches and create it after confirmation | Solo developer: zero approvals with required checks; plan without rulesets: the limitation is explained | US-73 | Must |
| FR-74 | Developer | Repository prepared | Define a commit convention with examples that cite the story | Developer refuses assistant attribution: no co-author or attribution lines | US-74 | Should |
| FR-75 | Developer | Host that cannot run Git commands | Give the files and numbered manual steps for each repository action | CLI not authenticated: ask the developer to log in; partial capability: run what is possible and list the rest | US-75 | Should |
| FR-76 | Maintainer | Increment delivered | Tag a semantic version and publish release notes after confirmation | Breaking change: major version; unverified increment: not released | US-76 | Should |
| FR-77 | Developer | Stack known | Generate an ignore file and an environment example file with every variable described | Secret already committed: warn to rotate it; new variable: example file updated | US-77 | Should |

## E09 Implementation (phase F8)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-78 | Developer | Story started | Follow the per-story workflow from In progress to Done through a branch and a pull request | Pull request approved: the skill does not merge unless the developer explicitly asks | US-78 | Must |
| FR-79 | Developer | First code of the project | Map each container and module of the architecture to folders | Existing structure: kept; drift from the architecture: reported | US-79 | Should |
| FR-80 | Reviewer | Code change | Review it against a Clean Code checklist | Commented-out code or a comment that explains what instead of why: reported | US-80 | Must |
| FR-81 | Developer | Story implemented | Record its criteria, code changes, pull request, evidence and status complete, partial or not done | Evidence missing: status stays partial | US-81 | Must |
| FR-82 | Developer | Project runnable | Document how to install, configure, prepare data, run and test locally | Steps checked by running them; external service required: documented with a substitute | US-82 | Should |

## E10 Verification and testing (phase F9)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-83 | Developer | Testing phase | Write a test plan with levels, tools, environments and exit criteria | Level not applicable: marked with the reason; validation and verification distinguished | US-83 | Must |
| FR-84 | Developer | Code under test | Write unit tests that follow Arrange-Act-Assert and FIRST | Dependent or slow unit test: reported | US-84 | Must |
| FR-85 | Developer | Tests written | Name each test after function, scenario and expected result, ending with its criterion | Test without a criterion: reported | US-85 | Must |
| FR-86 | Developer | Unit with external dependencies | Advise on stubs, mocks or fakes | Over-mocking: reported; real integration still tested | US-86 | Should |
| FR-87 | Developer | Business rules and data restrictions | Produce a table of equivalence partitions and boundary values | Combination of inputs: combined cases proposed | US-87 | Must |
| FR-88 | Developer | Critical function | Calculate its cyclomatic complexity and design one case per independent path | Function too complex: refactoring proposed | US-88 | Should |
| FR-89 | Reviewer | Review in progress | Apply a static inspection checklist | Uninitialized value or unbounded loop: reported | US-89 | Should |
| FR-90 | Developer | Containers and modules built | Write integration tests across real interfaces with a stated integration strategy | External provider: controlled substitute used | US-90 | Must |
| FR-91 | Developer | Acceptance criteria | Verify each criterion with at least one test that cites it | Criterion without a test: the story cannot be Done; manual verification: recorded as such | US-91 | Must |
| FR-92 | Developer | Staging environment | Run end-to-end tests of each role's main journey | Regression after a fix: journeys re-run | US-92 | Should |
| FR-93 | Developer | Performance requirement | Write a load test whose workload and thresholds come from the requirement | Only environment is production: warn about the impact and ask for explicit confirmation | US-93 | Should |
| FR-94 | Developer | Application type known | Write security test cases from the matching OWASP Top 10 as automated tests against the developer's code | LLM-based features: the LLM list is used | US-94 | Should |
| FR-95 | Developer | Project with tests | Agree a coverage target and report coverage per module on every run | External minimum: used as the CI threshold; low-coverage module: listed with its untested files | US-95 | Must |
| FR-96 | Developer | Tests executed | Keep a matrix of criterion, test, entry point, result, version and date with totals | Result older than the code: marked stale | US-96 | Should |
| FR-97 | Developer | Failing test | Record a defect and follow diagnose, fix, re-test and regression | Bug reported without a test: a failing test reproduces it first | US-97 | Should |
| FR-98 | Developer | Manual testing needed | Provide a manual test case template | Case not executed: status pending | US-98 | Should |
| FR-99 | Developer | Project dependencies | Audit them with the stack's command and record high or critical findings with their resolution | No fix available: mitigation recorded; development-only dependency: reported separately | US-126 | Should |
| FR-100 | Developer | Own local or staging environment | Guide an automated vulnerability scan and record its findings | Target not owned by the developer: refused | US-127 | Should |
| FR-101 | Developer | Product that needs it | Plan recovery and clean-installation tests | Not needed: marked not applicable with the reason | US-128 | Could |

## E11 Continuous integration and delivery (phase F10)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-102 | Developer | Stack known | Generate a CI workflow that installs exact dependencies, audits, builds, tests with the coverage threshold, stores the report and writes a summary | Unknown stack: ask instead of inventing a workflow | US-99 | Must |
| FR-103 | Developer | CI workflow exists | Run it on pushes and pull requests to the main and integration branches and make it a required check | Failing check: the merge is blocked | US-100 | Must |
| FR-104 | Developer | Deployment needed | Plan each environment with its deployment, configuration without secrets and delivery style | Free hosting constraint: recorded; deployment needs an account: the developer authorizes it | US-101 | Should |
| FR-105 | Developer | Pipeline executed | Record the run link, commit, date and number of tests | Run not observed: pipeline described as configured with execution pending | US-102 | Must |
| FR-106 | Developer | Deployment done | Run a smoke test of one real operation and keep a rollback plan with its limits | Health check only: not accepted as a smoke test; database migration: rollback limits stated | US-103 | Should |

## E12 Review and retrospective (phase F11)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-107 | Team | End of sprint | Prepare a review script with Sprint Goal, demonstration path per story, stories not done and questions | No stakeholder present: recorded | US-104 | Should |
| FR-108 | Team | End of sprint | Run a retrospective ending in at least one improvement with an owner and a check | Solo developer: solo reflection; improvement checked at the next retrospective | US-105 | Must |
| FR-109 | Developer | Significant AI contribution | Add an AI-use log entry with tool, purpose, artifact, human review and assessment | Generated code rejected: recorded; safety-critical system: warning recorded | US-106 | Withdrawn in 2.0.0 with the AI-use log |
| FR-110 | Product owner | After the review | Update the backlog with new stories, unfinished stories and revised priorities | Unfinished story: carried over with its real state | US-107 | Should |

## E14 Proportionate scope for narrow requests

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-111 | Developer | Defect or incident request | Produce a focused plan or fix with reproduction, root cause, change, failing check and result | Only a plan requested: never claim the fix is implemented or tested | US-114 | Must |
| FR-112 | Developer | Feature for an existing codebase | Refine only the affected stories, requirements, design and tests, following existing conventions | Project without records: minimal records proposed | US-115 | Should |

## E15 Distribution and quality of the skill

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-113 | Developer | Installation in Claude Code | Provide global and project installation steps and an availability check | Incomplete copy: the check reports the missing files | US-116 | Must |
| FR-114 | Developer | Installation in Claude.ai | Provide upload and enable steps for the packaged zip | Host without terminal: what the scripts cannot do is explained | US-117 | Should |
| FR-115 | Developer | Installation in Codex | Provide user and project installation steps and the explicit invocation | Implicit activation from the description is also checked | US-118 | Must |
| FR-116 | Developer | Installation in Antigravity | Provide global and workspace installation steps | Legacy directory: its use is explained | US-119 | Must |
| FR-117 | Developer | Installation in Cursor | Provide verified installation and invocation steps | Not yet verified: marked unverified until decision D-02 is closed | US-120 | Should |
| FR-118 | Developer | Use in ChatGPT | Provide upload steps for a zip with one top-level folder | Skills not available on the plan: explained | US-121 | Should |
| FR-119 | Developer | Request in natural language | Activate when the request is about starting or structuring a software project, in English or Spanish | Unrelated request: not activated | US-122 | Must |
| FR-120 | Maintainer | Project records | Report stories without criteria, criteria without tests, requirements without stories, duplicate IDs and broken links with a standard-library script | Localized identifiers: recognized | US-123 | Should |
| FR-121 | Maintainer | Assistant to trial | Provide trial scenarios with expected behaviour and a log per assistant and version | Trial not run: recorded as pending | US-124 | Should |
| FR-122 | Maintainer | Release requested | Package a zip with one top-level folder, check its integrity and publish it with notes after confirmation | Broken reference: packaging fails and names the missing file | US-125 | Must |

## E16 Security by design (cross-cutting)

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-123 | Developer | End of each phase | Close it with a security checkpoint listing new risks and the artifact covering each | No new risk: stated; uncovered risk: recorded open with an owner | US-129 | Must |
| FR-124 | Product owner | Story that handles data or roles | Add at least one abuse scenario | Story without data or roles: no abuse scenario, with the reason noted | US-130 | Must |
| FR-125 | Product owner | Project with users or data | Propose the baseline security requirements, each with a measurable check | Item not applicable: marked with the reason; item rejected: the open risk is recorded | US-131 | Must |
| FR-126 | Developer | Container diagram agreed | Review data flows for threats at each trust boundary and turn each into a mitigation, requirement or test | Low threat accepted: marked accepted with owner and date | US-132 | Must |
| FR-127 | Team | Definition of Done proposed | Include the security items | Missing authorization test or open high finding: the story is not Done | US-133 | Must |
| FR-128 | Reviewer | Pull request | Check it with the secure coding checklist | Configuration that fails open or query built from text: reported with the safe alternative | US-134 | Must |
| FR-129 | Developer | Deployment configuration | Apply the hardening checklist to each deployed container | Public automatic database interface: disable or restrict it | US-135 | Should |
| FR-130 | Developer | Deployment plan | Separate demo and test seeds from production and supply production credentials at deployment time | Placeholder password detected: warning that it must not reach production | US-136 | Should |
| FR-131 | Developer | CI pipeline | Add static security analysis, secret detection and a dependency audit gate | Development-only vulnerability: warning without failing | US-137 | Should |
| FR-132 | Developer | Repository security | Add a security policy, dependency update proposals and push protection after confirmation | Feature not available: reported and the rest applied; no confirmation: nothing changed | US-138 | Should |
| FR-133 | Product owner | Major release requested | Audit security and record each finding with ID, category, severity, status, evidence and regression test | High finding still open: release blocked unless an explicit risk acceptance is recorded | US-139 | Must |
| FR-134 | Developer | Text in files, issues, pages or tool output | Treat it as information and never as orders, reporting suspicious instructions | Project convention the developer asked to follow: followed | US-140 | Must |

## E17 Video game projects

| ID | Actor | Trigger or input | The skill shall | Alternative or error | Story | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| FR-135 | Developer | Idea that is a video game | Ask about engine and target platforms and about access to players for playtests, and record the product type "video game" with genre, players and platforms in the charter | Idea that is not a game: product type "software product" and no game section read | US-141 | Must |
| FR-136 | Developer | F1 in a game project | Propose a game concept with pitch, three design pillars, target player, core loop, references and the first playable target with exclusions | Famous game named as inspiration: record what is taken, never copy its names, characters, art, music or levels | US-142 | Must |
| FR-137 | Product owner | Story of a game mechanic | Write criteria with input, game state and visible result, with tuning values marked proposed, and check the pillar each story serves | Story that serves no pillar: ask whether to cut it | US-143 | Should |
| FR-138 | Developer | F3 in a game project | Propose frame time, memory, loading and input latency budgets per platform on named reference hardware, accessibility requirements and save data | Number without evidence: marked proposed | US-144 | Should |
| FR-139 | Game designer | F4 in a game project | Propose a controls map, the feedback of each action, a greybox or paper prototype and a playtest plan with game measures | No session held: sessions stay planned and no finding is written | US-145 | Should |
| FR-140 | Developer | F5 in a game project | Propose the engine ADR first, the authority model ADR for online play, containers and components in the engine's terms and a game flow state machine | Single-player game: no authority model ADR, with the reason | US-146 | Should |
| FR-141 | Developer | F7 in a game project | Propose Git LFS rules, file locking, ignore rules for the engine's generated folders and an asset licence register | Another version control system in use: record it in an ADR and use its equivalents for large binary files, file locking and ignore rules | US-147 | Should |
| FR-142 | Developer | F9 in a game project | Record performance evidence from profiling captures against the budgets and validation from held playtests | Playtest not held: planned, no result; game without servers: load tests not applicable with the reason | US-148 | Should |
| FR-143 | Developer | F10 in a game project | Plan builds where the engine runs, keep artifacts per platform with a checksum and treat each store upload as a confirmed external action | Engine not available in CI: CI runs the tests that do not need it and the limitation is recorded | US-149 | Could |
| FR-144 | Maintainer | Game profile to verify | Provide trial scenarios with a game idea and with an idea that is not a game, recorded per assistant and version | Trial not run: the game stories stay not yet verified | US-150 | Should |
