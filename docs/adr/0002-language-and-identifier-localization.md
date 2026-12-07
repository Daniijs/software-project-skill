# ADR-0002 — Write the package in English and the project records in the developer's language

| Field | Value |
| --- | --- |
| Status | Proposed. Becomes accepted when the product owner merges the Sprint 1 pull request |
| Date | 2026-12-07 |
| Decider | Product owner |
| Affected requirements | NFR-08, NFR-17, NFR-05; BR-07, BR-08; US-08, US-122, US-123 |

## Context

[Interview 01](../requirements/interview-01.md), answer 1, decided that the repository and the skill are in English, so that anyone can use the skill. Generated projects must still follow the developer's language (US-08). A Spanish-speaking team numbers its stories and functional requirements with the prefixes "HU" and "RF", not "US" and "FR". The traceability script (US-123) must understand both schemes, and an existing project may already use its own.

Translating the package itself is Won't in v2.0.0 (see the [backlog](../requirements/backlog.md)).

## Alternatives

1. **Everything in English.** Package and generated records in English, whatever the conversation language.
   - One vocabulary for the script.
   - Breaks US-08 and NFR-08: a Spanish team gets records it must translate.
2. **One package per language.** An English and a Spanish edition. v1.1.0 tried this.
   - Natural wording in each language.
   - Two packages to keep in step. Already rejected once: v1.2.0 consolidated into one English edition.
3. **English package, localized records.** The instructions stay in English. Every generated record follows the conversation language, including the identifier prefixes. An existing scheme in the project wins. The identifiers reference holds the prefix table, and the script reads the same table.
   - One package.
   - The model must translate terms consistently.

## Decision

Option 3. Prefix table, kept in `references/identifiers.md` and mirrored as data in the traceability script:

| Record | English | Spanish |
| --- | --- | --- |
| User story | US | HU |
| Acceptance criterion | AC | PA |
| Functional requirement | FR | RF |
| Information requirement | IR | RI |
| Business rule | BR | RN |
| Non-functional requirement | NFR | RNF |
| Epic | E | E |

Rules:

- The language is the language of the conversation when the project starts. It is recorded in the charter, so later sessions keep it even if the developer switches language.
- A project with an existing scheme keeps it (BR-08, NFR-17). The skill records the mapping in the charter.
- IDs are never reused or renumbered (BR-07).
- The activation description has trigger phrases in English and Spanish (US-122, NFR-05).

## Rationale

It meets NFR-08 without a second package. Recording the language in the charter removes the ambiguity of a session held in another language. A single prefix table shared by the instructions and the script keeps both in agreement (US-123, AC-123-03).

## Consequences

Positive:

- One package to maintain.
- Spanish projects read naturally.
- The script handles both schemes.

Negative:

- Languages other than English and Spanish get records in their language, but prefixes fall back to English unless the developer defines a scheme. This is stated in the identifiers reference.
- Trials must cover both languages, which doubles the activation trial set (NFR-05).

## Reconsider when

- Trials show that English instructions reduce the quality of Spanish records. This is the same condition as the Won't item for translating the package.
- Users ask for a third language with its own prefixes.
