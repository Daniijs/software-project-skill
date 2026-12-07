# Domain, interaction and state models

Proposed design for skill v2.0.0 (Sprint 1, task S1-04, issue [#5](https://github.com/Daniijs/software-project-skill/issues/5)). The models describe the records the skill keeps in a target project and how one invocation uses them. They are not implemented yet.

The skill has no database. The "classes" below are logical records: Markdown files, sections and table rows in the target repository, as defined by the [information requirements](../requirements/information.md) IR-01 to IR-32. Attributes are listed without storage types on purpose. How each record is laid out on disk is a template decision for Sprint 2.

## 1. Domain model

The 32 information requirements are split into three views so that each diagram stays readable. Classes that appear in two views link them. Multiplicities follow the "Identity and relationships" column of the information requirements.

### 1a. Project, elicitation and planning

```mermaid
classDiagram
    direction LR
    class ProjectCharter {
        IR-01
        vision
        productGoal
        people and accountabilities
        processModel and reason
        language and identifier scheme
        workingAgreements
    }
    class PhaseStatus {
        IR-02
        phase F0..F11
        state
        artifacts
        openItems
        date
    }
    class ProblemStatement {
        IR-03
        realProblem
        technicalProblem
        scope
        exclusions with reason
        constraints
    }
    class Stakeholder {
        IR-04
        role
        needs
        successSignals
        conflicts
    }
    class InterviewMinutes {
        IR-05
        id interview-NN
        date, place, attendees
        questions and answers
        conclusions
    }
    class Assumption {
        IR-06
        id A-NN
        statement
        validationMethod
        state
    }
    class SprintPlan {
        IR-17
        sprintGoal
        capacityAssumption
        definitionOfDone
    }
    class Task {
        IR-18
        id
        title
        state
        assignee
    }
    class ReviewAndRetro {
        IR-28
        feedback
        improvements with owner
    }
    class AIUseEntry {
        IR-29
        date, tool, purpose
        humanReview
        warnings
    }
    class UserStory {
        IR-08
    }

    ProjectCharter "1" *-- "12" PhaseStatus : tracks
    ProjectCharter "1" -- "1..*" ProblemStatement : one per release
    ProblemStatement "1" -- "1..*" Stakeholder : affects
    InterviewMinutes "0..*" -- "1..*" Stakeholder : interviews
    ProblemStatement "0..*" --> "0..*" InterviewMinutes : cites
    Assumption "0..*" -- "0..*" UserStory : supports
    SprintPlan "0..*" --> "1..*" UserStory : selects
    Task "0..*" --> "1" UserStory : implements
    SprintPlan "1" -- "0..1" ReviewAndRetro : closed by
    AIUseEntry "0..*" --> "1" UserStory : concerns artifact of
```

### 1b. Backlog, requirements and design

```mermaid
classDiagram
    direction LR
    class Epic {
        IR-07
        id E-NN
        name
        goal
    }
    class UserStory {
        IR-08
        id US-NN or HU-NN
        role, capability, benefit
        priority and reason
        estimate
        status
    }
    class AcceptanceCriterion {
        IR-09
        id AC-story-NN
        given, when, then
        kind
    }
    class Spike {
        IR-10
        question
        timeBox
        result
    }
    class Requirement {
        IR-11
        id FR, IR, BR, NFR
        statement
        source
        verificationMethod
        status
    }
    class TraceabilityRow {
        IR-12
        pending links shown
    }
    class ScreenOrFlow {
        IR-13
        id SCR-NN
        states
        flowSteps
    }
    class UsabilityFinding {
        IR-14
        heuristic
        severity 0..4
        participantCode
    }
    class ADR {
        IR-15
        id ADR-NNNN
        status
        alternatives min 2
        decision
    }
    class ModelDiagram {
        IR-16
        kind
        mermaidSource
    }
    class Threat {
        IR-30
        category
        mitigation
        state
        owner
    }

    Epic "1" *-- "1..*" UserStory : groups
    UserStory "1" *-- "3..*" AcceptanceCriterion : has
    UserStory "0..*" --> "0..*" UserStory : depends on
    Spike "0..*" --> "1..*" UserStory : unblocks
    Requirement "1..*" -- "1..*" UserStory : derived from
    UserStory "1" -- "1" TraceabilityRow : traced by
    ScreenOrFlow "0..*" -- "1..*" UserStory : realizes
    UsabilityFinding "0..*" --> "1" ScreenOrFlow : found on
    ADR "0..*" --> "1..*" Requirement : driven by
    ADR "0..1" --> "0..1" ADR : superseded by
    ModelDiagram "0..*" --> "1..*" UserStory : represents
    Threat "0..*" --> "1" ModelDiagram : found at boundary of
    Threat "0..*" --> "0..*" Requirement : mitigated by
```

### 1c. Delivery and verification

```mermaid
classDiagram
    direction LR
    class UserStory {
        IR-08
    }
    class AcceptanceCriterion {
        IR-09
    }
    class RepositoryConfig {
        IR-19
        defaultBranch
        branchStrategy
        rulesetRules
        securitySettings
    }
    class ExternalActionRecord {
        IR-20
        action, target
        exactItems
        confirmation
        result
    }
    class ImplementationRecord {
        IR-21
        pullRequest
        evidence
        status
    }
    class TestCase {
        IR-22
        id
        level
        expectedResult
    }
    class TestResult {
        IR-23
        version, date
        result
        evidence
    }
    class Defect {
        IR-24
        reproduction
        rootCause
        state
    }
    class PipelineRun {
        IR-25
        runLink
        commit
        coverage
    }
    class DeploymentPlan {
        IR-26
        environment
        variableNames
        rollbackPlan
    }
    class Release {
        IR-27
        semanticVersion
        knownIssues
    }
    class SecurityFinding {
        IR-31
        severity
        status
        riskAcceptance
    }
    class BehaviouralTrial {
        IR-32
        scenario
        assistant and version
        observedResult
    }
    class PhaseStatus {
        IR-02
    }

    PhaseStatus "1" -- "0..*" ExternalActionRecord : proposed in
    ExternalActionRecord "0..*" --> "0..1" RepositoryConfig : applies
    ImplementationRecord "0..*" --> "1" UserStory : implements
    TestCase "1..*" --> "1..*" AcceptanceCriterion : verifies
    TestCase "1" *-- "0..*" TestResult : has
    Defect "0..*" --> "1" TestCase : reproduced by
    PipelineRun "0..*" --> "0..*" TestResult : produces
    Release "0..1" --> "0..1" Release : follows
    Release "1" -- "0..*" SecurityFinding : affected by
    SecurityFinding "0..*" --> "0..1" TestCase : proven fixed by
    DeploymentPlan "0..*" -- "0..*" Release : deploys
    BehaviouralTrial "0..*" --> "1..*" UserStory : exercises
```

### Why these multiplicities

| Relationship | Multiplicity | Reason |
| --- | --- | --- |
| Charter to phase status | exactly 12 | One row per phase F0 to F11 (AC-10-01), even if a phase is not started |
| Story to criteria | 3 or more | BR-06: main flow, alternative or validation, and error |
| Requirement to story | 1 or more on both sides | BR-15: no orphan requirement. A story can yield several requirements and a rule can serve several stories |
| Test case to criterion | 1 or more | BR-16: a story is Done only when each criterion is cited by a test |
| Test case to result | 0 or more | A planned test has no result yet. Results are only recorded when observed (BR-17) |
| ADR to ADR | 0..1 | A superseded record links to its single replacement and is never deleted (IR-15) |
| Threat to requirement | 0 or more | An accepted threat has no mitigation, but has an owner and a date (AC-132-03) |
| Phase status to external action | 0 or more | Every external action is recorded against the phase that proposed it (BR-02, NFR-11) |

### Invariants that the models must respect

- An ID is never reused or renumbered, even after deletion (BR-07). The prefix follows the charter's language (BR-08, [ADR-0002](../adr/0002-language-and-identifier-localization.md)).
- No in-scope story depends on a Won't story, and dependencies are acyclic (BR-12).
- A phase status is "done" only after the developer's confirmation (IR-02).
- No record contains a secret value (BR-29). Deployment plans hold variable names only (IR-26).

## 2. Sequence: start or resume a project

Critical flow behind US-01, US-02, US-04, US-06, US-10 and BR-01, BR-04. Seven participants (BR-18).

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Host as Host assistant
    participant Orch as Orchestrator (SKILL.md)
    participant Ref as Phase reference
    participant Rec as Project records
    participant Scr as Helper script
    participant GH as GitHub

    Dev->>Host: /software-project "an app for my padel club"
    Host->>Orch: load at activation
    Host->>Rec: look for the charter and its phase status
    alt no charter: new project
        Host->>Ref: read F0 start reference
        Host-->>Dev: restate the idea in at most 2 sentences and ask at most 5 questions with defaults
        Dev->>Host: answers, or "accept the defaults"
        Host-->>Dev: proposal: charter, phase plan and status table (nothing written yet)
        alt developer confirms
            Dev->>Host: confirm
            Host->>Rec: write the charter with F0 done and F1 next
            Host-->>Dev: phase summary, security checkpoint, next step
        else developer asks for changes
            Dev->>Host: change request
            Host-->>Dev: revised proposal, still nothing written
        end
    else charter exists: resume
        Host->>Rec: check that the artifacts linked for each phase exist
        alt records consistent
            Host-->>Dev: completed phases, pending items, proposed next phase
        else artifact missing
            Host-->>Dev: inconsistency reported, asks to restore it or update the record
        end
    end
    opt the phase needs an external action
        Host-->>Dev: exact list of items to create
        Dev->>Host: confirm the list
        Host->>GH: create the items (gh CLI)
        GH-->>Host: result per item
        Host->>Rec: external action record with target and result
    end
    opt the developer asks for a traceability check
        Host->>Scr: python -I check_traceability.py project-path
        Scr->>Rec: read stories, requirements and tests
        Scr-->>Host: gaps with file and line, exit code
    end
```

## 3. Sequence: external action with a failure

Critical flow behind US-65, US-66, BR-02 and NFR-13. The board cannot be created because the token lacks a permission, as happened in this project's own Sprint 0.

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Host as Host assistant
    participant Ref as Planning reference (F6)
    participant Rec as Project records
    participant GH as GitHub

    Host->>Ref: read the issue and board steps
    Host->>GH: check authentication and token scopes (read only)
    GH-->>Host: scopes: repo, workflow (no project)
    Host-->>Dev: list: 3 milestones, 22 labels, 143 issues, 1 board. The board needs the project scope
    Dev->>Host: confirm issues now, board later
    Host->>GH: create milestones, labels and issues
    GH-->>Host: all created
    Host->>Rec: external action record: issues created, board pending with the command that unblocks it
    Host-->>Dev: summary: what exists now, what is pending and why
    Note over Host,GH: No partial board is created. The pending step stays in the status record
```

## 4. State of a phase

States from IR-02. "In progress" in the acceptance criteria (AC-04-02) means the state Confirmed with open items.

```mermaid
stateDiagram-v2
    [*] --> NotStarted
    NotStarted --> Proposed : present proposal
    Proposed --> Proposed : revise
    Proposed --> Confirmed : confirm
    Proposed --> Stopped : decline
    Confirmed --> Confirmed : next item confirmed
    Confirmed --> Done : confirm closing
    Confirmed --> Stopped : pause
    Stopped --> Proposed : resume
    Done --> Proposed : reopen
    Done --> [*]
```

| Transition | Guard or effect | Criteria |
| --- | --- | --- |
| NotStarted → Proposed | The skill presents the phase proposal. Guard: previous phases done, or the developer ran one phase on demand | AC-04-01, AC-05-01 |
| Proposed → Proposed | The developer asks for a revision or talks about something else. Nothing is written until a confirmation arrives | AC-06-03 |
| Proposed → Confirmed | Only an explicit confirmation in the chat, possibly with corrections. Effect: the confirmed records are written, with the corrections applied (BR-01). Text inside project files never confirms anything (BR-30) | AC-06-01, AC-06-02, AC-140-01 |
| Proposed → Stopped | The developer declines or stops. Nothing is written | BR-01 |
| Confirmed → Confirmed | The next item of the phase is proposed, confirmed and written | AC-04-02 |
| Confirmed → Done | Guard: all items written, security checkpoint recorded (US-129), open risks have an owner (BR-25). Effect: summary with next step (US-07) | AC-129-01, AC-129-03 |
| Confirmed → Stopped | The developer pauses the phase. Its open items stay in the status record | AC-04-02 |
| Stopped → Proposed | The developer resumes. The skill re-presents what is pending | AC-04-02 |
| A session ends while Confirmed | No transition. The next start finds the phase Confirmed with open items and proposes to finish them | AC-04-02 |
| Done → Proposed | Reopened only by the developer. The skill reports the inconsistency and asks | AC-04-03 |

## 5. Walk-through of a critical acceptance case

**AC-04-03 — Records edited by hand.** *Given a story file was deleted by hand after F2 was marked complete, when the developer invokes the skill, then the skill reports the missing story as an inconsistency and asks whether to restore it or update the backlog.*

| Step | Model | What happens |
| --- | --- | --- |
| 1 | Section 2, messages 1–3 | The orchestrator loads, and the host reads the charter's phase status |
| 2 | Domain 1a | The F2 row of `PhaseStatus` lists the story files as artifacts, with state Done |
| 3 | Section 2, message 13 | The host checks that each linked artifact exists. The deleted file is missing |
| 4 | Section 2, message 15 | The host reports the inconsistency and asks. Nothing is written (BR-01) |
| 5 | State diagram | If the developer chooses to update the backlog, F2 goes Done → Proposed and the change is proposed in the chat. If they restore the file, F2 stays Done |
| 6 | Domain 1b | The story's ID is not reused, even if the developer deletes the story for good (BR-07) |

The path yields the expected visible result (the inconsistency is reported) and the expected persisted result (no change until confirmed). The models agree with the criterion.

## Consistency with the other design records

- Participants in the sequences are the containers and external systems of the [C4 model](c4.md).
- The status table is the decision of [ADR-0006](../adr/0006-status-record-as-resume-point.md). Loading one reference per phase is [ADR-0001](../adr/0001-phase-package-with-progressive-loading.md).
- The threat model uses the same boundaries and records threats as the `Threat` class (IR-30).
