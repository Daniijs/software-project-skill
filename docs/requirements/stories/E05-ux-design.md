# E05 — User experience design and prototype validation (phase F4)

Epic goal: users can complete their tasks in a prototype before any interface code is written, and the evidence of that validation is honest.

## US-40 — Create a navigation map with screen identifiers

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — every screen has a purpose | 2 SP — map template in Mermaid | US-33 | F4 |

**As a** UX designer, **I want** a navigation map in which each screen has an ID (for example SCR-01) and is linked to at least one story, **so that** no screen exists without a purpose and no story lacks a screen.

```gherkin
Scenario: AC-40-01 Map generated
  Given the functional requirements of a booking app
  When the skill draws the navigation map
  Then each screen has an ID, a name and the stories it serves
  And transitions are labelled with the user action

Scenario: AC-40-02 Story without screen
  Given a UI story not served by any screen
  When the skill checks the map
  Then it reports the story and proposes a screen or a change to an existing one

Scenario: AC-40-03 Screen without story
  Given a screen "Statistics" linked to no story
  When the skill checks the map
  Then it asks whether to add a story or remove the screen
```

## US-41 — Describe one user flow per functional requirement

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — task-level design | 2 SP — flow template with states | US-40 | F4 |

**As a** UX designer, **I want** a user flow for each functional requirement that includes empty, loading, success, error and permission-denied states, **so that** the prototype covers what really happens.

```gherkin
Scenario: AC-41-01 Flow with states
  Given FR "book a free court"
  When the skill writes its flow
  Then it shows the steps from the start screen to the confirmation
  And the empty, loading, error and permission states

Scenario: AC-41-02 Flow derived from criteria
  Given an acceptance criterion of the project describes a full court
  When the flow is written
  Then the flow includes the "court not available" path

Scenario: AC-41-03 Flow too long
  Given a flow with more than seven steps for a frequent task
  When the skill reviews it
  Then it points out the length and proposes shortcuts
```

## US-42 — Guide the prototype and its level of fidelity

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — validate before coding | 3 SP — fidelity choice, tool guide, optional connector | US-40, US-41 | F4 |

**As a** UX designer, **I want** advice on whether to make a wireframe, mockup or navigable prototype (throwaway or evolutionary, horizontal or vertical) and a step-by-step guide for my design tool, **so that** I build the right prototype with the least effort.

```gherkin
Scenario: AC-42-01 Fidelity recommended
  Given the project is in its first design phase
  When the skill recommends a prototype
  Then it recommends a fidelity level and type and explains why

Scenario: AC-42-02 Design tool connector available
  Given the host has a connector to a design tool
  When the developer confirms the screens
  Then the skill can create the frames there and records their links

Scenario: AC-42-03 No design tool available
  Given no connector and no design tool installed
  When the prototype step starts
  Then the skill gives a screen-by-screen specification the developer can draw by hand or in any tool
```

## US-43 — Run a heuristic evaluation of the prototype

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — cheap early check | 2 SP — ten heuristics, severity scale | US-42 | F4 |

**As a** UX designer, **I want** a table with heuristic, screen, problem, severity from 0 to 4 and action, based on Nielsen's ten heuristics, **so that** I find usability problems before testing with users.

```gherkin
Scenario: AC-43-01 Evaluation table
  Given screenshots or descriptions of the prototype screens
  When the skill evaluates them
  Then each finding has heuristic, screen, problem, severity and proposed action

Scenario: AC-43-02 Evaluation by the assistant
  Given the evaluation was done by the assistant
  When it is recorded
  Then it is labelled as expert heuristic review, not as a user test

Scenario: AC-43-03 Prototype not available
  Given only the navigation map exists
  When the developer asks for the evaluation
  Then the skill explains it needs screens and offers to evaluate the flows instead
```

## US-44 — Plan a usability test with real users

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — validation with users | 2 SP — test plan template | US-42 | F4 |

**As a** UX designer, **I want** a usability test plan with 3 to 5 representative users, tasks derived from the acceptance criteria, success measures and a script, **so that** I can validate the prototype with real people.

```gherkin
Scenario: AC-44-01 Plan generated
  Given the prototype covers the bookings epic
  When the skill writes the test plan
  Then it contains participant profile, number, tasks taken from the criteria, measures and script

Scenario: AC-44-02 Task matches a criterion
  Given task "book Court 2 tomorrow at 18:00"
  When the plan is reviewed
  Then the task names the acceptance criterion it comes from

Scenario: AC-44-03 Fewer than three users available
  Given the developer can only reach one person
  When the plan is written
  Then the skill records the limitation and keeps the remaining sessions pending
```

## US-45 — Record usability findings and the changes made

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — closes the validation loop | 1 SP — findings template | US-44 | F4 |

**As a** UX designer, **I want** to record each session's participants, observed problems, severity and the design change applied, **so that** the validation can be shown with evidence.

```gherkin
Scenario: AC-45-01 Findings recorded
  Given the developer reports three sessions with notes
  When the skill writes the findings
  Then each problem lists sessions, severity and the change applied or planned

Scenario: AC-45-02 Sessions not performed
  Given no user session has taken place
  When the findings file is requested
  Then the skill keeps the sessions as planned and writes no findings

Scenario: AC-45-03 Change affects a story
  Given a finding changes the booking flow
  When the change is applied
  Then the affected story criteria are updated and the matrix shows the link
```

## US-46 — Adapt the design phase for products without a graphical interface

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — avoids useless screens | 2 SP — alternatives for CLI, API and library | US-40 | F4 |

**As a** developer of a CLI, API or library, **I want** the design phase to produce command help, API contracts or usage examples instead of screens, **so that** I do not produce useless artifacts.

```gherkin
Scenario: AC-46-01 Command-line tool
  Given the product is a CLI
  When the design phase starts
  Then the skill designs commands, options, messages and exit codes instead of screens

Scenario: AC-46-02 Public API
  Given the product is a REST API
  When the design phase starts
  Then the skill produces endpoint contracts with requests, responses and errors

Scenario: AC-46-03 Usability still validated
  Given a library for other developers
  When validation is planned
  Then the test tasks ask developers to complete a task with the documented examples
```
