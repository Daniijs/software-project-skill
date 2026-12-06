# E09 — Implementation (phase F8)

Epic goal: each story is implemented in its own reviewed change, with clean code that follows the agreed architecture and a record of what was really delivered.

## US-78 — Follow a per-story implementation workflow

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — orderly delivery | 2 SP — workflow steps and board updates | US-63, US-72 | F8 |

**As a** developer, **I want** each story to follow the same steps (move the task to In progress, create its branch, write code and tests, open a pull request, move to In review, merge after review, move to Done), **so that** the board and the repository always tell the same story.

```gherkin
Scenario: AC-78-01 Story started
  Given story US-07 is selected
  When the developer says "start US-07"
  Then the skill creates branch feature/US-07-<slug> from the integration branch
  And proposes moving the task to In progress

Scenario: AC-78-02 Story ready for review
  Given the code and tests of US-07 pass locally
  When the developer asks to open the pull request
  Then the skill fills the template with story, criteria and test results
  And proposes moving the task to In review

Scenario: AC-78-03 Merge left to the people
  Given the pull request was approved
  When the skill finishes its part
  Then it does not merge unless the developer explicitly asks
```

## US-79 — Structure the code according to the architecture decisions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — design and code stay aligned | 2 SP — mapping from containers to folders | US-48, US-50 | F8 |

**As a** developer, **I want** the initial code structure to map each container and module of the architecture to folders, **so that** the code reflects the design and reviewers can find things.

```gherkin
Scenario: AC-79-01 Structure proposed
  Given containers "web" and "api"
  When the skill proposes the code structure
  Then each container has its own folder and the mapping is written in the README

Scenario: AC-79-02 Existing structure
  Given an existing codebase with its own layout
  When a new module is added
  Then the skill follows the existing layout

Scenario: AC-79-03 Drift detected
  Given code calls the database directly from the web client
  When the skill reviews the change
  Then it reports the difference from the container diagram
```

## US-80 — Review code against a Clean Code checklist

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — maintainable code | 2 SP — checklist with examples | US-78 | F8 |

**As a** code reviewer, **I want** each change checked for descriptive names, single responsibility, small functions, no dead or commented-out code, clear error handling and comments that explain why, **so that** the code stays maintainable.

```gherkin
Scenario: AC-80-01 Clean change
  Given a pull request that meets every item
  When the skill reviews it
  Then it reports the checklist as passed

Scenario: AC-80-02 Commented-out code
  Given a change containing commented-out code
  When the skill reviews it
  Then it asks to remove it and to rely on version control instead

Scenario: AC-80-03 Comment that explains what
  Given a comment repeating what the next line does
  When the skill reviews it
  Then it proposes removing it or replacing it with the reason behind the code
```

## US-81 — Record the implementation status of each story

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — evidence of what was delivered | 2 SP — record template | US-78 | F8 |

**As a** product owner, **I want** each implemented story recorded with its criteria, the main code changes, the pull request, evidence (screens or outputs) and a status of complete, partial or not done, **so that** I know exactly what was delivered.

```gherkin
Scenario: AC-81-01 Complete story
  Given all criteria of US-07 pass
  When the record is written
  Then the status is complete with links to the pull request and test results

Scenario: AC-81-02 Partial story
  Given one criterion of US-07 fails
  When the record is written
  Then the status is partial and the failing criterion is named

Scenario: AC-81-03 Evidence missing
  Given no test was run for US-07
  When the developer asks to mark it complete
  Then the skill keeps it as not verified and names the missing evidence
```

## US-82 — Document how to run the project locally

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — reproducible setup | 1 SP — run-instructions template | US-68, US-77 | F8 |

**As a** new contributor, **I want** step-by-step instructions to install dependencies, configure environment variables, prepare the database and run the application and its tests, **so that** I can run the project on my machine.

```gherkin
Scenario: AC-82-01 Instructions written
  Given a working application
  When the skill writes the run instructions
  Then each command is listed in order with the expected result

Scenario: AC-82-02 Instructions verified
  Given a host that can run commands
  When the instructions are written
  Then the skill runs them in a clean folder and records the result

Scenario: AC-82-03 External service required
  Given the application needs a database service
  When instructions are written
  Then they explain how to start it locally without real credentials
```
