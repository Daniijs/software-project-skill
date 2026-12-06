# E01 — Start and session control (phase F0)

Epic goal: a developer starts from one sentence and always knows where the project stands, and the skill never acts without the developer's control.

## US-01 — Restate the idea given in the invocation

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — entry point of the whole workflow | 2 SP — instruction plus one example | — | F0 |

**As a** developer, **I want** the skill to restate the idea I typed after the command in two sentences, **so that** I can check it understood the product before any planning starts.

```gherkin
Scenario: AC-01-01 Idea given in the invocation
  Given an empty workspace
  When the developer runs "/software-project app to book padel courts in my club"
  Then the skill restates the product, its main user and its main value in at most two sentences
  And it asks the developer to confirm or correct the restatement

Scenario: AC-01-02 Developer corrects the restatement
  Given the skill restated the idea as "a booking app for any sports centre"
  When the developer answers "only for my club, members only"
  Then the skill restates the idea again including "one club" and "members only"
  And it does not start the next step until the developer confirms

Scenario: AC-01-03 Idea too vague to restate
  Given an empty workspace
  When the developer runs "/software-project an app"
  Then the skill asks what problem the app solves and for whom, giving one example answer
  And it writes no file
```

## US-02 — Ask only the questions that change the plan

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — avoids long forms and wrong assumptions | 2 SP — fixed question set with defaults | US-01 | F0 |

**As a** developer, **I want** to be asked at most five questions (team and roles, cadence or deadline, stack preference, access to a real client, language), each with a proposed default, **so that** I can start in minutes by accepting the defaults.

```gherkin
Scenario: AC-02-01 Questions with defaults
  Given the developer confirmed the restated idea
  When the skill prepares the plan
  Then it asks at most five questions in one message
  And each question shows a proposed default answer

Scenario: AC-02-02 Developer accepts all defaults
  Given the skill asked its start-up questions
  When the developer answers "defaults"
  Then the skill records every default as an assumption in the project charter
  And marks each one as changeable later

Scenario: AC-02-03 Answer already given in the invocation
  Given the developer wrote "solo project in Python" in the invocation
  When the skill prepares its questions
  Then it does not ask about team size or stack
```

## US-03 — Request the idea when the invocation has none

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — common first use | 1 SP — single instruction | — | F0 |

**As a** developer, **I want** the skill to ask me for my idea with a short example when I invoke it without text, **so that** I know what kind of input it expects.

```gherkin
Scenario: AC-03-01 Empty invocation in an empty workspace
  Given an empty workspace
  When the developer runs "/software-project" with no text
  Then the skill asks for the idea in one sentence and shows one example
  And it writes no file

Scenario: AC-03-02 Empty invocation in an existing project
  Given the workspace contains a project created by the skill
  When the developer runs "/software-project" with no text
  Then the skill resumes the project as described in US-04 instead of asking for an idea

Scenario: AC-03-03 Empty invocation in an unrelated repository
  Given the workspace is a code repository without skill records
  When the developer runs "/software-project" with no text
  Then the skill asks whether to plan a new feature for this repository or start a new product
```

## US-04 — Resume an existing project at its next phase

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — projects span many sessions | 3 SP — needs a phase status record and detection rules | US-10 | F0 |

**As a** developer, **I want** the skill to read the project records in a new session and tell me which phase is complete, which is next and what is pending, **so that** I can continue without repeating work.

```gherkin
Scenario: AC-04-01 Resume after backlog approval
  Given the project status record shows phases F0 to F2 complete
  When the developer invokes the skill in a new session
  Then the skill reports F0 to F2 as complete with links to their artifacts
  And proposes F3 as the next phase

Scenario: AC-04-02 Phase left half done
  Given the status record shows F5 in progress with the C4 context done and the ADRs pending
  When the developer invokes the skill
  Then the skill proposes to finish the pending items of F5 before starting F6

Scenario: AC-04-03 Records edited by hand
  Given a story file was deleted by hand after F2 was marked complete
  When the developer invokes the skill
  Then the skill reports the missing story as an inconsistency
  And asks whether to restore it or update the backlog
```

## US-05 — Run a single phase on demand

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — reuse on existing projects | 2 SP — phase routing table | US-04 | F0 |

**As a** developer with an existing project, **I want** to ask for one specific phase (for example "testing plan") **so that** I can use the skill without going through every earlier phase.

```gherkin
Scenario: AC-05-01 Phase requested by name
  Given a repository with code and no skill records
  When the developer asks "/software-project testing plan"
  Then the skill runs only phase F9
  And it reads the existing code and documents as its input

Scenario: AC-05-02 Missing prerequisite
  Given a repository without acceptance criteria
  When the developer requests the testing plan
  Then the skill explains that test cases are derived from acceptance criteria
  And offers to derive provisional criteria from the code, labelled as provisional

Scenario: AC-05-03 Unknown phase name
  Given any workspace
  When the developer asks for a phase "marketing plan"
  Then the skill lists its phases F0 to F11 and asks which one is meant
```

## US-06 — Propose in chat and wait before writing

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — human control over every artifact | 2 SP — rule applied in every phase | — | All |

**As a** developer, **I want** each phase to show its proposed content in the chat and wait for my explicit confirmation before creating or changing files, **so that** nothing enters my project without my review.

```gherkin
Scenario: AC-06-01 Confirmation given
  Given the skill proposed the stakeholder map in the chat
  When the developer answers "ok"
  Then the skill writes the stakeholder map to the project records

Scenario: AC-06-02 Partial correction
  Given the skill proposed six stakeholders
  When the developer answers "remove the investor, the rest is fine"
  Then the skill writes five stakeholders and does not include the investor

Scenario: AC-06-03 No answer yet
  Given the skill proposed the product backlog
  When the developer asks an unrelated question
  Then the skill answers it and keeps the backlog unwritten until confirmation
```

## US-07 — Close each phase with a summary and the next step

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — orientation in a long process | 1 SP — closing template | US-06 | All |

**As a** developer, **I want** each phase to end with the list of files created or changed, what remains open and the proposed next phase, **so that** I always know where the project stands.

```gherkin
Scenario: AC-07-01 Phase completed
  Given the developer confirmed the requirements phase
  When the skill finishes writing
  Then it lists every file created or changed with a link
  And names the next phase and what it will produce

Scenario: AC-07-02 Phase completed with open decisions
  Given two NFR targets were left as proposals
  When the phase closes
  Then the summary lists both targets as open decisions with their owner

Scenario: AC-07-03 Phase stopped by the developer
  Given the developer says "stop here for today"
  When the skill closes the session
  Then it records the phase as in progress with its pending items in the status record
```

## US-08 — Write artifacts in the developer's language with localized identifiers

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — international use and team conventions | 2 SP — language rule and ID table | — | All |

**As a** developer, **I want** generated documents in the language I write in, with identifiers in that language's convention (for example HU, RF, RI, RN, RNF, PA in Spanish; US, FR, IR, BR, NFR, AC in English), **so that** the documentation fits my team.

```gherkin
Scenario: AC-08-01 Spanish conversation
  Given the developer writes in Spanish
  When the skill creates the first user story
  Then the card is written in Spanish with ID "HU-01" and criteria "PA-01-01"
  And Gherkin keywords are "Dado", "Cuando", "Entonces"

Scenario: AC-08-02 Explicit override
  Given the developer writes in Spanish
  When the developer asks for documentation in English
  Then new artifacts use English text and the IDs "US", "FR", "IR", "BR", "NFR", "AC"

Scenario: AC-08-03 Existing project with its own IDs
  Given the project already uses identifiers "REQ-001"
  When the skill adds a requirement
  Then it continues with "REQ-0nn" and does not introduce a second scheme
```

## US-09 — Recommend a process model with a justification

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — Scrum does not fit every project | 2 SP — decision rules for three models | US-02 | F0 |

**As a** product owner, **I want** the skill to recommend Scrum, Kanban or a sequential model and explain the reason from my answers, **so that** the process fits the uncertainty of my project.

```gherkin
Scenario: AC-09-01 Evolving product with a team
  Given a team of three building a new product with unclear requirements
  When the skill recommends a process
  Then it recommends Scrum and cites the uncertainty of the requirements as the reason

Scenario: AC-09-02 Unpredictable incoming work
  Given a developer maintaining a system that receives support requests every day
  When the skill recommends a process
  Then it recommends Kanban and explains why fixed sprints do not fit

Scenario: AC-09-03 Closed, regulated requirements
  Given fixed requirements imposed by a regulation and no expected change
  When the skill recommends a process
  Then it presents a sequential model as an option and lists its risk of late feedback
```

## US-10 — Create the project charter and its status record

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — shared reference and resume point | 2 SP — template plus status table | US-02, US-09 | F0 |

**As a** product owner, **I want** a charter with vision, Product Goal, people and accountabilities, process model, phase plan and a phase status table, **so that** everybody shares one reference and the skill can resume from it.

```gherkin
Scenario: AC-10-01 Charter created
  Given the developer answered the start-up questions
  When the charter is confirmed
  Then the project records contain vision, Product Goal, people, process and phase status
  And every phase from F0 to F11 has a status

Scenario: AC-10-02 Solo project
  Given the developer works alone
  When the charter lists accountabilities
  Then product owner and developer are the same person
  And Scrum Master is recorded as not assigned instead of invented

Scenario: AC-10-03 Product Goal not measurable
  Given the proposed goal is "make a great app"
  When the skill reviews the charter
  Then it asks for an observable outcome and proposes one based on the idea
```
