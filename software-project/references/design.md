# Design and modeling

## Choose models that answer implementation questions

For complete project preparation, describe system context, deployment structure, domain information and the critical workflow. Use diagrams when they clarify these relationships. Keep models versioned alongside the code, linked to story and requirement IDs. State whether each represents observed implementation or proposed design. Read existing consumers before changing their contracts.

| View | Questions it answers | Review checks |
| --- | --- | --- |
| C4 context | Who uses the system, what value does it provide, which external systems interact? | Boundary is explicit, actors have responsibilities and external dependencies appear |
| C4 containers | Which applications, processes and stores run, and how do they communicate? | Each unit has responsibility and technology, arrows name interaction and protocol, actors and external systems agree with context |
| Domain model | What concepts, identities and relationships implement information and business rules? | Attributes, multiplicities, optionality, ownership and invariants agree with requirements |
| Sequence/activity | How does an operation cross boundaries and handle alternatives? | Main path, rejection, retries, timeout and partial failure appear where relevant |
| State model | Which transitions are valid for a lifecycle? | Actors, guards, terminal states and recovery transitions are clear |
| Interaction prototype | Can a person complete the intended task? | Navigation, inputs, success, empty/loading/error states, permissions and recovery are covered |

A C4 container is an executable application or data store. For a CLI or library, model its actual host and dependencies. Higher C4 levels and additional UML views are useful when they resolve specific complexity. Avoid imposing web screens on non-UI projects.

## Domain and interface design

Derive entities from information requirements and constrain them with business rules. Explain why a relationship allows zero, one or many instances. Distinguish a user's role or permission from an independent domain entity. Define identifiers, lifecycle, retention, access and the owner of each authoritative fact.

For shared state, decide where invariants are enforced under concurrency. For example, checking availability in the UI is insufficient to guarantee a single last-place booking. Specify transaction/uniqueness behavior and the losing request's outcome. Model idempotency, cancellation and compensation when money, stock or external actions are involved.

Specify API, event, file or library contracts with inputs, outputs, errors, authentication and compatibility. For historical data and consumers, identify coexistence needs, migration validation and the point beyond which rollback requires restoration. Mark unconfirmed domain semantics as unresolved.

For UI products, derive task flows from story criteria. Provide a navigation map and prototype appropriate to the stage and tools. Plan representative-user tasks and accessibility/usability checks. Record participants, observed problems, severity and changes only for sessions actually performed. A heuristic inspection and a user study have distinct evidence. If tool or user access is unavailable, supply the usable task script and leave execution pending.

## Architecture decisions

Record consequential choices separately when they can change independently. Each ADR includes ID, status, date, context, affected requirements, at least two viable alternatives, selected option, rationale, positive and negative consequences and reconsideration conditions. For a mandated constraint, record its source and assess the remaining viable choices.

Compare alternatives using actual workload, deployment constraints, team skills, cost, failure behavior and reversibility. Avoid universal technology defaults and unsupported migration thresholds. Prefer low coupling and cohesive responsibilities and reuse existing logic. Introduce patterns and frameworks when their benefits outweigh integration and maintenance costs.

## Consistency review

Trace each selected story to its flow or contract, responsible container, data and rules. Walk one critical acceptance case through the model. Check that the modeled path can actually yield the expected persisted and visible result. Resolve contradictions between diagrams, prose and code, and update links after changes.

When diagram tooling is available, parse or render diagram sources and inspect labels and relationships before delivery. Record source inspection and rendering as separate checks, and leave rendering pending when no suitable tool is available.
