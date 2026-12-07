# ADR-0006 — Keep the phase status in the charter and check it against the records at every start

| Field | Value |
| --- | --- |
| Status | Proposed. Becomes accepted when the product owner merges the Sprint 1 pull request |
| Date | 2026-12-07 |
| Decider | Product owner |
| Affected requirements | NFR-12, NFR-17; IR-01, IR-02; US-04, US-05, US-07, US-10, US-129 |

## Context

A project spans many sessions, and a new session starts with no memory of the previous one. To resume (US-04), the skill must know:

- which phases are complete;
- which phase is in progress and what is pending in it;
- which security risks are open.

Developers also edit records by hand, so the stored state can disagree with the files (AC-04-03).

## Alternatives

1. **Infer the state from the files.** No stored state. At each start, the skill looks for stories, requirements, design records and so on, and deduces the phase.
   - Nothing extra to maintain.
   - Ambiguous. A half-written design folder does not say which items are pending, and a project with its own layout defeats the detection.
2. **A hidden machine-readable file.** For example a `.software-project/state.json`.
   - Precise and easy for a script to read.
   - Invisible to the team, easy to forget in reviews, and one more file format in the package.
3. **A phase status table in the charter, checked at every start.** The charter (IR-01) holds a table with one row per phase F0 to F11 (IR-02): status, artifacts with links, pending items, open security risks. At every start the skill reads the table and checks that the linked artifacts exist. Any mismatch is reported before anything else.

## Decision

Option 3. The table is the resume point. The files remain the evidence: a phase marked complete whose artifacts are missing is reported as an inconsistency, and the developer decides whether to restore the files or update the record (AC-04-03). Each phase closing (US-07) updates its row in the same confirmed write as the phase's records.

## Rationale

It is readable by people and by the skill, it lives where the project's vision already lives (US-10), and it does not need a new file format. The check at start combines the precision of option 2 with the safety of option 1.

## Consequences

Positive:

- Resuming is a read of one table plus a link check.
- A teammate sees the project state in the charter.
- Hand edits are detected.

Negative:

- The table must be updated at every phase closing. If a session ends before the closing, the next start sees the phase as in progress and lists what exists. This is the intended recovery.
- The link check reads every linked file at start, which costs context on large projects. It checks existence, not content. Content checks are done by the traceability script (US-123) when the developer asks.

## Reconsider when

Trials of NFR-12 show wrong resume points, or teams consistently keep the charter outside the repository.
