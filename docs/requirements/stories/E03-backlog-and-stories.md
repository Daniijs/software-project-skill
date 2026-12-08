# E03 — Product backlog and user stories (phase F2)

Epic goal: an ordered backlog of small, valuable, testable stories that covers the whole release scope.

## US-19 — Break the vision into epics and stories

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — backlog structure | 3 SP — hierarchy rules and coverage check | US-14 | F2 |

**As a** product owner, **I want** the vision broken into epics and each epic into stories, **so that** every capability in the release scope appears in the backlog.

```gherkin
Scenario: AC-19-01 Hierarchy created
  Given a release scope with booking, cancellation and court management
  When the skill builds the backlog
  Then there is at least one epic per capability and each epic contains stories

Scenario: AC-19-02 Scope item without story
  Given "waiting list" is in scope
  When the backlog has no story for it
  Then the skill reports the uncovered capability before closing the phase

Scenario: AC-19-03 Later epics kept coarse
  Given an epic planned for a later release
  When the backlog is written
  Then the epic is visible with a one-line description and marked unrefined
```

## US-20 — Write each story with a specific role and a real benefit

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — canonical template | 1 SP — template and examples | US-19 | F2 |

**As a** product owner, **I want** every story written as "As a [specific role], I want [capability], so that [user or business benefit]", **so that** the value of each story is explicit.

```gherkin
Scenario: AC-20-01 Story in canonical form
  Given an epic "Bookings"
  When the skill writes a story
  Then it follows the three-part template with a specific role such as "club member"

Scenario: AC-20-02 Generic role
  Given a draft story "As a user, I want to see courts"
  When the product has several kinds of user
  Then the skill replaces "user" with the specific role that needs the capability

Scenario: AC-20-03 Missing benefit
  Given a draft story without a "so that" clause
  When the skill reviews it
  Then it asks for the benefit or proposes one for confirmation
```

## US-21 — Detect and rewrite invalid stories

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — common mistakes found in real backlogs | 2 SP — rule list with fixes | US-20 | F2 |

**As a** product owner, **I want** the skill to flag stories with a system as role, a disguised epic, several quality attributes in one story, or a purely technical benefit, and propose a rewrite, **so that** the backlog only contains valid stories.

```gherkin
Scenario: AC-21-01 System as role
  Given the draft "As the system, I want to save bookings in the database"
  When the skill reviews it
  Then it reclassifies it as a technical task linked to the booking story

Scenario: AC-21-02 Disguised epic
  Given the draft "As an admin, I want to manage users, courts, bookings and reports"
  When the skill reviews it
  Then it flags it as an epic and proposes one story per managed object and action

Scenario: AC-21-03 Bundled quality attributes
  Given the draft "As a member, I want the app to be fast, secure and usable"
  When the skill reviews it
  Then it moves each quality attribute to a separate measurable non-functional requirement
```

## US-22 — Split large stories with a named technique

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — small stories fit a sprint | 3 SP — six techniques with examples | US-21 | F2 |

**As a** product owner, **I want** stories that are too large to be split by workflow step, business rule, CRUD operation, role, acceptance criterion or quality layer, naming the technique used, **so that** each resulting story fits in one sprint and still delivers value.

```gherkin
Scenario: AC-22-01 Split by workflow
  Given the story "book a court and pay and receive a reminder"
  When the skill splits it
  Then it proposes separate stories for booking, payment and reminder
  And states "split by workflow step"

Scenario: AC-22-02 Split by business rule
  Given a booking story with rules for members, guests and lesson blocks
  When the skill splits it
  Then each rule variant becomes a story with its own criteria

Scenario: AC-22-03 Split would remove value
  Given a proposed split "frontend story" and "backend story"
  When the skill reviews it
  Then it rejects horizontal layers and proposes vertical slices instead
```

## US-23 — Check each story against INVEST

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — quality gate before planning | 2 SP — six checks with explanations | US-20 | F2 |

**As a** product owner, **I want** each story checked for independence, negotiability, value, estimability, small size and testability, with the failing criterion explained, **so that** I fix weak stories before planning.

```gherkin
Scenario: AC-23-01 All criteria met
  Given a refined story with criteria and an estimate
  When the skill checks INVEST
  Then it marks the story as ready for planning

Scenario: AC-23-02 Not estimable
  Given a story about integrating an unknown external API
  When the skill checks INVEST
  Then it reports "Estimable" as failing and proposes a spike (US-28)

Scenario: AC-23-03 Not testable
  Given a story whose benefit is "a nicer experience" without criteria
  When the skill checks INVEST
  Then it reports "Testable" as failing and asks for an observable outcome
```

## US-24 — Write acceptance criteria in Given/When/Then

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — definition of done of each story | 3 SP — rules, keywords per language, examples | US-20 | F2 |

**As a** developer, **I want** every story to have Given/When/Then scenarios with stable IDs covering at least the main flow, one valid alternative or validation, and one error, **so that** completion of the story is verifiable.

```gherkin
Scenario: AC-24-01 Minimum coverage
  Given a story "book a free court"
  When the skill writes its criteria
  Then there are at least three scenarios: main flow, alternative or validation, and error
  And each has an ID in the form AC-<story>-<n>

Scenario: AC-24-02 Concrete expected results
  Given a scenario "Then the booking is saved"
  When the skill reviews it
  Then it rewrites it with an observable result such as the court, the time and the confirmation shown

Scenario: AC-24-03 Business language
  Given a scenario mentioning a table name and an HTTP code
  When the skill reviews it
  Then it rewrites the scenario in the user's language of the domain
```

## US-25 — Add boundary and negative scenarios for limited rules

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — most defects sit on limits | 2 SP — boundary rule and examples | US-24 | F2 |

**As a** tester, **I want** scenarios just below, on and just above each numeric or date limit, and for empty, maximum and invalid inputs, **so that** the edges of every rule are specified before coding.

```gherkin
Scenario: AC-25-01 Numeric limit
  Given the rule "a member can hold at most 2 active bookings"
  When the skill writes boundary scenarios
  Then it covers 1, 2 and 3 active bookings with the expected result of each

Scenario: AC-25-02 Date limit
  Given the rule "bookings can be cancelled until 24 hours before"
  When the skill writes boundary scenarios
  Then it covers 24 h 1 min, exactly 24 h and 23 h 59 min before the booking

Scenario: AC-25-03 System failure
  Given a story that saves data
  When the skill writes negative scenarios
  Then at least one scenario describes what the user sees if the save fails
```

## US-26 — Prioritize with MoSCoW and give a reason

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — scope negotiation | 1 SP — rules and Won't trigger | US-19 | F2 |

**As a** product owner, **I want** each story marked Must, Should, Could or Won't with a one-line reason, and each Won't with the condition that would bring it back, **so that** I can negotiate scope transparently.

```gherkin
Scenario: AC-26-01 Priorities proposed
  Given the stories of the first release
  When the skill proposes priorities
  Then each story has a MoSCoW value and a reason
  And the priorities are labelled as proposals until the product owner confirms them

Scenario: AC-26-02 Won't item
  Given "payment by card" is excluded from this release
  When the skill marks it Won't
  Then it records when to reconsider it, for example "after 100 active members"

Scenario: AC-26-03 Everything marked Must
  Given more than 60 percent of the effort is marked Must
  When the skill reviews priorities
  Then it warns that the release has no room for negotiation and asks to review them
```

## US-27 — Propose story point estimates and guide Planning Poker

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — relative sizing for planning | 2 SP — scale, reference story, poker guide | US-24 | F2 |

**As a** team member, **I want** a proposed estimate on the Fibonacci scale with its rationale and a short guide to agree estimates with Planning Poker, **so that** the team agrees sizes instead of accepting the assistant's numbers.

```gherkin
Scenario: AC-27-01 Estimates proposed
  Given refined stories
  When the skill estimates them
  Then each story has a Fibonacci value with a rationale relative to a reference story
  And estimates are marked as proposals

Scenario: AC-27-02 Team estimation
  Given a team of three
  When the developer asks how to agree estimates
  Then the skill explains private voting, simultaneous reveal and discussion of the extremes

Scenario: AC-27-03 Too large
  Given a story estimated at 13 points or more
  When the skill reviews the estimates
  Then it proposes splitting the story with US-22
```

## US-28 — Propose a spike when a story cannot be estimated

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — resolves uncertainty explicitly | 1 SP — spike template | US-27 | F2 |

**As a** team member, **I want** a time-boxed spike with a question, the evidence to collect and the decision it enables, **so that** technical uncertainty is resolved before committing to a story.

```gherkin
Scenario: AC-28-01 Spike created
  Given a story depending on an unknown provider API
  When the skill cannot estimate it
  Then it creates a spike with question, time box, evidence and decision

Scenario: AC-28-02 Spike is not a user story
  Given a spike in the backlog
  When the backlog is listed
  Then the spike is shown as a technical item linked to its story

Scenario: AC-28-03 Spike finished
  Given the spike's evidence was recorded
  When the developer closes it
  Then the skill asks to estimate the linked story again
```

## US-29 — Record dependencies between stories

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — ordering and planning | 1 SP — field and cycle check | US-19 | F2 |

**As a** product owner, **I want** each story to list the stories it depends on, with cycles reported, **so that** the backlog order and the sprint selection respect them.

```gherkin
Scenario: AC-29-01 Dependency recorded
  Given "cancel a booking" needs "book a court"
  When the cards are written
  Then the cancel card lists the booking story as a dependency

Scenario: AC-29-02 Circular dependency
  Given story A depends on B and B depends on A
  When the skill checks dependencies
  Then it reports the cycle and proposes how to break it

Scenario: AC-29-03 Avoidable dependency
  Given a dependency that only exists because of a horizontal split
  When the skill reviews dependencies
  Then it suggests reshaping the stories to remove it
```

## US-30 — Order the backlog

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — what to build first | 2 SP — ordering rules | US-26, US-29 | F2 |

**As a** product owner, **I want** the backlog ordered by value, risk, dependencies and learning, with the reason for the first items, **so that** the most valuable and risky work is done first.

```gherkin
Scenario: AC-30-01 Ordered list
  Given prioritized stories with dependencies
  When the skill orders the backlog
  Then no story appears before a story it depends on
  And the first items are explained

Scenario: AC-30-02 High-risk item
  Given a Must story with an untested technology
  When the skill orders the backlog
  Then it places the story or its spike early and explains the risk

Scenario: AC-30-03 Product owner reorders
  Given the product owner moves a story to the top
  When dependencies make that impossible
  Then the skill explains the conflict and proposes the nearest valid order
```

## US-31 — Produce the complete story card

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — standard card used by all later phases | 2 SP — card template | US-24, US-26, US-27, US-29 | F2 |

**As a** product owner, **I want** each story stored as a card with ID, title, epic, story text, priority and reason, estimate and rationale, dependencies, related rules and requirements (filled in F3), status and acceptance criteria, **so that** every later phase reads the same structure.

```gherkin
Scenario: AC-31-01 Card fields
  Given a refined story
  When the card is written
  Then it contains every field of the card template, with "pending F3" where requirements are not classified yet

Scenario: AC-31-02 One file per story or per epic
  Given a project with 80 stories
  When the developer prefers one file per epic
  Then the skill groups the cards by epic, keeping one heading anchor per story

Scenario: AC-31-03 Stable identifiers
  Given story US-07 is deleted
  When a new story is added
  Then it receives a new ID and US-07 is never reused
```

## US-32 — Show a backlog overview before writing cards

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — cheap review before detailed writing | 1 SP — overview table | US-30 | F2 |

**As a** product owner, **I want** to see a table with ID, title, epic, priority, estimate and planned sprint before the detailed cards are written, **so that** I can correct the backlog shape cheaply.

```gherkin
Scenario: AC-32-01 Overview shown
  Given the backlog is ready
  When the skill presents it
  Then it shows one table row per story and the total estimate

Scenario: AC-32-02 Overview corrected
  Given the product owner removes two stories from the overview
  When the cards are written
  Then those two stories have no card

Scenario: AC-32-03 Large backlog
  Given more than 40 stories
  When the overview is shown
  Then it is grouped by epic with a subtotal per epic
```
