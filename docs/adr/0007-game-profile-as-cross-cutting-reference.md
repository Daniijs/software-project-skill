# ADR-0007 — Adapt the phases to video games with one cross-cutting reference

| Field | Value |
| --- | --- |
| Status | Accepted 2026-12-12 (Sprint 3 pull request #175 merged) |
| Date | 2026-12-12 |
| Decider | Product owner |
| Affected requirements | FR-135 to FR-144, IR-33, IR-34, BR-36, BR-37, BR-38, NFR-04, NFR-21, NFR-22; US-141 to US-150 |
| Builds on | [ADR-0001](0001-phase-package-with-progressive-loading.md) (orchestrator plus one reference per phase) and [ADR-0005](0005-security-checkpoint-in-every-phase.md) (a cross-cutting file read with each phase) |

## Context

The product owner asked how the skill handles the creation and design of video games. A review of release 2.1.0 found no game-specific content: the twelve phases manage a game project well (charter, backlog, sprints, repository, review), but several phases assume a conventional application:

- F1 analyses a real problem; a game starts from a concept, pillars and a core loop.
- F3 states performance as request latency; a game needs a frame time budget per platform, memory, loading time and input latency.
- F4 maps screens and tests usability; a game also needs controls, feedback, camera and playtests that measure fun and frustration.
- F5 derives a class model from story nouns; in a game the engine sets most of the structure, and the engine choice is the first decision.
- F7 ignores binary assets; a game needs Git LFS, file locking and a licence register for third-party assets.
- F9 and F10 assume load scripts and hosted CI runners; a game needs profiling captures, playtests and builds on a machine with the engine.

Projects that are not games must not pay for this in context (NFR-04, NFR-21).

## Alternatives

1. **A separate skill, "game-project".**
   - Each skill stays focused.
   - The global rules (confirmation, content as data, secrets, evidence) and the twelve phases would be duplicated, and two skills with similar descriptions make activation ambiguous (NFR-05).
2. **Game paragraphs inside each phase reference.**
   - Everything about a phase stays in one file.
   - Every project, game or not, loads the game text of the running phase, and each of the twelve references grows.
3. **One cross-cutting reference, `references/games.md`, with one section per phase.** The charter records the product type. When it is a video game, or the idea is one, each phase reads its section after its own reference, as every phase already reads its row of `security.md`.
   - Projects that are not games load nothing new; a game phase loads one short section more.
   - One more file must stay consistent with the twelve phase references.

## Decision

Option 3. The package gains `references/games.md` and the template `assets/game-concept.md`. `SKILL.md` gets one loading instruction and a description that mentions video games. `f00-start.md` and the charter template record the product type. The usability template gains a playtest variant. The identifier list adds design pillars (P-01).

Engine-specific steps, such as editor menus, build commands and plugin names, stay out of the package. They come from the engine's documentation or from an engine skill or connector the host offers, so the skill does not age with each engine release.

## Consequences

Positive:

- A game project gets a game concept, playable acceptance criteria with tuning values marked proposed, frame-time budgets, controls and playtests, an engine ADR, a repository ready for binary assets, profiling evidence and engine builds in CI (US-141 to US-150).
- The global rules, phases and records stay the same for every project.

Negative:

- The package grows from 43 to 45 files.
- The behaviour is unverified until trials with a game idea run on each host (US-150). Until then the new stories stay "Not yet verified" and no release includes them as verified.
- No new trust boundary or data store is added: the new files are text read by the host, like the other references. The threat model does not change.

## Reconsider when

- Trials show that hosts skip the games section or mix it into projects that are not games.
- Another product type (embedded firmware, data pipelines) needs the same treatment; then a general "product profile" mechanism may replace this single profile.
