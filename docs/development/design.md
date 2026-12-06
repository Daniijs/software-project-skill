# Skill design

## Context and execution structure

This product is an instruction package loaded by a host assistant. The host provides model execution, file access and tools. The skill defines the engineering workflow and evidence standard. Local installation is a copy of the package, and updates need explicit synchronization.

```mermaid
flowchart LR
    Developer[Developer or product owner] -->|Request and feedback| Host[Host coding assistant]
    Host -->|Loads instructions| Package[software-project package]
    Host -->|Reads and changes within authorization| Project[Target project and maintained records]
    Host -->|Runs checks| Tools[Host tools and test runners]
    Tools -->|Observed results| Host
    Host -->|Increment and evidence| Developer
```

The package has no independent runtime service or database. SKILL.md routes request scope and completion review. Product, Scrum, design and delivery references provide detailed procedures. Templates define usable records. Development documentation and evaluation rubrics stay outside the installed package.

## Information relationships

One product goal can have many backlog items. A story may relate to several requirements, and a requirement may support several stories. A selected story has acceptance cases. A case may have multiple execution results for different versions and environments. A planned case can have zero results. An iteration selects backlog items and produces a reviewed increment. Human acceptance is an independently recorded decision.

```mermaid
erDiagram
    PRODUCT_GOAL ||--o{ BACKLOG_ITEM : organizes
    BACKLOG_ITEM }o--o{ REQUIREMENT : motivates
    BACKLOG_ITEM ||--o{ ACCEPTANCE_CASE : specifies
    REQUIREMENT }o--o{ ACCEPTANCE_CASE : verified_by
    ACCEPTANCE_CASE ||--o{ EXECUTION_RESULT : records
    ITERATION }o--o{ BACKLOG_ITEM : selects
```

These are logical record relationships, expressed in Markdown and existing team tools. They do not prescribe a storage implementation for host projects.

## Critical workflow

1. User requests complete project preparation.
2. Host loads SKILL.md and its full-project references.
3. Assistant identifies problem, users and constraints, labeling inferred facts.
4. Assistant writes/refines stories, classifies requirements and plans the iteration.
5. Assistant supplies models, decisions, cases and traceability.
6. Completion review detects omitted capability, untestable criterion or unsupported claim and feeds it back into refinement.
7. Assistant delivers planned artifacts with actual execution and acceptance states. An implementation request then advances selected stories through code and observed verification.

For a narrow repair, routing goes directly to the affected workflow and proportionate verification. Existing repository conventions supply the record locations. Consequential uncertainty becomes an explicit question or a bounded spike. Reversible assumptions allow independent work to proceed.

## Traceability for this revision

| Stories | Requirement / acceptance | Package element | Verification |
| --- | --- | --- | --- |
| US-01 | FR-01 / AC-01 | product.md, SKILL.md | E5-01 |
| US-02 | FR-02 / AC-02 | product.md, templates.md | E5-02, E5-03 |
| US-03 | IR-01 / AC-03 | product.md, templates.md | E5-04, E5-08 |
| US-04 | BR-02 / AC-04 | scrum.md | E5-05, E5-09 |
| US-05 | AC-05 | design.md | E5-06 |
| US-06 | BR-01, NFR-03 / AC-06 | delivery.md | E5-07, E5-08, importer baseline |
| US-07 | AC-07 | delivery.md | Technical inspection of CI/release guidance, outage exercise available for later execution |
| US-08 | NFR-01, NFR-02 / AC-08 | Package and evals/README.md | Metadata, links, fresh project, narrow task, installation hashes |

Result evidence is maintained in [review.md](review.md). Cases not executed retain that state.
