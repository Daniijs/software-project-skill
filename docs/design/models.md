# Domain, interaction and state models

The models describe the records skill v2.0.0 keeps in a target project and how one invocation uses them.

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
