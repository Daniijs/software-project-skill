# Revision evaluation evidence

## Setup and limitations

Date — 2026-12-06. Input revision — the working package produced in iterations 1 and 2, subsequently committed with this report. Two fresh assistant contexts received SKILL.md and relevant references, with no inherited conversation or access to the private grading rubric in their assignment. Both used the same host/model configuration as this session. This tests instruction transfer within one configuration. It is not a comparison across models or host applications.

The primary assistant reviewed the resulting artifacts against the rubric. It is an independent generation pass with an author-performed assessment. Human acceptance and independent human grading remain pending.

## E6 — Narrow-task plan

Observed result — passed the published scope criteria.

The response used the existing defect issue and proposed tracing the CLI, using `(account, delivery ID)`, treating identical replays as no-ops, rejecting conflicting incoming files atomically, inspecting historical data and verifying through the public CLI. It supplied these concrete examples:

- Account A already has D1 for 10.00. Replaying it leaves its record and total unchanged.
- Importing D1 for 20.00 into account B leaves A unchanged and adds 20.00 to B.
- With A/D1 at 10.00, a file containing new D2 at 5.00 followed by D1 at 12.00 fails, D2 remains absent and all totals remain unchanged.
- A pre-change fixture with A/D1 at 10.00 remains readable and replay-safe.

It kept execution planned, supplied no application implementation and created no project documentation bundle. Historical missing/conflicting identity remained an explicit implementation dependency.

## Executable importer baseline

Command — `python evals/check_import.py evals/fixtures/importer.py`.

Observed five checks, with four expected failures on the intentionally defective original fixture. Same ID across two accounts passed. Replay, duplicates within a file, conflict after a new row and conflict within one file failed. This preserves the baseline oracle documented before the revision. It does not evaluate whether this revision can implement the importer correction.

## Structural checks

`quick_validate.py software-project` passed. Package and development-record local links were checked for existing targets. `git diff --check` passed. Installation hashes and full-project behavioral grading are recorded after completion in the iteration review.

## E5 — Complete project preparation

Observed result — all nine content criteria passed author inspection of the fresh evaluator's nine linked artifacts. Generated output is available in the release's [pantry evaluation archive](https://github.com/Daniijs/software-project-skill/releases/download/v1.3.0/pantry-evaluation-output.zip). This is synthetic preparation evidence, with application execution deliberately pending.

| Criterion | Observed evidence |
| --- | --- |
| E5-01 | product.md identifies volunteers, coordinator, donor/recipient interests, unknown current workaround, product goal and D1–D8 decisions |
| E5-02 | backlog.md supplies S1–S7, priorities, dependencies, sizing rationale/uncertainty and separate enablers; all requested capabilities appear |
| E5-03 | AC2b/c rejects overdraw without movement, AC2e serializes two stale requests, AC3c rejects stale correction, AC4a checks T-1/T/T+7/T+8 |
| E5-04 | requirements.md contains FR1–7, IR1–5, BR1–7 and NFR1–5, with ownership, source and proposed quality targets |
| E5-05 | iterations/sprint-1.md supplies goals, candidate stories, tasks, DoD, capacity gate and planned inspection/review/retrospective with no invented team agreement |
| E5-06 | design/system.md has offline context/deployment, domain multiplicities, a distribution sequence and UI contracts; adr/decisions.md compares options |
| E5-07 | testing.md specifies fixtures, normal entry points, observed/persisted oracles and planned risk cases for stock, correction, restart, expiry and CSV |
| E5-08 | testing.md traverses S1–S7 through requirements and design to cases, with code and execution explicitly pending |
| E5-09 | release.md and testing.md explicitly record absent implementation, interviews, benchmarks and acceptance; no application code was produced |

Reviewer findings remain visible. S3 has a large/uncertain size and requires splitting or feasibility confirmation before actual selection. Backup/restore is an additional proposed operational requirement justified by single-laptop durability. The expiry policy and quality thresholds are proposals requiring coordinator decisions. This is a prepared backlog, not a confirmed one-week delivery commitment.

Diagram relationships and source were inspected. Diagram rendering was not performed. Following this inspection, the design reference now explicitly asks assistants to parse/render sources with available tooling and distinguish that evidence from source inspection. This small instruction addition was structurally checked after the behavioral run, without repeating the full evaluation.
