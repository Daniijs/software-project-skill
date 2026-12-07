# E04 — Requirements classification and traceability (phase F3)

Epic goal: every story is translated into classified, verifiable requirements, and any artifact can be traced back to the story that justifies it.

## US-33 — Derive functional requirements from stories

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — what the system does | 2 SP — format and derivation rules | US-31 | F3 |

**As a** developer, **I want** functional requirements with ID, actor, input, observable output and error behaviour, each linked to its stories, **so that** I know exactly which operations to implement.

```gherkin
Scenario: AC-33-01 Requirement derived
  Given the story "book a free court"
  When the skill classifies it
  Then it writes FR-nn "The system lets a member book a free court for a chosen slot" linked to the story

Scenario: AC-33-02 One story, several functions
  Given a story whose criteria include searching and booking
  When the skill classifies it
  Then it writes one functional requirement per observable operation

Scenario: AC-33-03 Implementation detail in the requirement
  Given a draft requirement "The system stores the booking in PostgreSQL"
  When the skill reviews it
  Then it removes the technology and keeps the observable behaviour
```

## US-34 — Derive information requirements

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — data the system keeps | 2 SP — entity template | US-31 | F3 |

**As a** developer, **I want** information requirements listing each entity with meaning, attributes, identity, relationships, data restrictions and retention, **so that** the data model has a verified source.

```gherkin
Scenario: AC-34-01 Entity defined
  Given stories about bookings and members
  When the skill writes information requirements
  Then each entity has meaning, attributes, identifier and relationships

Scenario: AC-34-02 Data restriction
  Given a member phone number
  When the attribute is written
  Then the expected format and whether it is mandatory are stated

Scenario: AC-34-03 Personal data
  Given an entity holding personal data
  When the requirement is written
  Then its retention period is stated or marked as a decision for the product owner
```

## US-35 — Derive business rules

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — limits and policies | 2 SP — rule format with owner | US-31 | F3 |

**As a** product owner, **I want** business rules written as conditions, limits or invariants with their source and owner, **so that** policies are enforced and verified explicitly.

```gherkin
Scenario: AC-35-01 Rule from interview
  Given minutes 01 state "a member can hold at most two active bookings"
  When the skill writes business rules
  Then BR-nn states the limit and cites minutes 01 as its source

Scenario: AC-35-02 Rule without source
  Given a rule the skill inferred
  When it is written
  Then it is marked as an assumption to confirm with the owner

Scenario: AC-35-03 Rule linked to criteria
  Given BR-nn
  When the rule is saved
  Then it lists the acceptance criteria that test it, or "missing" if none exists
```

## US-36 — Write measurable non-functional requirements

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — quality must be verifiable | 3 SP — ISO/IEC 25010 checklist and measurable format | US-31 | F3 |

**As a** product owner, **I want** non-functional requirements organized by quality characteristic (usability, performance efficiency, security, reliability, maintainability, compatibility, portability), each with operation, conditions, threshold and measurement method, **so that** quality claims can be tested.

```gherkin
Scenario: AC-36-01 Measurable requirement
  Given the need "the booking page must be fast"
  When the skill writes the requirement
  Then it states the operation, the workload, a percentile threshold and how it is measured

Scenario: AC-36-02 Unsupported number
  Given no evidence for a target response time
  When the skill proposes "p95 below 2 s with 50 concurrent users"
  Then the target is marked proposed with the decision needed to confirm it

Scenario: AC-36-03 Characteristic not considered
  Given a project with personal data and no security requirement
  When the skill checks the quality characteristics
  Then it reports security as missing and proposes requirements for it
```

## US-37 — Define how each business rule and quality requirement is verified

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — links requirements to tests | 2 SP — method table | US-35, US-36 | F3 |

**As a** tester, **I want** each business rule and non-functional requirement to name its verification method (acceptance test, load test, security scan, usability test, review), **so that** every requirement has a planned check.

```gherkin
Scenario: AC-37-01 Performance requirement
  Given NFR-nn about response time
  When its verification is defined
  Then the method is a load test with the workload of the requirement

Scenario: AC-37-02 Usability requirement
  Given NFR-nn "a new member books a court in under 2 minutes"
  When its verification is defined
  Then the method is a timed task with representative users

Scenario: AC-37-03 Not verifiable
  Given a requirement with no possible check
  When the skill defines verification
  Then it asks to rewrite the requirement until it can be verified
```

## US-38 — Build the traceability matrix

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — evidence that nothing is missing | 3 SP — matrix template and checks | US-33, US-34, US-35, US-36 | F3 |

**As a** reviewer, **I want** a matrix linking each story to its requirements, screens, architecture element, decisions, acceptance criteria, tests and results, readable in both directions, **so that** I can find what justifies and what verifies each artifact.

```gherkin
Scenario: AC-38-01 Matrix created
  Given classified requirements
  When the skill builds the matrix
  Then every story row lists its requirements and acceptance criteria
  And columns of later phases are marked pending

Scenario: AC-38-02 Orphan requirement
  Given a requirement linked to no story
  When the matrix is built
  Then the skill reports it as orphan and asks whether to link it or remove it

Scenario: AC-38-03 Reverse lookup
  Given a failing test named after AC-05-02
  When the reviewer searches the matrix for AC-05-02
  Then they find story US-05 and its requirements
```

## US-39 — Keep the traceability matrix current

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — a stale matrix misleads | 2 SP — update rule in every phase | US-38 | F3–F10 |

**As a** developer, **I want** every phase that creates screens, decisions, code or tests to update the matrix and show missing links as pending, **so that** the matrix never claims more than exists.

```gherkin
Scenario: AC-39-01 New artifact linked
  Given the architecture phase adds container "API"
  When the phase closes
  Then the stories served by the API show "API" in the matrix

Scenario: AC-39-02 Story removed
  Given story US-12 is removed from scope
  When the matrix is updated
  Then its requirements are flagged for review instead of silently deleted

Scenario: AC-39-03 Test not executed
  Given a test is written but not run
  When the matrix is updated
  Then its result column shows "planned", not "passed"
```
