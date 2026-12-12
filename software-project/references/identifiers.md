# Identifiers

## Prefixes by language

The language is the language of the conversation when the project starts. It is recorded in the charter, so later sessions keep it even if the developer switches language. The developer can ask for another language; new records then use its prefixes.

| Record | English | Spanish | Format |
| --- | --- | --- | --- |
| Epic | E | E | E01 |
| User story | US | HU | US-01 |
| Acceptance criterion | AC | PA | AC-01-01 (story number, then criterion number) |
| Functional requirement | FR | RF | FR-01 |
| Information requirement | IR | RI | IR-01 |
| Business rule | BR | RN | BR-01 |
| Non-functional requirement | NFR | RNF | NFR-01 |

Other records use the same prefix in every language: assumption A-01, architecture decision ADR-0001, screen SCR-01, threat T-01, security finding F-01, usability finding H-01 (heuristic) or O-01 (observed), design pillar P-01 (video games), task `<story>-T1` such as US-04-T1, defect DEF-01, spike SP-01.

Gherkin keywords follow the language:

| English | Spanish |
| --- | --- |
| Feature | Característica |
| Scenario | Escenario |
| Given | Dado |
| When | Cuando |
| Then | Entonces |
| And | Y |
| But | Pero |

## Rules

- Numbers have at least two digits. Use three digits once a list passes 99.
- An identifier is never reused or renumbered. A deleted story, criterion or requirement keeps its number, marked removed with the reason.
- A project with its own scheme ("REQ-001") keeps it. New items continue its numbering ("REQ-0nn"). Record the mapping to these record types in the charter, so the traceability script can read it.
- One scheme per project. Never introduce a second one.
- Test names cite the criterion they verify, such as `test_ac_04_03_missing_story_reported` or a comment `# AC-04-03`.
