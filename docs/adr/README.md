# Architecture decision records

Decisions about how skill v2 is built. Each record has context, at least two viable alternatives (BR-19), the decision, its rationale, positive and negative consequences, and the condition to reconsider it.

| ID | Decision | Status | Main requirements |
| --- | --- | --- | --- |
| [ADR-0001](0001-phase-package-with-progressive-loading.md) | Orchestrator plus one reference per phase (architectural style) | Accepted | NFR-04, NFR-14 |
| [ADR-0002](0002-language-and-identifier-localization.md) | Package in English, project records in the developer's language | Accepted | NFR-08, BR-08 |
| [ADR-0003](0003-standard-library-python-scripts.md) | Helper scripts in Python with the standard library only | Accepted | NFR-02, NFR-16 |
| [ADR-0004](0004-tracker-neutral-task-tracking.md) | CSV always, GitHub optional for task tracking | Accepted | NFR-11, BR-02 |
| [ADR-0005](0005-security-checkpoint-in-every-phase.md) | Security in every phase, global safety rules in the orchestrator | Accepted | NFR-09, NFR-10, BR-25, BR-30 |
| [ADR-0006](0006-status-record-as-resume-point.md) | Phase status in the charter, checked at every start | Accepted | NFR-12 |
| [ADR-0007](0007-game-profile-as-cross-cutting-reference.md) | Video games adapted through one cross-cutting reference | Accepted | NFR-21, BR-36 |

ADR-0001 to ADR-0006 were accepted on 2026-12-07 (#146). ADR-0007 was accepted on 2026-12-12 (#175). A new decision starts as "Proposed" and becomes "Accepted" when the pull request that carries it is merged. A replaced decision keeps its file, is marked "Superseded by ADR-NNNN", and the new record links back to it.

The decision record of v1.3.0 is [in the v1.3.0 tag](https://github.com/Daniijs/software-project-skill/blob/v1.3.0/docs/development/adr-001-workflow-and-package.md). ADR-0001 supersedes it in part.

No pattern or framework is adopted beyond these decisions (US-55): the package is text and two small scripts.
