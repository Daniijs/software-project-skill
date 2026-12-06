# E02 — Problem analysis and elicitation (phase F1)

Epic goal: the team knows whose problem it solves, what it must and must not do, and keeps honest evidence of where each requirement came from.

## US-11 — Separate the real problem from the technical problem

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — foundation of scope | 2 SP — template and guidance | US-10 | F1 |

**As a** product owner, **I want** the real problem (who suffers, in which situation, current workaround, observable improvement) written apart from the technical problem (what must be built and under which constraints), **so that** we solve a need instead of a technology wish.

```gherkin
Scenario: AC-11-01 Both problems described
  Given a confirmed idea for a club booking app
  When the skill writes the problem analysis
  Then the real problem names the affected people, their current workaround and the improvement sought
  And the technical problem names the system to build and its constraints

Scenario: AC-11-02 Idea stated as a technology
  Given the idea "a blockchain app for my club"
  When the skill analyses the problem
  Then it asks which need the club has
  And it records blockchain as a suggested solution, not as the problem

Scenario: AC-11-03 Workaround unknown
  Given the developer does not know how the users work today
  When the skill writes the real problem
  Then the current workaround is marked unknown and listed as an interview question
```

## US-12 — Map stakeholders with needs and conflicts

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — prevents forgotten users | 2 SP — table and conflict prompt | US-11 | F1 |

**As a** product owner, **I want** a table of stakeholders with their needs, success signals and conflicts between them, **so that** no affected group is left out of the backlog.

```gherkin
Scenario: AC-12-01 Stakeholders identified
  Given the problem analysis of a booking app
  When the skill proposes stakeholders
  Then it includes users, customers, operators, maintainers and other affected people with one need each

Scenario: AC-12-02 Conflicting needs
  Given members want to book any time and the club manager wants to reserve courts for lessons
  When the skill records stakeholders
  Then the conflict is written explicitly and becomes an open question for the product owner

Scenario: AC-12-03 Non-human actor proposed as stakeholder
  Given an external payment provider
  When the skill records it
  Then it is listed as an external system, not as a stakeholder with user stories
```

## US-13 — Write a Product Design Specification

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — completes the technical problem | 2 SP — six-section template | US-11 | F1 |

**As a** developer, **I want** a Product Design Specification covering function, environment (software, hardware, users), security and privacy, quality and reliability, testing strategy and maintenance, **so that** the technical problem has no missing dimension.

```gherkin
Scenario: AC-13-01 Complete specification
  Given the technical problem of a web booking app
  When the skill writes the specification
  Then each of the six sections has content or an explicit "to be decided"

Scenario: AC-13-02 Personal data involved
  Given the app stores member names and phone numbers
  When the security section is written
  Then it mentions access control, data protection law of the user's region and data retention

Scenario: AC-13-03 Offline desktop tool
  Given a tool that runs on one shared laptop without network
  When the environment section is written
  Then it does not assume a server or internet connection
```

## US-14 — Define scope and explicit exclusions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — basis to refuse scope creep | 1 SP — list format | US-11 | F1 |

**As a** product owner, **I want** the release scope and a list of explicit exclusions with a reason each, **so that** I can refuse out-of-scope requests with an agreed record.

```gherkin
Scenario: AC-14-01 Scope and exclusions written
  Given the problem analysis
  When the skill defines the scope
  Then it lists what the first release includes and at least one exclusion with its reason

Scenario: AC-14-02 Later request outside scope
  Given "online payments" is an exclusion
  When the developer later asks for a payment story
  Then the skill points to the exclusion and asks whether to change the scope

Scenario: AC-14-03 Constraint types
  Given the project has fixed and negotiable constraints
  When the skill records them
  Then mandatory constraints are separated from strategic ones
```

## US-15 — Recommend an elicitation technique

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — helps beginners choose | 1 SP — decision table | US-12 | F1 |

**As a** developer, **I want** the skill to recommend interviews, questionnaires, brainstorming, observation or document analysis according to my access to users, **so that** I collect requirements efficiently.

```gherkin
Scenario: AC-15-01 One accessible client
  Given the developer can meet the club manager
  When the skill recommends a technique
  Then it recommends a structured interview

Scenario: AC-15-02 Many dispersed users
  Given 300 club members who cannot be interviewed one by one
  When the skill recommends a technique
  Then it recommends a short questionnaire with a representative sample

Scenario: AC-15-03 Existing documents
  Given the club has a paper booking sheet
  When the skill recommends techniques
  Then it adds document analysis of the sheet
```

## US-16 — Prepare an interview script with neutral questions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — main source of requirements | 2 SP — script template and bias check | US-12 | F1 |

**As a** developer, **I want** an interview script grouped by topic, with open questions that do not suggest an answer and with the cost of alternatives where relevant, **so that** I do not bias the client.

```gherkin
Scenario: AC-16-01 Script generated
  Given the stakeholder map
  When the skill prepares the interview
  Then the script contains questions grouped by topic and the person each is meant for

Scenario: AC-16-02 Leading question detected
  Given a draft question "Would you like answers in under one second?"
  When the skill reviews the script
  Then it rewrites it as an open question about acceptable waiting time

Scenario: AC-16-03 Question limited by current knowledge
  Given a draft question "Do you want the button on the left or on the right?"
  When the skill reviews the script
  Then it replaces it with a question about the task the user wants to complete
```

## US-17 — Turn interview notes into minutes

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — evidence for every requirement | 2 SP — minutes template | US-16 | F1 |

**As a** developer, **I want** to paste my raw interview notes and get minutes with date, place, attendees, questions and answers, conclusions and next steps, **so that** the requirements keep a traceable source.

```gherkin
Scenario: AC-17-01 Notes converted
  Given the developer pasted notes from a meeting with the club manager
  When the skill writes the minutes
  Then they contain date, place, attendees, questions with answers, conclusions and next steps
  And answers keep the interviewee's meaning without additions

Scenario: AC-17-02 Information missing from the notes
  Given the notes do not mention the date
  When the skill writes the minutes
  Then it asks for the date instead of inventing one

Scenario: AC-17-03 Requirement source
  Given minutes 01 contain the answer "lessons block courts on Mondays"
  When a business rule is derived from it later
  Then the rule cites minutes 01 as its source
```

## US-18 — Label assumptions when no real client is available

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — no invented evidence | 1 SP — labelling rule | US-11 | F1 |

**As a** developer without access to real users, **I want** every requirement source without evidence to be labelled as an assumption with a way to validate it, **so that** nobody presents invented interviews as facts.

```gherkin
Scenario: AC-18-01 No client available
  Given the developer has no access to a client
  When the skill prepares the elicitation
  Then it produces an assumption list with a validation method per assumption
  And it writes no minutes

Scenario: AC-18-02 Simulated interview requested
  Given the developer asks for a simulated interview to practise
  When the skill writes it
  Then the title and every page state that it is simulated

Scenario: AC-18-03 Assumption later confirmed
  Given assumption A-03 is confirmed in a real interview
  When the developer records the minutes
  Then A-03 is marked confirmed with a link to the minutes
```
