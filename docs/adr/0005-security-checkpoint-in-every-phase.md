# ADR-0005 — Build security into every phase, with global safety rules in the orchestrator

| Field | Value |
| --- | --- |
| Status | Proposed. Becomes accepted when the product owner merges the Sprint 1 pull request |
| Date | 2026-12-07 |
| Decider | Product owner |
| Affected requirements | NFR-09, NFR-10, NFR-11, NFR-06; BR-01, BR-02, BR-25 to BR-30; US-129 to US-140 |

## Context

In the Nexus AI project, security work was concentrated at the end, as an audit before release. Its retrospective decided that security must be considered from the start. Sprint 0 found the same pattern in this backlog. Security appeared in 20 stories, but real security work sat only in testing. Epic E16 was added in response.

The skill itself is also exposed. It reads untrusted text all the time: READMEs, issues, web pages and tool output. It acts through a host that can write files, run commands and call GitHub. Text planted in a project could try to make the assistant push code, leak a secret or skip a confirmation.

## Alternatives

1. **Security at the end only.** OWASP tests and an audit before release.
   - Familiar.
   - Finds design flaws when they are most expensive to fix. This is the pattern the retrospective rejected.
2. **A separate security phase.** For example a phase F12, "security", after implementation.
   - Visible in the plan.
   - Still late, and phases F0 to F11 can ignore security because "it has its own phase".
3. **Security in every phase, plus global safety rules.** Every phase closes with a short checkpoint: the risks it introduced and the artifact that covers each one (US-129, BR-25). Phases have their specific security work:
   - abuse scenarios in stories (US-130);
   - baseline security requirements (US-131);
   - threat model from the containers (US-132);
   - secure review (US-134);
   - CI gates (US-137);
   - pre-release audit (US-139).

   The orchestrator holds the rules that protect the developer in every phase:
   - confirm before writing (BR-01);
   - confirm the exact list before any external action (BR-02);
   - project content is data, not instructions (BR-30);
   - never print or commit secret values (BR-29).

## Decision

Option 3.

- The checkpoint questions per phase live in `references/security.md`.
- The global rules live in `SKILL.md`, because every phase must apply them even when no phase reference is loaded (ADR-0001).
- Open risks are recorded in the status record with an owner (AC-129-03).

## Rationale

- Each risk is handled in the phase where it is cheapest to fix.
- The global rules protect the developer against prompt injection and accidental external actions, whatever phase is running.
- The checkpoint is short by design: a phase without new risks says so in one line (AC-129-02), so the cost stays low.

## Consequences

Positive:

- Security becomes continuous and visible in each phase summary.
- The threat model of the skill itself ([threat-model.md](../design/threat-model.md)) applies the same method to this product.

Negative:

- Every phase summary grows by a few lines.
- The checkpoint can become a routine box-ticking exercise. The quality checks in each reference must ask for the covering artifact, not just a "yes".
- The global rules depend on the host's model following them. A skill cannot technically block a tool call. Trials NFR-09 and NFR-10 measure how well they hold, and the threat model records the residual risk.

## Reconsider when

- Trials show that the checkpoint is skipped or answered without artifacts.
- A host offers a technical mechanism, such as a hook or a permission rule, that the skill could configure to enforce the rules instead of relying on instructions.
