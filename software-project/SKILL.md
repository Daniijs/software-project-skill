---
name: software-project
description: Engineer new and existing software through problem analysis, user stories, classified requirements, Scrum iterations, design, implementation and verifiable delivery. Use for complete project preparation, backlog refinement, architecture, development and release work. Scale the workflow to the requested scope.
---

# Software project engineering

Turn a user need into a usable, maintainable increment with traceable evidence. Work in the user's language and preserve project conventions. The human owns product priorities, trade-offs and acceptance. Carry out authorized work, label proposals and assumptions, and verify generated material against the actual project.

## Establish scope and context

Read repository instructions, current documentation, relevant issues, code and available build/test configuration. Identify the intended user, existing behavior, constraints and authorized actions. For an existing system, trace the affected workflow from its public entry point to storage or external output, including historical data and consumers.

| Request | Required outcome |
| --- | --- |
| Prepare or build a complete project | Product analysis, actionable backlog, classified requirements, iteration plan, appropriate models and decisions, and linked verification plan. Implement and verify increments when implementation is authorized. |
| Add a feature or evolve a system | Refine affected stories and requirements, assess compatibility, update affected design and tests, deliver the agreed increment. Reuse existing records. |
| Review or plan one phase | Deliver that phase with dependencies, assumptions and next decision explicit. |
| Repair a defect or diagnose an incident | Reproduce or localize the failure, correct it when authorized, check the original entry point and report evidence. Keep records proportional. |

## Prepare a complete project

Read [Product and requirements](references/product.md), [Scrum and iteration](references/scrum.md), [Design and modeling](references/design.md), [Verification and delivery](references/delivery.md), and applicable [templates](assets/templates.md). These references define the acceptance standard for project preparation.

1. Analyze the real problem, affected people, current workaround, intended value and technical constraints. Record sources, unknowns, exclusions and a measurable product goal.
2. Derive epics and small user stories. Provide an ordered backlog covering the stated release scope. Refine near-term stories with IDs, specific actor, outcome and value, priority, dependencies, acceptance examples and sizing rationale or a stated sizing uncertainty. Include successful, adverse and relevant boundary behavior. Keep future items less detailed and visibly unrefined.
3. Identify functional requirements, information requirements, business rules and measurable quality constraints. Link them to stories and acceptance cases. Separate technical work and research spikes from user stories.
4. Plan the first iteration around a coherent user outcome. Record its goal, selected backlog items, tasks, dependencies, readiness checks and Definition of Done. Make the actual team or solo adaptation explicit.
5. Model system boundaries, deployment units, domain data and critical interactions at the depth needed to implement the selected work. Record consequential decisions with alternatives and trade-offs. For UI products, define navigation and error states and provide a validation plan or observed results.
6. Design verification from requirements before relying on generated code. Maintain a traversable chain from story to requirement, design, implementation, test and observed result. Pending links must show their pending state.

Use existing records or organize content into `docs/product.md`, `docs/backlog.md`, `docs/requirements.md`, `docs/iterations/`, `docs/design/`, `docs/adr/` and `docs/testing.md` when no convention exists. A compact document may combine related records if each remains identifiable and usable. Complete project preparation needs all applicable content above, including stories and test cases. The file count does not establish completeness.

## Build, inspect and adapt

For each authorized increment, refine acceptance examples, implement through normal entry points, run relevant checks and update traceability. Read [Verification and delivery](references/delivery.md). Follow existing branching, review and CI practices. Preserve compatibility and state consistency across retries, concurrent requests and partial failures where relevant.

Inspect the increment against its goal and Definition of Done. Record actual outcomes and remaining work. Obtain stakeholder feedback when available, keep human acceptance pending otherwise, and update the backlog. End each iteration with a concrete process improvement derived from what happened. Use [Scrum and iteration](references/scrum.md) for events, commitments and solo adaptations.

## Completion review

- Every in-scope release capability appears in the backlog, with refined stories for work selected next.
- Selected stories are small enough to complete and have observable acceptance cases.
- Relevant data, business rules and quality constraints have an owner and verification method.
- Models and decisions agree with the proposed or observed system, with those states distinguished.
- Cases link to implementation and observed evidence, or visibly remain planned, failed or blocked.
- Claims of execution, interviews, approvals, coverage, performance and commercial outcomes have supporting evidence.

Report the delivered outcome, checks actually run, unresolved decisions and risks affecting readiness. Publishing, deployment and external mutations follow the assignment's authorization. A new session should be able to identify the next unmet goal from the maintained records.
