# ADR-0001 — Organize the package as an orchestrator plus one reference per phase

| Field | Value |
| --- | --- |
| Status | Accepted 2026-12-07 (Sprint 1 pull request #146 merged) |
| Date | 2026-12-07 |
| Decider | Product owner |
| Affected requirements | NFR-04, NFR-14, NFR-05, NFR-12; US-04, US-05, US-114, US-115, US-125; BR-31 |
| Supersedes | In part, [v1.3 ADR-001](https://github.com/Daniijs/software-project-skill/blob/v1.3.0/docs/development/adr-001-workflow-and-package.md) (topic references instead of phase references) |

## Context

This is the architectural style decision (US-50). Skill v2 must cover 12 phases (F0 to F11) and 134 stories. The host loads `SKILL.md` into the assistant's context when the skill activates, and reads other files only when the instructions point to them. Context is limited, and instructions that are not relevant to the current step distract the model.

Quality requirements that drive the choice:

- NFR-04: `SKILL.md` under 500 lines; a phase reads only its own reference files.
- NFR-14: each phase's instructions live in one reference file, linked from `SKILL.md`.
- NFR-12: a new session resumes at the right phase.
- NFR-05: the skill activates for the right requests.

v1.3 used four topic references (product, Scrum, design, delivery). A full project preparation read all four, about 170 lines. A single phase could not be loaded on its own.

## Alternatives

1. **One large `SKILL.md`.** All phases in one file.
   - Simple to install and to review in one place.
   - It cannot stay under 500 lines with 12 phases, and every activation loads every phase.
2. **Topic references, as in v1.3.** `SKILL.md` plus a few references grouped by subject.
   - Few files.
   - A phase mixes with unrelated topics, and the phase-to-file mapping is not one-to-one, so single-phase runs (US-05) load more than they need.
3. **Orchestrator plus one reference per phase.** `SKILL.md` holds activation, routing, phase detection and the rules that apply in every phase. `references/` holds one file per phase F0 to F11, plus cross-cutting files for security and identifiers. `assets/` holds templates and `scripts/` holds the helper scripts.
   - Each phase loads only its file.
   - More files to keep consistent.
4. **One skill per phase.** Twelve separate skills.
   - Each one is minimal.
   - Activation becomes ambiguous between twelve descriptions (NFR-05), the rules that apply everywhere are duplicated, and the user must install twelve packages.

## Decision

Option 3.

```
software-project/
├── SKILL.md            orchestrator: activation, routing, phase detection, global rules
├── references/
│   ├── f00-start.md … f11-review.md      one per phase
│   ├── security.md                       checkpoint questions per phase, content-as-data rule
│   └── identifiers.md                    prefixes per language, ID stability
├── assets/             record templates, repository files, CI workflow
└── scripts/            check_traceability.py, export_csv.py
```

File names are indicative; Sprint 2 fixes them.

## Rationale

- It is the only option that satisfies NFR-04 and NFR-14 at the same time.
- Single-phase runs (US-05) and narrow requests (US-114, US-115, BR-31) load the orchestrator plus one reference.
- The rules that apply everywhere stay in one place, the orchestrator, so no phase can lose them. Examples are confirming before writing (BR-01, BR-02), treating content as data (BR-30) and the security checkpoint (BR-25).
- One activation description avoids competition between skills (NFR-05).

## Consequences

Positive:

- Smaller context per step.
- A change to one phase touches one file.
- The packaging check can verify that every phase file exists and is linked (NFR-14).

Negative:

- About 16 files to keep consistent. Terms and identifiers must not drift between phases. The identifiers file and the packaging check mitigate this.
- A phase that needs a fact from an earlier phase must read it from the project records, not from the earlier reference. This is intended: the records are the source of truth (ADR-0006).
- Hosts that load the whole folder at once gain nothing, but lose nothing either.

## Reconsider when

- Trials show that the assistant fails to open the phase reference and works from the orchestrator alone in more than one trial per host.
- A host imposes a file limit that the package exceeds.
