# E13 — Project report and defence (phase F12)

Epic goal: projects that must be reported and defended, mainly academic ones, produce a complete report and a confident oral defence from the records they already have.

> **Removed from scope by decision D-01** ([interview 01](../interview-01.md), option b). The cards are kept so that their IDs are never reused and the reason stays visible.

## US-108 — Generate the report outline for each phase and the final report

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 2 SP — outlines per phase | US-10 | F12 |

**As a** student developer, **I want** a report outline for each phase and for the final report (introduction, problem, analysis, design, implementation, testing, conclusions, bibliography, annexes) that links to the existing records, **so that** I write the report from the evidence I already have.

```gherkin
Scenario: AC-108-01 Phase report outline
  Given the requirements phase is complete
  When the developer asks for its report outline
  Then each section links to the records that supply its content

Scenario: AC-108-02 Course structure supplied
  Given the developer pastes the structure required by the course
  When the outline is generated
  Then it follows that structure and maps each item to records

Scenario: AC-108-03 Missing evidence
  Given the testing section has no recorded results
  When the outline is generated
  Then the section is marked as lacking evidence
```

## US-109 — Check the report's formal requirements

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 1 SP — checklist | US-108 | F12 |

**As a** student developer, **I want** a checklist of formal requirements (cover, table of contents, numbered and referenced figures and tables, bibliography, consistent figures, spelling), **so that** the report is not penalised for its form.

```gherkin
Scenario: AC-109-01 Checklist applied
  Given a report draft
  When the developer asks for the formal check
  Then the skill reports each item as passed or failed with its location

Scenario: AC-109-02 Unreferenced figure
  Given a figure not cited in the text
  When the check runs
  Then the figure is reported

Scenario: AC-109-03 Inconsistent figures
  Given the report states 505 tests in one section and 507 in another
  When the check runs
  Then the skill reports the inconsistency
```

## US-110 — Build the bibliography

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 1 SP — citation style rule | US-108 | F12 |

**As a** student developer, **I want** a bibliography in the citation style required by my course, built from the standards, books and tools the project relied on, **so that** every source is credited.

```gherkin
Scenario: AC-110-01 Style requested
  Given the course requires APA style
  When the bibliography is generated
  Then every entry follows APA

Scenario: AC-110-02 Unverified reference
  Given a source the skill cannot verify
  When the bibliography is written
  Then it is marked for the developer to check instead of being invented

Scenario: AC-110-03 Source cited in the text
  Given the report cites the C4 model
  When the bibliography is built
  Then the C4 reference is included
```

## US-111 — Prepare the final demonstration script

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 1 SP — timed script | US-104 | F12 |

**As a** student developer, **I want** a timed script for a 10 to 15 minute final demonstration (problem, architecture and decisions, live demo, pipeline, retrospective, questions) with a backup plan, **so that** the presentation fits the time and survives failures.

```gherkin
Scenario: AC-111-01 Script prepared
  Given a 15 minute slot
  When the script is generated
  Then each part has a time and a speaker and the total does not exceed 15 minutes

Scenario: AC-111-02 Live demo fails
  Given the production site may be down
  When the script is generated
  Then it includes recorded evidence to show instead

Scenario: AC-111-03 Two speakers
  Given two team members present
  When the script is generated
  Then the parts are shared between them
```

## US-112 — Generate a bank of defence questions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 2 SP — question generation from decisions | US-50, US-83 | F12 |

**As a** student developer, **I want** likely examiner questions generated from my decisions, requirements and results, each with a short answer based on my records, **so that** I can defend every part of the project.

```gherkin
Scenario: AC-112-01 Questions from decisions
  Given ADR-0001 chose a modular monolith
  When the question bank is generated
  Then it includes "why not microservices?" with an answer drawn from the ADR

Scenario: AC-112-02 Concept questions
  Given the project uses functional and non-functional requirements
  When the bank is generated
  Then it includes the difference between a business rule and a non-functional requirement

Scenario: AC-112-03 Weak spot
  Given branch coverage is low
  When the bank is generated
  Then it includes a question about it and an honest answer
```

## US-113 — Check deliverables against a rubric supplied by the user

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Won't — removed by decision D-01 | 2 SP — rubric parsing and checklist | US-108 | F12 |

**As a** student developer, **I want** to paste my course rubric and get a checklist of each criterion with its weight, the evidence I have and what is missing, **so that** I do not lose marks for omissions.

```gherkin
Scenario: AC-113-01 Rubric checked
  Given the developer pasted a rubric with five weighted criteria
  When the skill checks the project
  Then each criterion shows its weight, linked evidence and status

Scenario: AC-113-02 No rubric
  Given the developer has no rubric
  When the check is requested
  Then the skill uses the phase Definitions of Done instead and says so

Scenario: AC-113-03 Rubric not invented
  Given no rubric was supplied
  When the skill reports readiness
  Then it does not attribute weights or marks to any criterion
```
