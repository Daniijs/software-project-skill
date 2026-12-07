# Requirements

<!-- F3. Split into functional.md, information.md, business-rules.md and non-functional.md, or keep one file. -->

## Functional requirements

| ID | Actor | Input or trigger | Observable output | Error behaviour | Stories |
| --- | --- | --- | --- | --- | --- |
| FR-01 | <role> | <input> | <output> | <what happens on error> | US-NN |

## Information requirements

### IR-01 — <Entity>

- Meaning: <what it represents>
- Identity: <what makes it unique>
- Attributes: <name — format — mandatory or optional>
- Relationships: <entity — multiplicity>
- Restrictions: <data rules>
- Retention: <period, or "decision for the product owner" for personal data>
- Stories: US-NN

## Business rules

| ID | Rule | Source | Owner | Acceptance criteria | Verification |
| --- | --- | --- | --- | --- | --- |
| BR-01 | <condition, limit or invariant> | minutes NN / assumption A-NN | <person> | AC-NN-NN or "missing" | <method> |

## Non-functional requirements

| ID | Characteristic | Operation | Conditions | Threshold | Measurement | State |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-01 | performance efficiency | <operation> | <workload, data size, environment> | <p95 below …> | <method> | proposed / confirmed |

### Security baseline

| Item | NFR or "not applicable — reason" | Risk if removed |
| --- | --- | --- |
| Authentication | | |
| Authorization per role | | |
| Input validation and size limits | | |
| Request rate limits | | |
| Revocable sessions | | |
| Errors without internal details | | |
| Security logging | | |
