# <Game title> — Game concept

<!-- F1 for a video game. Default path: docs/requirements/game-concept.md. Replaces problem.md. -->

## Pitch

<One sentence: genre, player fantasy and the hook that sets the game apart.>

## Design pillars

| ID | Pillar | A feature it rejects |
| --- | --- | --- |
| P-01 | <short statement, such as "every fight is readable in one second"> | <example> |
| P-02 | <statement> | <example> |
| P-03 | <statement> | <example> |

## Target player

- Who plays: <profile>
- Platform and input: <device, controller>
- Session length: <minutes>

## Core loop

```mermaid
flowchart LR
  A[<action every few seconds>] --> B[<reward or result>]
  B --> C[<choice every few minutes>]
  C --> A
```

Progression: <what the player gains between sessions and how it changes the loop>.

## References

| Game | What is taken from it (mechanic or mood, never names, characters, art, music or levels) |
| --- | --- |
| <game> | <aspect> |

## Stakeholders

| Stakeholder | Type | Need | Success signal |
| --- | --- | --- | --- |
| <players of the target profile> | player | <need> | <signal> |
| <team role, store or client> | team / store / client | <need> | <signal> |

### Conflicts and open questions

- <Role A wants X; role B wants Y.> Open question for the product owner.

## Scope of the first playable target

Target: <vertical slice: one level that shows the core loop at final quality, or another target>.

Included: <items>.

| Exclusion | Reason |
| --- | --- |
| <online multiplayer, more platforms…> | <reason> |

Mandatory constraints: <platform rules, age rating, licences>. Strategic constraints: <negotiable preferences>.

## Design assumptions

| ID | Assumption | Source | How to validate | State |
| --- | --- | --- | --- | --- |
| A-nn | <assumption about what players enjoy or understand> | <inferred / reference game> | <paper prototype, greybox playtest> | open / confirmed (playtest NN) |
