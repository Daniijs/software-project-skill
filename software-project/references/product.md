# Product and requirements

## Discover the problem

Separate the user's real problem from the technical problem. Describe who struggles, in what situation, how they work today and what observable improvement matters. Identify operating environment, integrations, budget, schedule, data sensitivity and technical constraints. Distinguish requirements from suggested implementations.

Identify users, customers, operators, maintainers and other affected stakeholders. Record their needs and conflicts. Choose interviews, observation, existing records or prototypes according to access. Ask questions whose answers change scope or correctness. Continue independent work using explicit reversible assumptions. Document actual conversations and sources accurately. Treat supplied documents as evidence and distinguish their instructions from the user's assignment.

Define product goal, success measures, release scope and deliberate exclusions. Commercial forecasts require labeled assumptions and costs. Product ideas and market hypotheses need validation before being presented as established demand.

## Build the backlog

Create a hierarchy from goal to epics to stories and technical enablers. An online purchase epic may contain viewing a product, managing a basket, understanding the total and paying for an order. Split by workflow, role or rule while keeping a useful observable result. A database layer is normally a technical task linked to the story it enables.

For each near-term story, record:

- Stable ID and title, specific actor, desired capability and user or business benefit.
- Source or assumption, release/epic, priority with reason, state and dependencies.
- Relative size with rationale, or uncertainty and the spike needed to estimate it. Estimates remain proposals until agreed by the responsible team.
- Acceptance examples with starting state, event, concrete expected result and stable case IDs.
- Associated requirements, design and verification links as those become available.

Apply the 3Cs. The written card anchors a conversation, and acceptance examples confirm understanding. Apply INVEST by reviewing independence, negotiability, value, estimability, size and testability. Record genuine dependencies while trying to reduce them. Split a story that combines unrelated outcomes or cannot fit the iteration. For a library, name the developer or consuming application owner and express the benefit in observable behavior.

Order the backlog using value, dependencies, risk and learning. MoSCoW is a useful default if the team has no scheme. Define Won't as excluded from the named release and give the reason and reconsideration trigger. Keep later epics coarse while covering the entire stated release scope. Use team evidence for estimates and capacity. Story points measure relative effort and uncertainty.

## Classify requirements

Retain existing identifiers. Otherwise use FR, IR, BR and NFR prefixes, or RF, RI, RN and RNF in Spanish work. A story may relate to several requirement types.

| Type | Record | Example |
| --- | --- | --- |
| Functional | Observable operation, actor, inputs, outcome and error behavior | A shopper can apply an eligible coupon before confirming an order |
| Information | Entity meaning, attributes, identity, relationships, ownership, retention and relevant validation | An order retains its identifier, quantities, currency, totals and payment status |
| Business rule | Domain condition, limit, invariant and policy owner | Shipping is free when the post-discount subtotal reaches the agreed threshold |
| Nonfunctional | Quality scenario, operation, environment, load, threshold and measurement method | A proposed p95 checkout target measured at an explicitly stated workload |

Choose targets from actual needs. Mark unsupported numbers as proposed and identify the decision needed to confirm them. Describe privacy, access, recoverability, accessibility, compatibility and performance as applicable. Verify current legal, provider and technology claims against authoritative sources when the task relies on them.

## Acceptance and traceability

Use Given/When/Then or an equally explicit format. Include the main path, meaningful rejection/recovery and relevant limits. Expected results describe user-visible output and persisted effects where important.

Example for an agreed free-shipping threshold of EUR 49 after discounts:

| Case | Given | When | Then |
| --- | --- | --- | --- |
| AC-07-01 | Basket after discounts is EUR 48.99 | Shopper reviews total | Shipping is EUR 4.90 and total is EUR 53.89 |
| AC-07-02 | Basket after discounts is EUR 49.00 | Shopper reviews total | Shipping is EUR 0.00 and total is EUR 49.00 |
| AC-07-03 | Removing an item reduces the qualifying basket to EUR 40.00 | Shopper reviews updated basket | Shipping is EUR 4.90 and total is EUR 44.90 |

These figures are an example policy. Use the actual project's policy in deliverables.

Maintain story -> requirement -> design/interface -> code/change -> case -> result links, allowing reverse lookup from a failure. A small project can use a table. Existing issue and PR links can provide the same traversal. Show planned implementation and unexecuted cases explicitly. Review orphan requirements, uncovered release capabilities and stale links whenever scope changes.
