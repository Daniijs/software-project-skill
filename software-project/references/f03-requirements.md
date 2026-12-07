# F3 — Requirements and traceability

Goal: every story classified into requirements that can be verified, and a matrix that links each story to everything built for it.

## 1. Functional requirements (FR)

One requirement per observable operation, with actor, trigger or input, observable output and error behaviour, linked to its stories. A story whose criteria search and book gets two requirements. Remove technology from requirements ("stores the booking in PostgreSQL" becomes the observable behaviour); technology belongs to F5.

## 2. Information requirements (IR)

One per entity: meaning, attributes with format and whether mandatory (a phone number states its format), identity, relationships, data restrictions and retention. Personal data states its retention period or marks it as a decision for the product owner.

## 3. Business rules (BR)

Conditions, limits and invariants, each with its source and owner. A rule from an interview cites the minutes ("minutes 01"). A rule the assistant inferred is marked an assumption to confirm with its owner. Each rule lists the acceptance criteria that test it, or "missing".

## 4. Non-functional requirements (NFR)

Organize by quality characteristic: usability, performance efficiency, security, reliability, maintainability, compatibility, portability. Each one states the operation, the conditions (workload, data size, environment), a threshold (a percentile for times) and the measurement method. A number without evidence is marked proposed with the decision needed to confirm it ("p95 below 2 s with 50 concurrent users, proposed").

Check every characteristic. If one that matters is missing, report it and propose requirements: personal data with no security requirement is always reported.

**Security baseline.** For every product with users or data, propose these as NFRs with a measurable check: authentication; authorization per role; input validation and size limits; request rate limits; revocable sessions; errors without internal details; security logging. Mark an item not applicable with the reason (an offline tool without accounts needs no sessions). If the product owner removes an item, write the risk it leaves open next to the decision.

## 5. Verification method

Each business rule and non-functional requirement names how it is verified: acceptance test, load test with the requirement's workload, timed task with representative users, security scan, review. A requirement that cannot be checked is rewritten until it can.

## 6. Traceability matrix

One row per story with: requirements, acceptance criteria, screens (F4), architecture element and decisions (F5), implementation (F8), tests and results (F9). Columns of later phases show "pending". Use [the matrix template](../assets/traceability.md).

- Report a requirement linked to no story as an orphan and ask whether to link or remove it.
- The matrix is readable in both directions: searching an AC or test name finds its story.
- **Keep it current.** Every phase from F3 to F10 that adds screens, containers, decisions, code or tests updates the matrix in the same confirmed write. When a story leaves scope, flag its requirements for review instead of deleting them. A test written but not run shows "planned", never "passed".
- With a terminal, run `python -I <skill-folder>/scripts/check_traceability.py <project>` and report its findings. Without one, check by hand: every story has criteria, every requirement has a story, every criterion has a test once F9 starts, no identifier is duplicated, every link resolves.

## 7. Files

Default: `docs/requirements/functional.md`, `information.md`, `business-rules.md`, `non-functional.md` and `docs/traceability.md`. Fill "related rules and requirements" on each story card. Templates: [requirements](../assets/requirements.md), [traceability](../assets/traceability.md).

## Quality checks

- No orphan requirement; no technology inside a functional requirement.
- Every NFR has conditions, threshold and method; unproven numbers are marked proposed.
- The security baseline was proposed or each item was marked not applicable with a reason.
- The matrix shows pending links as pending.

Then run the F3 checkpoint in [security.md](security.md).
