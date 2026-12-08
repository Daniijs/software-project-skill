# F9 — Verification and validation

Goal: evidence that the product is built right (verification) and is the right product (validation), with every acceptance criterion covered and every result traceable to a version.

Rule 6 of the skill applies throughout: a test written but not run is "planned"; a result is recorded only when observed, with version and date.

## 1. Test plan

Describe the test pyramid and, for each level, scope, tool for the stack, environment and owner: static review, unit, integration, acceptance, system, performance, security, usability, and recovery and installation when the product needs them. A level that does not apply is marked not applicable with the reason. State the exit criteria and separate verification checks from validation checks. Use [the test plan template](../assets/test-plan.md).

## 2. Unit tests

- Arrange-Act-Assert, with the three parts visible.
- FIRST: fast, independent (each test prepares its own data), repeatable, self-validating, written with the code. A unit test that calls the network goes behind a double or becomes an integration test.
- **Names:** `test_[function]_[scenario]_[expected result]_[criterion]`, for example `test_book_full_court_rejected_AC0702`. Frameworks with descriptive strings keep the same parts and the criterion ID. A test of an internal helper has no criterion ID and is not acceptance evidence.
- **Doubles:** name the type (stub returns data, mock checks calls, fake is a working simplified version). Doubles do not prove the real integration works, so add an integration or contract test against a realistic substitute. Warn when every collaborator is mocked: the test checks the implementation, not the behaviour.

## 3. Test case design

**Black box.** From business rules and data restrictions derive valid and invalid partitions with a representative value each, and boundary values. For "age between 16 and 99": partitions below, inside and above; boundaries 15, 16, 17, 98, 99, 100. For rules that combine inputs, use a decision table instead of every combination. Present cases as a table with expected results.

**White box.** For critical functions compute the cyclomatic complexity (decisions + 1) and design one case per independent path with inputs and expected result. Above 10, suggest refactoring before writing more tests.

**Static inspection.** On request, report each item as passed, failed or not applicable: data defects (value used before assignment), control defects (loop without a guaranteed exit), input and output, interfaces, resource handling. Each failure cites its line.

## 4. Integration, acceptance and system tests

- **Integration:** cross the real interfaces between containers and modules, with a real database engine started for the test and controlled substitutes for external services returning success, error and timeout. State the strategy (bottom-up, top-down, sandwich or big bang) and its stubs or drivers.
- **Acceptance:** every acceptance criterion is cited by at least one automated or manual test. A criterion without a test is reported and keeps its story out of Done. Manual cases use [the manual case template](../assets/manual-test-case.md): ID, criterion, preconditions, steps, data, expected, actual, evidence, version, status. A case nobody ran shows "planned".
- **System:** one end-to-end journey per role, from sign-in to the main task, in a staging environment, checking visible results and stored effects. After a fix, the affected journey runs again before the release.
- **Recovery and installation**, when needed: restart after a failure keeps confirmed data intact; a clean install following the documentation is recorded with its environment.

## 5. Performance

Write the load script from the performance requirements: workload, percentile latency, throughput and error-rate thresholds, and the test type (load, stress, spike, endurance, scalability). The script fails when a threshold is missed. Record environment, version, measured percentiles and pass or fail. A test against production needs a warning about the impact and explicit confirmation.

## 6. Security

- **Test cases** from the OWASP Top 10 list that fits the product (web, API or applications using language models), written as automated tests against the developer's own code: one user cannot read or change another's data; hostile input is rejected or stored inertly; for language model features, prompt injection and sensitive data disclosure.
- **Dependency audit** with the stack's command. Record high and critical findings with package, version and fix. Without a fix: risk, mitigation and review date. Development-only findings are reported apart from production ones.
- **Scan** only the developer's own local or staging environment; refuse to scan systems they do not own. Record findings by severity; a repeated scan marks fixed ones resolved with the version.
- **Audit before each major release:** reuse the threat model, security tests, dependency audit and scan. Each finding F-nn has category, severity, status and evidence. A fixed finding links a regression test that failed before the fix and passes after. An open high or critical finding blocks the release unless the product owner records an explicit risk acceptance. Use [the findings template](../assets/security-findings.md).

## 7. Coverage

Propose 80% of lines unless a client or organisation sets a minimum; CI fails below the agreed minimum and the plan keeps the goal. Explain that coverage does not prove correctness. Report per module and list the untested files of low-coverage modules.

## 8. Functional verification matrix

One row per acceptance criterion: tests, screen or entry point, latest result with version and date. A result older than the last change to its feature is marked outdated. Summarize the counts: passed, failed, blocked, planned. Update the tests column of the traceability matrix; `scripts/check_traceability.py` reports criteria without tests.

## 9. Defects

Each failing test becomes a defect DEF-nn with steps, expected and actual result. Add a test that fails before the fix, apply the fix, see it pass, and run the related regression tests again.

## 10. Files

Default: `docs/testing/test-plan.md`, `docs/testing/verification-matrix.md`, `docs/testing/defects.md`, `docs/testing/manual-cases.md`, `docs/security/findings.md`, and test code in the repository.

## Quality checks

- Every acceptance criterion is cited by a test; nothing is "passed" without an observed run.
- Performance and security results record environment and version.
- No open high or critical finding without a recorded acceptance.

Then run the F9 checkpoint in [security.md](security.md).
