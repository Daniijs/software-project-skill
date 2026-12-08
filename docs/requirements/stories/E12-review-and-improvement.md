# E12 — Review and retrospective (phase F11)

Epic goal: each sprint ends by inspecting the increment and the process, adapting the plan, and recording honestly how AI assistants were used.

## US-104 — Prepare the sprint review and demonstration

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — inspect the increment with stakeholders | 1 SP — review script | US-81 | F11 |

**As a** product owner, **I want** a review script showing the Sprint Goal, the stories done with a demonstration path per story, the stories not done and the questions for stakeholders, **so that** the review gets useful feedback.

```gherkin
Scenario: AC-104-01 Script prepared
  Given a closed sprint with five stories done and one partial
  When the skill prepares the review
  Then it lists the demo path of each done story and explains the partial one

Scenario: AC-104-02 Feedback recorded
  Given stakeholders gave feedback during the review
  When the developer reports it
  Then the skill records it and proposes backlog changes (US-107)

Scenario: AC-104-03 No stakeholder present
  Given nobody else attended
  When the review is recorded
  Then stakeholder acceptance remains pending
```

## US-105 — Run a retrospective

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — improve the process each sprint | 2 SP — two formats, individual and team | US-58 | F11 |

**As a** team member, **I want** a retrospective in a chosen format (Start-Stop-Continue or what went well, what went wrong, what we learned, what we will change), with individual and team parts, ending in at least one concrete improvement with an owner and a check, **so that** the next sprint is better.

```gherkin
Scenario: AC-105-01 Team retrospective
  Given a team of three
  When the skill guides the retrospective
  Then each member gives individual input and the team agrees improvements with owners

Scenario: AC-105-02 Solo reflection
  Given a solo developer
  When the retrospective runs
  Then it is labelled as a solo reflection and still ends in a concrete improvement

Scenario: AC-105-03 Improvement followed up
  Given the previous retrospective chose an improvement
  When the next retrospective starts
  Then the skill asks whether the improvement worked
```

## US-106 — Keep a log of AI assistant use

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed in 2.0.0: the skill does not log assistant use; returns if users ask for it | 2 SP — log template and automatic entries | US-06 | All |

**As a** developer, **I want** an AI-use log recording for each significant contribution the tool, the purpose, the fragment or artifact produced, how a person reviewed it and an assessment, **so that** I can declare and defend the use of AI in my project.

```gherkin
Scenario: AC-106-01 Entry added by the skill
  Given the skill generated the backlog
  When the developer confirms it
  Then the log gains an entry with tool, purpose, artifact and "reviewed and confirmed by the developer"

Scenario: AC-106-02 Generated code rejected
  Given the developer rejected a generated function
  When the log is updated
  Then the entry records the rejection and the reason

Scenario: AC-106-03 Critical system warning
  Given the project controls safety-critical equipment
  When code generation is requested
  Then the skill warns that generated code needs expert review and records the warning
```

## US-107 — Update the backlog after the review

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — adapt to what was learned | 1 SP — carry-over rules | US-104 | F11 |

**As a** product owner, **I want** the backlog updated after each review with new stories from feedback, unfinished stories carried over with their real state, and priorities revised, **so that** the next sprint starts from what was learned.

```gherkin
Scenario: AC-107-01 New story from feedback
  Given the club manager asked for a weekly report during the review
  When the backlog is updated
  Then a new story is proposed with its source in the review record

Scenario: AC-107-02 Unfinished story
  Given US-07 is partial
  When the backlog is updated
  Then US-07 keeps its ID, shows the remaining criteria and is ordered again

Scenario: AC-107-03 Priority change
  Given feedback makes a Could story urgent
  When priorities are revised
  Then the change and its reason are recorded
```
