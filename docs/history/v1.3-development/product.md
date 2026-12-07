# Skill product definition

## Problem and evidence

Developers using coding assistants need a repeatable path from an idea to software they can verify and maintain. The first user trial in MascotasApp produced PRODUCT.md, ARCHITECTURE.md, one ADR and a monetization playbook. The product document grouped large features into increments, omitted an actionable story backlog, and supplied acceptance examples for only part of its scope. Business projections lacked supporting evidence. The original prompt and model execution log are unavailable, so this is evidence about the artifacts and the skill's permissive instructions, rather than a controlled comparison of models.

## Target users and stakeholders

| Person | Situation and need | Success signal |
| --- | --- | --- |
| Solo developer | Has an idea and limited time, needs a workable first release | Can select a small story, implement it and verify an observable outcome |
| Existing team | Has conventions and historical data, needs a safe increment | Maintains compatibility and links changes to existing requirements and tests |
| Product owner or client | Owns scope and value, needs understandable decisions | Can inspect priorities, assumptions, acceptance examples and exclusions |
| Maintainer or reviewer | Takes over AI-assisted work | Can distinguish implemented, tested, proposed and blocked work |
| Assistant using the skill | Has limited context and different host tools | Finds the required workflow and references without host-specific dependencies |

These are inferred user groups, not research interviews. The requesting developer supplies the observed failure and desired methodology. Acceptance by other users remains to be tested.

## Product goal

Enable an assistant to turn an authorized software request into an appropriately scoped, traceable increment with usable requirements, design and verification evidence. For complete project preparation, a feature list alone is insufficient.

## Scope and constraints

The distributable skill and public development records are English. Generated project work follows the user's language. Support new applications, libraries, CLIs and existing systems across Codex, Claude Code and Antigravity through portable Markdown. Preserve existing project conventions and authorization. A narrow task receives proportionate artifacts. Full project preparation includes a product definition, story backlog, classified requirements, iteration plan, design and test plan, with their relationships explicit.

Exclude universal technology choices, invented research, guaranteed commercial outcomes, mandatory academic reports, fixed coverage percentages and automatic external deployment. Human stakeholders own product decisions and acceptance. An assistant can prepare proposals and run authorized work.

## Definition of Done for this revision

- Each selected story has observable acceptance checks and an evidence link.
- Instructions and examples cover requirements, Scrum adaptation, modeling, implementation, testing and operation.
- A fresh behavioral evaluation produces actionable artifacts and preserves task boundaries.
- Existing executable importer regression checks retain their expected baseline behavior.
- Skill metadata and local reference links validate, and installed packages match the reviewed package.
- Remaining limitations and unexecuted tests are recorded. Human acceptance is pending until supplied.
