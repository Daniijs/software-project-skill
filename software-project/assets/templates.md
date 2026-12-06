# Project record templates

Use existing team records where they provide the same information. These templates support complete project preparation and ongoing increments. Scale detail to scope and keep unknown fields explicitly unresolved. Preserve stable identifiers across edits.

## Product definition

- Real problem, current workaround and evidence/source
- Target users and affected stakeholders, their needs and conflicts
- Product goal and observable success measure
- Technical problem, operating environment, constraints and dependencies
- Release scope, exclusions and rationale
- Assumptions, validation method and outstanding decisions

## Refined user story

- ID, title, epic/release and state
- As [specific actor], I want [capability], so that [observable benefit]
- Source or assumption and conversation notes
- Priority and rationale
- Estimate and rationale, or uncertainty/spike needed
- Dependencies and relevant FR/IR/BR/NFR identifiers
- Acceptance cases with stable IDs, Given/When/Then and concrete expected results
- Main path, adverse behavior and relevant boundary cases
- Design/interface, implementation/change and test/evidence links as available

## Requirement record

| ID | Type | Statement / data definition / invariant | Source and status | Related stories | Verification cases |
| --- | --- | --- | --- | --- | --- |

For information, include identity, attributes, relationships and ownership. For quality, specify measurement conditions, workload, threshold and method or mark them proposed.

## Iteration plan and progress

- Actual working arrangement, responsibilities and iteration boundary
- Product Goal and Sprint/iteration Goal
- Selected story IDs, capacity assumptions and sizing rationale
- Tasks, dependencies, impediments and current states
- Readiness checks and shared Definition of Done
- Progress inspections and changes actually made
- Review against the goal, demonstrated evidence and stakeholder acceptance state
- Retrospective observation, improvement, owner and next check

## Architecture decision

- ID, title, status and date
- Context, constraints and affected requirement/story IDs
- Viable alternatives and their benefits and costs
- Selected option and justification
- Positive and negative consequences, migration/recovery implications
- Reconsideration conditions and replacement link when superseded

## Verification case

- Case ID, story/requirement IDs and test level/technique
- Version/environment and preconditions
- Input data and repeatable action/steps or executable command
- Expected observable output and persisted effects
- State: planned / passed / failed / blocked
- Actual result, evidence and defect reference when executed

## Traceability record

| Story | Requirements | Design / contract | Code / change | Cases | Observed result / evidence |
| --- | --- | --- | --- | --- | --- |

Use explicit planned or not-applicable states for absent artifacts, with reasons where needed. Resolve missing coverage for selected release capabilities before claiming readiness.

## Release or handoff

- Revision and delivered behavior
- Target environment and external prerequisites
- Checks actually run and observed outcomes
- Configuration/run instructions, migrations and recovery limits
- Remaining defects, decisions, risks and next owner
- Technical readiness and human acceptance state
