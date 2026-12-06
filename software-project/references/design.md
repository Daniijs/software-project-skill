# Design decisions

Start with the critical workflow. Mark boundaries between the user, application, storage and external services. Use a C4 context or container diagram when the team needs to understand what is deployed and which components communicate. Use a sequence diagram for waits, retries or partial failures. Use a state diagram when the order of changes matters.

For a user interface, cover the main path, an empty state, missing permissions and failure recovery. For a CLI or library, provide examples of inputs, outputs, errors and compatibility. A small prototype can clarify a decision before implementation.

For each shared data item, identify its owner, stable identifier, lifecycle and the rules that must hold during concurrent operations. Decide where to enforce them. For example, a database uniqueness constraint can prevent double booking even when two clients both see an available slot.

Record an architecture decision when it affects multiple components, is costly to reverse or involves an important trade-off. Compare viable options against actual load, staffing and operational constraints. State which signal would prompt reconsideration.

For existing projects, inventory known consumers and historical data. For incompatible changes, plan a coexistence period, a check of migrated data and the point beyond which rollback requires restoration. For sensitive data, define who can read, change and export each resource.
