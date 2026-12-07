# software-project

A portable skill for AI coding assistants that helps a developer turn a user need into a small, testable software release. Give it an idea, a repository, or a failing workflow. It helps decide what to build next, which constraints matter, and what evidence would justify shipping the change.

For complete project preparation, it produces a problem and stakeholder analysis, an ordered story backlog, classified requirements, a Scrum or explicitly adapted iteration plan, appropriate architecture/domain models, decisions and traceable verification cases. Near-term stories include acceptance examples and dependencies. Future scope stays visible with less detail.

The workflow covers requirements, design, implementation, testing and operation within each usable increment. It distinguishes proposed decisions, implemented behavior, executed checks and human acceptance. Read the [development records](docs/history/v1.3-development/product.md) to see how this revision applies the same practices to the skill itself.

[Download the skill](https://github.com/Daniijs/software-project-skill/releases/latest/download/software-project.zip) · [Read the instructions](software-project/SKILL.md) · [Run the evaluations](evals/README.md)

## A worked example

> Our dispatchers import delivery records from CSV. Retrying an interrupted import sometimes counts the same delivery twice. Help me plan the fix.

The first useful question is how the business identifies a delivery. Two deliveries can have identical addresses and amounts. Once the team confirms that the carrier's delivery ID is stable within a customer account, the assistant can propose a concrete increment:

1. Trace one import from the CLI or upload endpoint to the database. Find out whether rows are committed together or individually.
2. Agree on the rule: importing the same delivery twice for the same account counts it once. Two accounts may use the same carrier ID. A changed amount on an existing ID needs an explicit conflict policy.
3. Exercise the real risk: interrupt the import after its first committed row, retry the same file, and inspect persisted deliveries and totals. Repeat with another account.
4. Record the decision, the affected entry point, and the evidence in the team's existing issue or pull request.

That is a planning result. If asked to implement it in a repository, the assistant can then change the actual import path and run the checks available there. A chat-only assistant can draft the procedure and expected results.

## What to give it and what to expect

| Starting point | Useful input | Expected output |
| --- | --- | --- |
| New product or internal tool | Intended user, one real example, constraints | A first usable slice, acceptance examples, material unknowns and deliberate exclusions |
| Feature in an existing codebase | Repository, request and one expected behavior | A trace through existing consumers, a scoped change, relevant tests and observed results |
| Design decision | Alternatives, workload, operational limits | A decision with trade-offs and a measurable reason to revisit it |
| Production incident | Failing operation, last known good state, sanitized traces | Confirmed facts, ranked explanations, the next discriminating check and an end-to-end recovery criterion |
| Release or handoff | Target environment, migration needs, authorization | Release evidence, remaining risks, rollback limits and the next owner or decision |

## How to use it

Download and extract the ZIP. Install the entire `software-project` folder, including its references.

| Environment | Use |
| --- | --- |
| Codex | Install globally in `~/.codex/skills/`, or into `.agents/skills/` in one project. Ask “Use $software-project to prepare the complete project for …” |
| Claude Code | Install globally in `~/.claude/skills/`, or into `.claude/skills/` in one project. Invoke `/software-project` and describe the outcome. |
| Antigravity | Install globally in `~/.gemini/config/skills/`. Ask the assistant to use `software-project` and describe the outcome. |
| Cursor | Not yet verified. Cursor 2.4 and later document skills in `.cursor/skills/` of a project; see the [Cursor spike](docs/design/cursor-spike.md). |
| Other assistants | Use the skill importer if available. With repository access, point the assistant at `software-project/SKILL.md`. In a file-enabled chat, attach the instructions and relevant references. |

The skill consists of Markdown files. It works with the team's language, stack and tracking tools. Its ability to edit files, run tests or deploy depends on the host environment and the user's authorization.

## Inside the package

- [Product and backlog](software-project/references/product.md) explains how to turn a need into a vertical slice and measurable acceptance criteria.
- [Scrum and iteration](software-project/references/scrum.md) covers goals, responsibilities, backlog selection, Definition of Done, inspection and adaptation, including solo work.
- [Design decisions](software-project/references/design.md) covers interfaces, states, ownership, architectural trade-offs and migration compatibility.
- [Delivery](software-project/references/delivery.md) connects risks to unit, integration and workflow tests, release checks and recovery.
- [Templates](software-project/assets/templates.md) provides short records for an increment, an architecture decision and a release handoff.

## Evaluate or contribute

The [evaluation kit](evals/README.md) includes a runnable repository exercise and blind prompts for planning, diagnosis and migration. When proposing a change, include the input, the decision the assistant made, and the observable result you expected. [MIT license](LICENSE).

Complete-project preparation and narrow-task scope now have dedicated behavioral rubrics. See the [revision review](docs/history/v1.3-development/review.md) for observed results and pending validation. The [curriculum map](docs/history/v1.3-development/curriculum-map.md) records the source material and adaptations behind the methodology.
