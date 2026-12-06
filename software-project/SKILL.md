---
name: software-project
description: Guide new or existing software projects from a user need to a verifiable release. Use for scoping, planning increments, architecture decisions, implementation and testing strategy, or release preparation. Routine fixes can follow the repository's existing workflow.
---

# Software project engineering

Work in the user's language. Preserve the project's established names and conventions. Start with an outcome someone needs. The person responsible for the project decides product goals, trade-offs and acceptable risk. The assistant presents alternatives, carries out authorized work and provides evidence.

## Find the entry point

- **New idea.** Identify the user, situation, observable outcome and material constraints. Outline the first increment someone can use. State reversible assumptions. Ask about decisions whose answers would change scope or feasibility.
- **Existing project.** Read local instructions, README, issue tracker and available build and CI configuration. Trace one workflow from its entry point to storage or output. Compare documentation, implementation and tests. Distinguish observations from inferences. Start with the next unmet need.
- **Blocked project.** Identify the last working state and collect evidence at the point of failure. Seek a harmless reproduction with test data. Find the smallest correction that addresses the cause and verify the original workflow.
- **Single-phase request.** Deliver the analysis, design, plan or review requested. Keep a discussion of options within that scope until the user asks for implementation.

## Choose the next increment

1. State who will be able to do what and how to observe success. For a library, the user may be another program. For batch processing, the outcome may be a file or event.
2. Select a small, complete workflow. Order remaining work by value, dependencies, uncertainty and cost of reversing decisions. A feasibility experiment can come first if it resolves a consequential uncertainty.
3. Link the need, relevant decision, change and test using the team's existing tools. An issue with examples and a linked pull request often suffices. Keep each fact where someone will maintain it.
4. Match effort to risk. For a local utility, check examples and error recovery. For shared data, money or irreversible operations, address permissions, invariants, concurrency, migration and recovery as applicable.

## Deliver the agreed workflow

- For discovery and scope, consult [Product and backlog](references/product.md).
- For interfaces, UX, data, architecture and migrations, consult [Design decisions](references/design.md).
- To take a change through verification and delivery, consult [Implementation, testing and operations](references/delivery.md).
- Use the [short templates](assets/templates.md) when a story, decision or handoff needs recording. Select the fields that serve the decision.

Identify consumers of the existing behavior before editing. Implement through the consumer's actual entry point. Follow the team's branching, review and testing practices. When the environment is accessible, run the relevant checks and capture the outcome. In a chat-only setting, provide usable material and distinguish proposals from executed work.

Permission to edit locally and permission to publish, deploy or change external services depend on the assignment. Respect authorization already given. Before an irreversible action, establish its effect and recovery options.

Close with the usable outcome, supporting evidence and limitations that affect delivery. If another session will continue the work, record the outstanding decision and next step in the existing tracking system.
