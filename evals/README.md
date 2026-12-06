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

## Reporting

Record each case as passed, failed or blocked, with the specific output or command supporting that judgment. For subjective cases, another reviewer should be able to trace the verdict to the stated criteria. Keep unexecuted cases pending.
