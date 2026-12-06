# ADR-001 — Use a scoped workflow with explicit completion criteria

- Status — Adopted for this revision by the assistant, pending requester review
- Date — 2026-12-06
- Affected items — US-01–08, FR-01, FR-02, IR-01, BR-01, BR-02

## Context

The first trial produced a broad feature description with insufficient story and test detail. The earlier portable skill offered good advice but allowed an assistant to skip the artifacts needed for complete project preparation. Users also need narrow repairs to stay efficient.

## Alternatives

1. Keep a short advisory checklist. It minimizes context, but leaves completion ambiguous and reproduces the observed omission risk.
2. Require the same full document set for every request. It makes outputs predictable, but overburdens small repairs and conflicts with established repositories.
3. Route by requested outcome and enforce content completeness for full project preparation. Keep detailed guidance in portable references and use observable behavioral evaluations.

## Decision

Choose option 3. SKILL.md establishes scope and completion criteria. Product, Scrum, design and delivery references supply operational detail. Templates make the resulting work inspectable. Source mapping and this product's development records live outside the installed skill, preserving a focused runtime package.

## Consequences

Complete preparation needs more reading and output than the earlier skill. Routing and explicit content requirements reduce the chance of an attractive but unusable document bundle. Narrow requests reuse the existing workflow. Behavioral evaluations are necessary because metadata and link validation cannot measure planning quality.

Reconsider if independent trials consistently omit the same artifact or produce unnecessary process. Improve routing or the relevant acceptance standard based on the observed failure.
