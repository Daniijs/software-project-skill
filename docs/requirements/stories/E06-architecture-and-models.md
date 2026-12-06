# E06 — Architecture, decisions and models (phase F5)

Epic goal: the structure of the system and its critical behaviour are modelled just enough to implement the selected stories, versioned as code and justified by requirements.

## US-47 — Draw the C4 system context diagram

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — highest-level view | 2 SP — Mermaid template and review checks | US-12, US-36 | F5 |

**As a** developer, **I want** a C4 level 1 diagram in Mermaid showing the system as a black box, its people and the external systems with labelled interactions, **so that** any stakeholder understands the system's boundary in two minutes.

```gherkin
Scenario: AC-47-01 Context diagram
  Given the stakeholder map and the external systems
  When the skill draws the context diagram
  Then it shows each person, the system and each external system with a labelled interaction

Scenario: AC-47-02 Consistency with stakeholders
  Given a stakeholder "club manager" who uses the system
  When the diagram is reviewed
  Then that person appears in the diagram

Scenario: AC-47-03 Internal detail leaking
  Given a draft context diagram showing a database
  When the skill reviews it
  Then it moves the database to the container diagram
```

## US-48 — Draw the C4 container diagram

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — deployable units and protocols | 2 SP — template and checks | US-47 | F5 |

**As a** developer, **I want** a C4 level 2 diagram with each application and data store, its responsibility and technology, and labelled protocols between them, **so that** the team agrees what runs where.

```gherkin
Scenario: AC-48-01 Container diagram
  Given the context diagram and the architecture decision
  When the skill draws the containers
  Then each container has a name, responsibility and technology
  And every arrow names the interaction and protocol

Scenario: AC-48-02 Agreement with context
  Given an external system in the context diagram
  When the container diagram is drawn
  Then the same external system appears connected to a container

Scenario: AC-48-03 Library or CLI
  Given the product is a CLI that runs on the user's machine
  When the containers are drawn
  Then the diagram shows the actual host and files instead of an invented server
```

## US-49 — Draw a C4 component diagram only when it resolves complexity

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — optional depth | 1 SP — trigger rule and template | US-48 | F5 |

**As a** developer, **I want** a C4 level 3 diagram only for containers with complex internal structure, **so that** the documentation stays useful and does not grow without need.

```gherkin
Scenario: AC-49-01 Complex container
  Given an API with eight modules and shared rules
  When the developer asks for components
  Then the skill draws the components of that container only

Scenario: AC-49-02 Simple container
  Given a single-page web client
  When the architecture phase runs
  Then the skill does not draw components for it and states why

Scenario: AC-49-03 Code level requested
  Given the developer asks for a C4 level 4 diagram
  When the skill answers
  Then it explains that the code view is usually generated from code and offers the class diagram instead
```

## US-50 — Record the architectural style decision

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — main design decision | 2 SP — ADR template with alternatives | US-36 | F5 |

**As a** developer, **I want** an architecture decision record for the architectural style with context, at least two viable alternatives, the decision, positive and negative consequences and when to revisit it, linked to the quality requirements, **so that** the choice can be defended.

```gherkin
Scenario: AC-50-01 Decision recorded
  Given NFRs about cost and team size
  When the skill writes ADR-0001
  Then it compares at least two styles and justifies the choice with those NFRs

Scenario: AC-50-02 Status lifecycle
  Given ADR-0001 is proposed
  When the product owner approves it
  Then its status changes to accepted with the date

Scenario: AC-50-03 Decision replaced
  Given a later decision replaces ADR-0001
  When the new ADR is written
  Then ADR-0001 is marked superseded with a link to the new one
```

## US-51 — Record other consequential decisions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — stack, data, security and deployment choices | 2 SP — trigger list | US-50 | F5 |

**As a** developer, **I want** a separate ADR for each decision that is costly to reverse (stack, persistence, authentication, deployment, external providers), **so that** each one can change independently with its reasons visible.

```gherkin
Scenario: AC-51-01 Persistence decision
  Given information requirements with relationships and transactions
  When the database is chosen
  Then the skill writes an ADR comparing at least two options

Scenario: AC-51-02 Mandated technology
  Given the client requires a specific framework
  When the ADR is written
  Then it records the constraint as the context and assesses the remaining choices

Scenario: AC-51-03 Trivial choice
  Given the choice of a date formatting library
  When the skill decides whether to write an ADR
  Then it does not write one and mentions the choice in the code instead
```

## US-52 — Draw the domain class diagram

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — data model of the domain | 3 SP — derivation and notation rules | US-34, US-35 | F5 |

**As a** developer, **I want** a Mermaid class diagram derived from the nouns of the stories and the information requirements, with singular names, typed attributes, multiplicities at both ends and correct composition or aggregation, **so that** the data model matches the requirements.

```gherkin
Scenario: AC-52-01 Diagram derived
  Given information requirements for Member, Court and Booking
  When the skill draws the class diagram
  Then each class has typed attributes and each relationship has both multiplicities

Scenario: AC-52-02 Common errors avoided
  Given a draft with plural class names, getters and framework classes
  When the skill reviews it
  Then it uses singular names and removes getters and framework classes

Scenario: AC-52-03 Rule as invariant
  Given BR "a court has at most one booking per slot"
  When the diagram is reviewed
  Then the constraint appears as a note and the multiplicity agrees with it
```

## US-53 — Draw sequence diagrams for critical flows

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — critical interactions | 3 SP — template with alt, opt and loop | US-48 | F5 |

**As a** developer, **I want** one Mermaid sequence diagram for each critical flow (registration, login and the main operation) with at most seven participants and alternatives shown with alt, opt or loop, **so that** the interaction across containers is agreed before coding.

```gherkin
Scenario: AC-53-01 Main operation
  Given the booking flow
  When the skill draws its sequence diagram
  Then participants match the container diagram and the failure paths are shown with alt

Scenario: AC-53-02 Too many participants
  Given a draft with ten participants
  When the skill reviews it
  Then it groups or splits the diagram to keep at most seven participants

Scenario: AC-53-03 Linked from the story
  Given the sequence diagram of the booking flow
  When it is saved
  Then the booking story card links to it
```

## US-54 — Draw a state diagram consistent with the acceptance criteria

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — entity lifecycles | 2 SP — template and Gherkin consistency check | US-52 | F5 |

**As a** developer, **I want** a state diagram for each entity with a meaningful lifecycle, where every transition matches a Given/When/Then scenario and guards match business rules, **so that** behaviour models and acceptance criteria never contradict each other.

```gherkin
Scenario: AC-54-01 Lifecycle modelled
  Given a Booking that can be confirmed, cancelled or completed
  When the skill draws its state diagram
  Then initial, final and intermediate states and the events between them are shown

Scenario: AC-54-02 Transition without scenario
  Given the transition "completed to cancelled" in the diagram
  When no acceptance criterion describes it
  Then the skill reports the gap and asks whether it is allowed

Scenario: AC-54-03 Entity without lifecycle
  Given an entity "Court" whose only state is active
  When the skill selects entities to model
  Then it does not draw a state diagram for it
```

## US-55 — Justify design patterns and frameworks

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Could — conscious use of patterns | 1 SP — guidance with cautions | US-50 | F5 |

**As a** developer, **I want** each design pattern or framework proposed with the problem it solves and its cost, **so that** patterns are used when they help and not by habit.

```gherkin
Scenario: AC-55-01 Pattern justified
  Given the skill proposes a repository pattern for data access
  When it explains the choice
  Then it names the problem solved and the cost of adding it

Scenario: AC-55-02 Unnecessary pattern
  Given a two-screen app
  When the developer asks for a layered architecture with many patterns
  Then the skill warns about the extra complexity and proposes a simpler option

Scenario: AC-55-03 Framework choice
  Given two suitable web frameworks
  When the skill compares them
  Then the comparison uses team knowledge, requirements and maintenance, and leads to an ADR
```

## US-56 — Export diagram images for platforms that do not render Mermaid

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — diagrams must be readable everywhere | 1 SP — export instructions | US-47 | F5 |

**As a** developer, **I want** instructions or a command to export each Mermaid diagram as an image next to its source, **so that** the diagrams are readable in reports and platforms that do not render Mermaid.

```gherkin
Scenario: AC-56-01 Export tool available
  Given a host that can run a Mermaid renderer
  When the developer asks for images
  Then the skill exports each diagram as an image next to its source file

Scenario: AC-56-02 No renderer available
  Given a chat-only host
  When images are requested
  Then the skill gives the steps to export with a free online or local tool
  And records the rendering as pending

Scenario: AC-56-03 Rendering error
  Given a diagram with a syntax error
  When it is exported
  Then the skill reports the error line and fixes the source before exporting
```

## US-57 — Walk a critical acceptance case through the models

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — consistency between models | 2 SP — walkthrough checklist | US-48, US-52, US-53 | F5 |

**As a** developer, **I want** the skill to walk one critical acceptance criterion through the containers, classes and sequences and report contradictions, **so that** the models agree with the requirements and with each other.

```gherkin
Scenario: AC-57-01 Consistent models
  Given the booking criterion and the models
  When the skill walks it through
  Then it confirms each step has a container, a class and a message that produce the expected result

Scenario: AC-57-02 Contradiction found
  Given the sequence diagram calls a container that does not exist
  When the walkthrough runs
  Then the skill reports the contradiction and proposes which model to fix

Scenario: AC-57-03 Concurrency risk
  Given two members can book the last free slot at the same time
  When the walkthrough runs
  Then the skill asks where the uniqueness rule is enforced and records the answer
```
