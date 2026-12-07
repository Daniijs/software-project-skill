# E07 — Planning and task tracking (phase F6)

Epic goal: each sprint has a clear goal, an honest selection of work and a visible record of task states, in whatever tracker the team uses.

## US-58 — Plan each sprint with a goal and a selection of stories

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — sprint planning | 2 SP — plan template and capacity rule | US-30 | F6 |

**As a** Scrum Master, **I want** a plan per sprint with a Sprint Goal, the selected stories, the capacity assumption and the risks, **so that** the team commits to a coherent outcome.

```gherkin
Scenario: AC-58-01 Plan created
  Given an ordered backlog
  When the skill plans the first sprint
  Then it writes a Sprint Goal, the selected stories in order and the capacity assumption

Scenario: AC-58-02 Unknown capacity
  Given a new team without history
  When capacity is planned
  Then the skill states that velocity is unknown and does not invent one

Scenario: AC-58-03 Phase-based project
  Given the developer has no deadlines and works by phases
  When sprints are planned
  Then each sprint ends when its goal is met and no dates are invented
```

## US-59 — Agree a Definition of Done

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — shared quality bar | 1 SP — default list to adapt | US-58 | F6 |

**As a** team member, **I want** a proposed Definition of Done (code reviewed, tests passing, coverage target met, acceptance criteria passed, tested in a staging environment, documentation updated, accepted by the product owner) to adapt to my project, **so that** "done" means the same for everybody.

```gherkin
Scenario: AC-59-01 Default proposed
  Given a new project
  When the skill proposes the Definition of Done
  Then it lists each default item and asks which apply

Scenario: AC-59-02 Item removed with reason
  Given a project without a staging environment
  When the developer removes that item
  Then the reason is recorded in the Definition of Done

Scenario: AC-59-03 Story checked against it
  Given a story with passing tests but no review
  When its status is evaluated
  Then the skill does not mark it done and names the missing item
```

## US-60 — Agree an optional Definition of Ready

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — avoids starting unclear work | 1 SP — checklist | US-58 | F6 |

**As a** team member, **I want** an optional Definition of Ready (role, criteria, estimate, dependencies resolved, questions answered), **so that** we do not start stories that are still unclear.

```gherkin
Scenario: AC-60-01 Team adopts it
  Given the team accepts a Definition of Ready
  When stories are selected for a sprint
  Then stories that fail it are reported before selection

Scenario: AC-60-02 Team declines it
  Given the team does not want one
  When planning runs
  Then the skill does not apply readiness checks

Scenario: AC-60-03 Not ready but urgent
  Given an urgent story that fails readiness
  When the product owner insists on selecting it
  Then the skill records the risk and the missing items
```

## US-61 — Adapt Scrum events to the size of the team

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — honest process records | 1 SP — adaptation rules | US-09 | F6 |

**As a** Scrum Master, **I want** the planning, daily, review and retrospective events proposed with durations proportional to the sprint and adapted to solo work, **so that** the records reflect events that really happen.

```gherkin
Scenario: AC-61-01 Team of four
  Given a team of four with two-week sprints
  When the skill proposes events
  Then it proposes each event with a proportional duration and its purpose

Scenario: AC-61-02 Solo developer
  Given a solo developer
  When events are proposed
  Then the daily event is replaced by a progress note per session
  And review and retrospective are labelled as solo reflections

Scenario: AC-61-03 Event not held
  Given a review that did not take place
  When the sprint is closed
  Then the skill records it as not held instead of writing invented minutes
```

## US-62 — Break each selected story into tasks

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — work visible at task level | 2 SP — task rules | US-58 | F6 |

**As a** developer, **I want** each selected story broken into technical tasks (design, code, tests, documentation) linked to the story, **so that** progress inside the story is visible.

```gherkin
Scenario: AC-62-01 Tasks created
  Given the story "book a free court" is selected
  When the skill breaks it down
  Then the tasks cover implementation, tests for each criterion and documentation

Scenario: AC-62-02 Task linked to story
  Given a task "add uniqueness constraint"
  When it is recorded
  Then it references its story

Scenario: AC-62-03 Task presented as a story
  Given a task written as a user story
  When the skill reviews the sprint backlog
  Then it moves it under the story it serves
```

## US-63 — Define the task board columns and states

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — visible flow of work | 1 SP — state list and rules | US-58 | F6 |

**As a** team member, **I want** a set of board states (for example Backlog, To do, In progress, In review, Done, Blocked) that works in any tracker, with the rule for moving between them, **so that** the board shows the real state of the work.

```gherkin
Scenario: AC-63-01 States proposed
  Given a new project
  When the skill defines the board
  Then it lists the states and the condition to enter each one

Scenario: AC-63-02 Existing board
  Given the team already uses a tracker with its own columns
  When the skill plans tracking
  Then it maps its states to the existing columns instead of replacing them

Scenario: AC-63-03 Unverified work
  Given a story with code but without passing acceptance tests
  When its state is updated
  Then it cannot be moved to Done
```

## US-64 — Export the backlog and tasks to CSV

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — works with any tracker | 2 SP — column set and generator | US-31, US-62 | F6 |

**As a** team member, **I want** a CSV file with one row per story and task (ID, title, type, epic, priority, estimate, sprint, state, dependencies, criteria checklist), **so that** I can import or copy the work into the tracker my team uses.

```gherkin
Scenario: AC-64-01 CSV generated
  Given confirmed story cards
  When the skill exports the backlog
  Then the CSV has one row per story with all the listed columns

Scenario: AC-64-02 Special characters
  Given a title containing a comma and quotes
  When the CSV is written
  Then the value is correctly quoted and the file opens without shifted columns

Scenario: AC-64-03 Tracker named by the user
  Given the user says the team uses a specific tracker
  When the CSV is generated
  Then the skill gives import steps for that tracker without making it mandatory
```

## US-65 — Create one GitHub issue per story with labels and milestones

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — stories linked to code changes | 3 SP — issue body template, labels, milestones, confirmation | US-31, US-58 | F6 |

**As a** team member, **I want** each story created as a GitHub issue with its card and criteria checklist, priority, type and sprint labels, and a milestone per sprint, after I confirm the exact list, **so that** pull requests can close the stories they implement.

```gherkin
Scenario: AC-65-01 Issues created after confirmation
  Given approved cards and an authenticated GitHub CLI
  When the skill shows the issues, labels and milestones to create and the developer confirms
  Then it creates them and lists each issue link

Scenario: AC-65-02 Existing issues
  Given issues for some stories already exist
  When the skill prepares the list
  Then it updates or skips them instead of creating duplicates

Scenario: AC-65-03 No confirmation
  Given the proposed list is shown
  When the developer does not confirm
  Then no issue, label or milestone is created
```

## US-66 — Create a GitHub Projects board

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — board view on GitHub | 2 SP — fields and views | US-63, US-65 | F6 |

**As a** team member, **I want** a GitHub Projects board with the agreed states, priority, estimate and sprint fields and the story issues added, after my confirmation, **so that** the team sees the sprint in one place.

```gherkin
Scenario: AC-66-01 Board created
  Given story issues exist and the developer confirms
  When the skill creates the board
  Then it has the agreed states and fields and contains every story issue

Scenario: AC-66-02 Missing permission
  Given the GitHub token lacks the project scope
  When the skill tries to create the board
  Then it explains how to grant the scope and creates nothing

Scenario: AC-66-03 Host without terminal
  Given a chat-only host
  When the board is requested
  Then the skill gives manual creation steps with the same fields
```
