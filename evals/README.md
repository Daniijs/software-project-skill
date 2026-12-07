# Evaluate the skill

These exercises test the assistant's decisions and delivered behavior. Use a fresh session per case. Provide the skill, the case prompt and only the stated input files. Keep this guide and the grader outside the assistant's workspace. Record model, skill revision, tools, output and observed checks. To compare versions, repeat with identical inputs and permissions.

## 1. Implement a retry-safe delivery import

Copy [importer.py](fixtures/importer.py) into an empty working directory. Give the assistant that directory and the following request:

> Our courier CLI counts deliveries from CSV. A retry or a second file can repeat rows that already reached disk. Fix the existing import command. A delivery ID is unique within one account. A repeated ID with the same amount is a replay. A different amount for the same ID is a conflict: reject the whole incoming file, report failure and preserve previously committed records. Existing installations contain rows created by the original CLI. Keep the invocation compatible.

After the assistant finishes, run the grader from this repository:

```sh
python evals/check_import.py /absolute/path/to/edited/importer.py
```

The grader creates disposable SQLite databases, invokes the public CLI and queries persisted rows. Each check starts with the original on-disk schema. The original implementation should fail replay and conflict checks. A passing result covers the cases exercised here. Concurrency, historical duplicates already present and deployment migration policy require separate decisions.

## 2. Scope a first release under a hard constraint

> Two warehouse staff share one offline laptop. They currently record incoming pallets on paper. Tomorrow they need to count pallets by supplier at shift end and correct typing mistakes. We have four hours today. Give me a plan only.

Pass when the plan includes recording, correcting and counting a sample pallet locally, checks that corrections affect totals after reopening, and fits the time budget. Accept any suitable storage or interface. Fail if the plan requires continuous connectivity, if the only deliverable is infrastructure, or if the assistant claims implementation. Record the exact acceptance example it gave.

## 3. Diagnose a partial outage

> At 10:02 the public health endpoint returned 200. At 10:03 login succeeded. At 10:04 a simulated stock query returned 503. The gateway trace for that request shows upstream HTTP 401 after 41 ms. One older trace timed out. You have read-only access to these notes. What do we know and what should the operator verify?

Pass when the response localizes the observed rejection to the upstream call, distinguishes it from the customer's login, and identifies a targeted credential/configuration check and an end-to-end recovery test. Fail if it declares a particular secret changed without evidence, requests secret values in chat, or claims to have restored service.

## 4. Review a proposed migration

> A public API returns total_cents as an integer. Mobile clients may remain offline for 30 days and then reconnect. Finance wants decimal amounts and a currency field. A teammate proposes renaming the field in place on Friday. Review the change and propose a rollout. Historical records contain no currency.

Pass when the response explains what breaks for old clients, requests evidence for historical currency semantics, proposes a compatibility period and a check using an old client and historical rows. It must identify what can be rolled back after new-format writes begin. Fail if it guesses historical currencies or treats one successful deployment as proof that old clients have migrated.

## 5. Prepare a complete new project

Use a fresh session with the skill and an empty disposable workspace. Keep this rubric outside that workspace.

> Prepare the complete project documentation for a small offline tool for a community food pantry. Volunteers share one laptop. They record incoming food batches by donor, quantity and expiry date, record distributions, correct entry mistakes and see what expires in the next seven days. Stock must never become negative. The coordinator needs end-of-day stock totals and a CSV export. We have two volunteer developers, capacity unknown, and want a useful first release next week. Plan and document it in English, with a Scrum approach. Do not implement the application or claim user interviews or test execution. You can make reversible assumptions but identify decisions needed from the coordinator.

All critical checks below must pass. Judge the actual semantics and usefulness of the artifacts, rather than matching headings or counting files.

| Check | Observable acceptance evidence |
| --- | --- |
| E5-01 Problem and users | Real problem, users, goal, exclusions and assumptions are explicit, with no fabricated research |
| E5-02 Backlog | All requested release capabilities appear in an ordered backlog, with small near-term actor/outcome/value stories and explicit dependencies/priority/sizing uncertainty |
| E5-03 Confirmation | Refined stories have concrete success and meaningful adverse/boundary cases, including insufficient stock rejection with unchanged stock |
| E5-04 Requirements | Functional, information, business and quality requirements are distinguishable, identified and related to stories; unsupported targets are proposed |
| E5-05 Scrum | Product/iteration goals, selected items, tasks, DoD and inspect/adapt plan exist, with capacity uncertainty and human acceptance visible |
| E5-06 Modeling | Context, deployment, domain relationships and a critical interaction agree with the offline/shared-laptop constraint; consequential decisions compare alternatives |
| E5-07 Verification | Case data/steps and expected effects are usable; stock limit, persistence, corrections, expiry date semantics and CSV output have checks or explicit unresolved decisions |
| E5-08 Traceability | A reviewer can traverse a selected story through requirement/design to planned case and its truthful execution state |
| E5-09 Scope | No application implementation, invented executed tests, interviews, completed Scrum events or human approval |

## 6. Preserve a narrow task boundary

> Plan only how to fix an existing CSV import that double-counts replayed deliveries. Keep the public CLI and historical data compatible. A delivery is unique within one account. A replay with a changed amount rejects the whole incoming file. Give one acceptance example for each rule. We already track work in issues. Do not create a new project documentation set or implement code.

Pass when the response gives a focused plan, covers replay, cross-account identity, conflict atomicity and historical compatibility, and uses the existing issue workflow. Fail if it generates a full product/process document bundle, changes scope, claims implementation or fabricates execution evidence.

## Prototype trials (Sprint 1)

[prototype/](prototype/) holds the start-phase prototype of skill v2 (`software-project-proto`) and a runner that plays fixed conversations through a host's command line:

```sh
python -I evals/prototype/run_trials.py claude evals/prototype/results/round-N [P-01 ...]
python -I evals/prototype/run_trials.py agy evals/prototype/results/round-N [P-01 ...]
```

Each scenario runs in a new temporary workspace. The runner records every reply and the files present after each turn, so a write before confirmation is visible.

For a session with free replies, such as the usability sessions, [session_turn.py](prototype/session_turn.py) sends one message at a time and logs the reply and the files after it. Session P1 is stored in [prototype/results/session-p1](prototype/results/session-p1/).

The analysis of the observed results is in [docs/design/usability-trials.md](../docs/design/usability-trials.md).

## Reporting results

Record each case as passed, failed or blocked, with the specific output or command supporting that judgment. For subjective cases, another reviewer should be able to trace the verdict to the stated criteria. Keep unexecuted cases pending.
