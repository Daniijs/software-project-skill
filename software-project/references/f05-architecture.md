# F5 — Architecture and models

Goal: the decisions that are costly to reverse recorded with their alternatives, and diagrams that agree with the stories, the requirements and each other.

Draw every diagram in Mermaid inside Markdown, so it lives in the repository and changes with it.

## 1. C4 diagrams

| Level | When | Content |
| --- | --- | --- |
| 1. Context | Always | The system as a black box, each person (from the stakeholder map) and each external system, with a labelled interaction |
| 2. Containers | Always | Each application and data store with name, responsibility and technology; every arrow names the interaction and protocol |
| 3. Components | Only for a container with complex internal structure | The components of that container only; state why simpler containers are left out |
| 4. Code | Not drawn | Usually generated from code; offer the class diagram instead |

Checks: every stakeholder who uses the system appears in the context diagram; internal parts (a database) move from the context diagram to the containers; every external system of the context diagram is connected to a container. A command-line tool or library shows the real host and files, not an invented server.

## 2. Architecture decision records

Write one ADR for each decision that is costly to reverse: architectural style first, then stack, persistence, authentication, deployment and external providers. Use [the ADR template](../assets/adr.md): context, at least two viable alternatives, decision, positive and negative consequences, when to revisit it, and the requirements it serves.

- Status lifecycle: proposed → accepted (with date) when the product owner approves; superseded (with a link to the new ADR) when replaced. Never edit the decision of an accepted ADR; write a new one.
- A technology mandated by the client is recorded as the context; the ADR assesses the remaining choices.
- A trivial choice (a date formatting library) gets no ADR; mention it in the code or the README.
- Every pattern or framework names the problem it solves and its cost. For a small product, warn about extra layers and propose the simpler option. Compare frameworks by team knowledge, requirements and maintenance.

## 3. Domain class diagram

Derive classes from the nouns of the stories and the information requirements. Singular names, typed attributes, multiplicities at both ends, composition only when the part cannot exist without the whole. Remove getters, setters and framework classes. Business rules that constrain relationships appear as notes, and the multiplicities agree with them.

## 4. Sequence diagrams

One per critical flow: registration, sign-in and the main operation. Participants match the containers. Failure paths use `alt`, optional steps `opt`, repetition `loop`. At most seven participants; group or split larger ones. Link each diagram from its story card.

## 5. State diagrams

One per entity with a meaningful lifecycle (a booking that is confirmed, cancelled or completed), with initial, final and intermediate states. Every transition matches an acceptance criterion and every guard a business rule. A transition with no criterion is reported as a gap, with the question whether it is allowed. An entity with a single state gets no diagram.

## 6. Walk a critical criterion through the models

Take one critical acceptance criterion and follow it through the containers, classes and messages. Report each contradiction (a sequence that calls a container that does not exist) and propose which model to fix. Ask where concurrency rules are enforced (two users booking the last slot) and record the answer.

## 7. Security architecture

Before the designs are confirmed, run the F5 checkpoint in [security.md](security.md): trust boundaries on the container diagram, a threat list by STRIDE category for each boundary and data store, and the mitigation or accepted risk for each threat.

## 8. Images

Platforms that do not render Mermaid need images. With a terminal and a Mermaid renderer, export each diagram next to its source. Without one, give the steps to export with a local or online tool and record the rendering as pending. A syntax error is fixed in the source before exporting.

## 9. Files

Default: `docs/design/c4.md`, `docs/design/models.md` (classes, sequences, states), `docs/adr/NNNN-title.md`, `docs/security/threat-model.md`. Update the architecture columns of the traceability matrix.

## Quality checks

- Context and container diagrams agree with the stakeholders and with each other.
- Every ADR has two alternatives and a status.
- Every state transition has a scenario; every sequence participant is a container.
- One critical criterion has been walked through the models.
