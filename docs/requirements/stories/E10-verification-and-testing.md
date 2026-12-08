# E10 — Verification and testing (phase F9)

Epic goal: every requirement is verified at the right level with the right technique, and every result is recorded with evidence.

## US-83 — Write the test plan

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — overall verification strategy | 3 SP — plan template with pyramid and tools per stack | US-37, US-38 | F9 |

**As a** tester, **I want** a test plan describing the test pyramid, which levels apply (static review, unit, integration, acceptance, system, performance, security, usability), the tools for my stack, the environments and the exit criteria, **so that** the whole team knows how the product will be verified.

```gherkin
Scenario: AC-83-01 Plan for a web application
  Given a TypeScript web application with a database
  When the skill writes the test plan
  Then each level has scope, tool, environment and owner

Scenario: AC-83-02 Level not applicable
  Given a CLI without performance requirements
  When the plan is written
  Then the performance level is marked not applicable with the reason

Scenario: AC-83-03 Validation and verification
  Given the plan
  When it is reviewed
  Then it distinguishes checks that the product is built right from checks that it is the right product
```

## US-84 — Write unit tests with Arrange-Act-Assert and FIRST

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — base of the pyramid | 2 SP — rules and examples per language | US-83 | F9 |

**As a** developer, **I want** unit tests that follow Arrange-Act-Assert and are fast, independent, repeatable, self-validating and written with the code, **so that** logic errors are found in seconds.

```gherkin
Scenario: AC-84-01 Test structure
  Given a function that calculates the cancellation fee
  When the skill writes its unit tests
  Then each test has separate arrange, act and assert parts

Scenario: AC-84-02 Dependent tests
  Given two tests that share mutable state
  When the skill reviews them
  Then it makes each test prepare its own data

Scenario: AC-84-03 Slow unit test
  Given a unit test that calls the network
  When the skill reviews it
  Then it moves the call behind a test double or reclassifies the test as integration
```

## US-85 — Name tests after their function, scenario and acceptance criterion

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — failure leads straight to the story | 1 SP — naming rule | US-24 | F9 |

**As a** reviewer, **I want** test names in the form `test_[function]_[scenario]_[expected result]` ending with the acceptance criterion they verify, **so that** a failing test points straight to its story.

```gherkin
Scenario: AC-85-01 Name with criterion
  Given a test for criterion AC-07-02
  When the skill names it
  Then the name describes function, scenario and result and ends with "AC0702"

Scenario: AC-85-02 Language conventions
  Given a language whose test framework uses descriptive strings
  When the test is named
  Then the description contains the same parts and the criterion ID

Scenario: AC-85-03 Test without criterion
  Given a unit test of an internal helper
  When it is named
  Then the name has no criterion ID and the test is not counted as acceptance evidence
```

## US-86 — Use test doubles appropriately

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — isolation without false confidence | 1 SP — guidance on stubs, mocks and fakes | US-84 | F9 |

**As a** developer, **I want** guidance on when to use stubs, mocks or fakes and a reminder that they do not prove the real integration works, **so that** isolation does not hide integration defects.

```gherkin
Scenario: AC-86-01 External service in a unit test
  Given a unit that calls a payment provider
  When the skill writes its test
  Then it replaces the provider with a double and names the double's type

Scenario: AC-86-02 Integration still required
  Given the provider is only tested with doubles
  When the plan is reviewed
  Then the skill adds an integration or contract test against a realistic substitute

Scenario: AC-86-03 Over-mocking
  Given a test where every collaborator is mocked
  When the skill reviews it
  Then it warns that the test checks the implementation instead of the behaviour
```

## US-87 — Design black-box cases from partitions and boundaries

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — systematic input selection | 2 SP — technique with worked table | US-35, US-34 | F9 |

**As a** tester, **I want** equivalence partitions (valid and invalid) and boundary values derived from business rules and data restrictions, presented as a table of cases, **so that** a few tests cover the whole input space.

```gherkin
Scenario: AC-87-01 Partitions derived
  Given BR "age must be between 16 and 99"
  When the skill designs cases
  Then it lists one valid and two invalid partitions with a representative value each

Scenario: AC-87-02 Boundaries derived
  Given the same rule
  When boundary cases are added
  Then the values 15, 16, 17, 98, 99 and 100 appear with expected results

Scenario: AC-87-03 Combination of inputs
  Given a rule depending on membership type and time of day
  When cases are designed
  Then the skill uses a decision table instead of testing every combination
```

## US-88 — Design white-box cases from cyclomatic complexity

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — cover the logic paths | 2 SP — basis path method and example | US-84 | F9 |

**As a** tester, **I want** the cyclomatic complexity of critical functions calculated and one case per independent path, **so that** every decision in the code is exercised.

```gherkin
Scenario: AC-88-01 Complexity calculated
  Given a function with three decisions
  When the skill analyses it
  Then it reports a complexity of 4 and lists four independent paths

Scenario: AC-88-02 Cases per path
  Given the independent paths
  When cases are designed
  Then each path has inputs and the expected result

Scenario: AC-88-03 Function too complex
  Given a function with complexity above 10
  When the skill reports it
  Then it suggests refactoring before writing more tests
```

## US-89 — Apply a static inspection checklist during review

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — find defects without running code | 1 SP — checklist | US-80 | F9 |

**As a** code reviewer, **I want** an inspection checklist covering data defects, control defects, input and output, interfaces and resource handling, **so that** reviews find defects that tests might miss.

```gherkin
Scenario: AC-89-01 Checklist applied
  Given a pull request
  When the reviewer asks for inspection
  Then the skill reports each checklist item with passed, failed or not applicable

Scenario: AC-89-02 Uninitialized value
  Given a variable used before it is assigned
  When the inspection runs
  Then it is reported as a data defect with its line

Scenario: AC-89-03 Unbounded loop
  Given a loop without a guaranteed exit
  When the inspection runs
  Then it is reported as a control defect
```

## US-90 — Plan and write integration tests

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — defects live between components | 3 SP — strategy choice and realistic environment | US-48, US-83 | F9 |

**As a** developer, **I want** integration tests that cross the real interfaces between containers and modules, using a realistic database and controlled substitutes for external services, with a stated integration strategy (bottom-up, top-down, sandwich or big bang), **so that** interface mismatches are found before release.

```gherkin
Scenario: AC-90-01 API and database
  Given an API that stores bookings
  When the skill writes integration tests
  Then they call the API and check the rows stored in a real database engine started for the test

Scenario: AC-90-02 External provider
  Given an external email provider
  When its integration is tested
  Then a controlled substitute returns success, error and timeout responses

Scenario: AC-90-03 Strategy recorded
  Given modules developed in different order
  When the plan is written
  Then the chosen integration strategy and its stubs or drivers are named
```

## US-91 — Cover every acceptance criterion with a test

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — done means accepted | 2 SP — coverage rule and report | US-24, US-85 | F9 |

**As a** product owner, **I want** each acceptance criterion verified by at least one automated or manual test that cites it, **so that** "all criteria pass" is a fact and not an opinion.

```gherkin
Scenario: AC-91-01 Every criterion covered
  Given 30 criteria in the sprint
  When the acceptance coverage is checked
  Then each criterion is cited by at least one test

Scenario: AC-91-02 Criterion without test
  Given AC-07-03 is not cited by any test
  When the coverage is checked
  Then the skill reports it and blocks the story from Done

Scenario: AC-91-03 Manual verification
  Given a criterion that can only be checked by a person
  When it is verified
  Then a manual case with steps, expected result and actual result is recorded
```

## US-92 — Plan and run end-to-end system tests

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — whole flows as users see them | 3 SP — role-based journeys and tool guide | US-91 | F9 |

**As a** tester, **I want** end-to-end tests of each role's main journey in a staging environment, **so that** the complete system works as users experience it. Recovery and installation checks are split into US-128.

```gherkin
Scenario: AC-92-01 Journey per role
  Given roles member and manager
  When the skill plans system tests
  Then each role has a journey from login to its main task

Scenario: AC-92-02 Automated browser test
  Given a web application and a browser automation tool available
  When the journey is automated
  Then the test checks visible results and persisted effects

Scenario: AC-92-03 Regression after a fix
  Given a defect fixed in the booking journey
  When the fix is merged
  Then the journey test runs again before the release
```

## US-93 — Write a performance test from the quality requirements

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — measure, do not assume | 3 SP — load script template with thresholds | US-36 | F9 |

**As a** tester, **I want** a load test script whose workload and pass thresholds come from the performance requirements (percentile latency, throughput, error rate), and the type of test chosen (load, stress, spike, endurance, scalability), **so that** performance claims are measured.

```gherkin
Scenario: AC-93-01 Script generated
  Given NFR "p95 below 2 s with 50 concurrent users"
  When the skill writes the load script
  Then the script simulates 50 users and fails if p95 is 2 s or more or the error rate exceeds 1 percent

Scenario: AC-93-02 Result recorded
  Given the developer ran the test
  When the result is recorded
  Then it includes environment, version, measured percentiles and pass or fail

Scenario: AC-93-03 Test against production
  Given the only environment is production
  When the developer asks to run a stress test
  Then the skill warns about the impact and asks for explicit confirmation
```

## US-94 — Write security test cases from the OWASP Top 10

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — protect users and data | 3 SP — risk checklist per kind of application | US-36 | F9 |

**As a** developer, **I want** security test cases selected from the OWASP Top 10 list that fits my application (web, API or LLM-based), each written as an automated test against my own code, **so that** common vulnerabilities are found before users find them. Dependency audit and vulnerability scanning are split into US-126 and US-127.

```gherkin
Scenario: AC-94-01 Broken access control
  Given two members A and B
  When the skill writes security tests
  Then one test checks that A cannot read or change B's bookings

Scenario: AC-94-02 Injection
  Given an endpoint that receives free text
  When the skill writes security tests
  Then one test sends hostile input and checks it is rejected or stored inertly

Scenario: AC-94-03 LLM-based features
  Given the product sends user text to a language model
  When the skill selects risks
  Then it adds prompt injection and sensitive data disclosure cases from the LLM list
```

## US-95 — Set a coverage target and report coverage

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — find untested code | 1 SP — target rule and report | US-84 | F9 |

**As a** product owner, **I want** a coverage target agreed for the project (for example 80 percent of lines, with any minimum required by a client or organisation), measured on every run and reported per module, **so that** untested areas are visible.

```gherkin
Scenario: AC-95-01 Target agreed
  Given no external requirement
  When the target is proposed
  Then the skill proposes 80 percent of lines and explains that coverage does not prove correctness

Scenario: AC-95-02 External minimum
  Given a client contract requires at least 60 percent
  When the target is set
  Then the CI fails below 60 percent and the plan records 80 percent as the goal

Scenario: AC-95-03 Low-coverage module
  Given a module at 40 percent
  When coverage is reported
  Then the module is listed with the untested files
```

## US-96 — Keep a functional verification matrix

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — one place for all results | 2 SP — matrix template | US-91 | F9 |

**As a** reviewer, **I want** a matrix listing each acceptance criterion, the test that verifies it, the screen or entry point and the latest result with version and date, **so that** the verification status of the product can be read in one place.

```gherkin
Scenario: AC-96-01 Matrix generated
  Given tests that cite criteria
  When the matrix is generated
  Then each criterion row lists its tests and latest result

Scenario: AC-96-02 Result older than the code
  Given a result recorded before the last change to the feature
  When the matrix is generated
  Then the result is marked outdated

Scenario: AC-96-03 Counts
  Given the matrix
  When it is summarised
  Then it shows the number of criteria passed, failed, blocked and planned
```

## US-97 — Handle defects with a debug-fix-regression cycle

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — fixes do not break other things | 1 SP — defect cycle | US-91 | F9 |

**As a** developer, **I want** each failing test to become a recorded defect that is diagnosed, fixed, re-tested and followed by the affected regression tests, **so that** a fix does not create new failures.

```gherkin
Scenario: AC-97-01 Defect recorded
  Given a failing acceptance test
  When the developer reports it
  Then the skill records the defect with steps, expected and actual results

Scenario: AC-97-02 Fix verified
  Given a fix for the defect
  When it is applied
  Then the failing test passes and the related regression tests run again

Scenario: AC-97-03 Test reproduces the bug first
  Given a defect without a test
  When it is fixed
  Then a test that fails before the fix and passes after it is added
```

## US-98 — Provide a manual test case template

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — repeatable manual checks | 1 SP — template | US-91 | F9 |

**As a** tester, **I want** a manual test case template with ID, criterion, preconditions, steps, data, expected result, actual result, evidence, version and status, **so that** manual checks are repeatable and recorded like automated ones.

```gherkin
Scenario: AC-98-01 Case written
  Given a criterion verified manually
  When the case is written
  Then every template field is present

Scenario: AC-98-02 Case executed
  Given the tester ran the case
  When the result is recorded
  Then actual result, evidence, version, date and status are filled

Scenario: AC-98-03 Case not executed
  Given nobody ran the case
  When the matrix is generated
  Then the case appears as planned
```

## US-126 — Audit dependencies for known vulnerabilities

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — most vulnerabilities arrive through dependencies | 1 SP — audit command per stack and record | US-83 | F9 |

**As a** developer, **I want** the dependencies audited for known vulnerabilities with the command of my stack, and high or critical findings recorded with their resolution, **so that** I do not ship known vulnerable packages. (Split from US-94.)

```gherkin
Scenario: AC-126-01 Audit recorded
  Given a Node.js project
  When the audit runs
  Then the result lists high and critical findings with package, version and fix

Scenario: AC-126-02 No fix available
  Given a critical finding without a patched version
  When it is recorded
  Then the skill records the risk, a mitigation and a review date

Scenario: AC-126-03 Development-only dependency
  Given a finding in a tool used only during development
  When the release risk is assessed
  Then the finding is reported separately from production dependencies
```

## US-127 — Scan the project's own environment for vulnerabilities

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — finds configuration and runtime issues | 2 SP — scanner guide and authorization rule | US-101 | F9 |

**As a** developer, **I want** guidance to run an automated vulnerability scanner against my own local or staging environment and record its findings, **so that** configuration and runtime weaknesses are found before release. (Split from US-94.)

```gherkin
Scenario: AC-127-01 Scan of own staging
  Given a staging deployment owned by the developer
  When the scan is planned
  Then the skill gives the scanner command and the fields to record findings by severity

Scenario: AC-127-02 Target not owned
  Given the developer asks to scan a site they do not own
  When the skill answers
  Then it refuses and explains that only the developer's own systems may be tested

Scenario: AC-127-03 Finding fixed
  Given a medium finding was fixed
  When the scan is repeated
  Then the finding is recorded as resolved with the version that fixed it
```

## US-128 — Test recovery and installation of the system

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — relevant for installed or stateful systems | 2 SP — two system test types | US-92 | F9 |

**As a** tester, **I want** recovery tests (restart after a failure, restore from backup) and installation tests (clean install following the documentation) when the product needs them, **so that** the system survives failures and can be installed by others. (Split from US-92.)

```gherkin
Scenario: AC-128-01 Restart after failure
  Given the server process is stopped during a booking
  When it restarts
  Then confirmed bookings are intact and the interrupted one is either complete or absent

Scenario: AC-128-02 Clean installation
  Given a clean machine and the run instructions
  When a tester follows them
  Then the application starts and the result is recorded with the environment

Scenario: AC-128-03 Not applicable
  Given a stateless web page without installation
  When system tests are planned
  Then recovery and installation tests are marked not applicable with the reason
```
