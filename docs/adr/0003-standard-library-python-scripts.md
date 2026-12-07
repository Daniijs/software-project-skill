# ADR-0003 — Write the helper scripts in Python with the standard library only

| Field | Value |
| --- | --- |
| Status | Proposed. Becomes accepted when the product owner merges the Sprint 1 pull request |
| Date | 2026-12-07 |
| Decider | Product owner |
| Affected requirements | NFR-02, NFR-15, NFR-16, NFR-01; US-64, US-75, US-121, US-123 |

## Context

Two jobs need deterministic code rather than model judgement:

- **Traceability check (US-123):** find stories without criteria, criteria without tests, requirements without stories, duplicate IDs and broken links. A model reading many files misses gaps; a script does not (NFR-16).
- **CSV export (US-64):** quote commas and quotes correctly, so the file opens without shifted columns (AC-64-02).

The scripts run on the developer's machine through the host's shell, or in a code sandbox (ChatGPT, Claude.ai). Some hosts have no terminal at all (US-75).

## Alternatives

1. **No scripts.** The assistant does both jobs by reading and writing files.
   - Nothing to install or test.
   - Results vary between runs and models, and cannot be unit-tested. That breaks NFR-16.
2. **Python with third-party packages**, for example a Markdown or YAML parser.
   - Less parsing code.
   - Needs `pip install` before first use. Fails in sandboxes without network, and adds a supply-chain surface the skill would ship to every user.
3. **Node.js scripts.**
   - Node is common in web projects.
   - Not present in every sandbox, and less common than Python on data and backend teams.
4. **Python 3 standard library only, run with `python -I`.**
   - Runs wherever Python 3 runs, including the code sandboxes.
   - More parsing code to write and test.

## Decision

Option 4.

- Every script imports only the standard library. The packaging check (US-125) rejects any other import.
- Scripts are run with `python -I`, so a file in the project with the name of a standard module cannot be imported instead of it.
- Scripts take the project path as an argument and never execute text read from the project.
- Scripts never write outside the path they are given. The traceability check only reads. The export writes one CSV file whose name is given in its output.
- Every scripted action has manual steps in its phase reference, for hosts without a terminal (NFR-02).

## Rationale

It is the only option that satisfies NFR-02 in every supported host, and it keeps results testable (NFR-15, NFR-16). The extra parsing code is limited: records are Markdown tables and headings with a known shape.

## Consequences

Positive:

- Zero installation.
- No third-party dependency to audit.
- Unit tests run in CI with no setup beyond Python.

Negative:

- Hand-written parsing of Markdown tables. The scripts support the shapes the templates produce, not arbitrary Markdown. Tests must cover the edge cases: escaped pipes, code spans and localized IDs.
- A minimum Python version must be stated and tested in CI. Proposed: 3.9, the oldest version still common in sandboxes; to confirm in Sprint 2.

## Reconsider when

- A required check cannot be written reasonably without a parser library.
- A supported host stops offering Python.
