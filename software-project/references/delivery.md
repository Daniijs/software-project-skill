# Verification, implementation and delivery

## Define correctness before trusting generated work

Validation asks whether the proposed product serves the actual need. Verification checks whether the implementation meets its specification. Use requirement reviews, prototypes, static inspection and dynamic tests according to the uncertainty. A passing build alone establishes neither stakeholder acceptance nor end-to-end correctness.

Derive cases from story acceptance examples and business rules. For every selected story, provide traceable case IDs, requirement IDs, test level, preconditions, representative input, action, expected output/state and execution method. Record actual outcome, version, environment, evidence and defect reference when executed. Use planned, passed, failed or blocked states. For manual checks include repeatable steps, actual result and relevant screenshots or logs. Leave unexecuted cases planned.

## Choose meaningful levels and techniques

| Risk | Relevant verification |
| --- | --- |
| Calculation, validation or boundary | Black-box equivalence classes and just-below/at/above boundary cases derived from rules |
| Branches or error paths in implementation | White-box inspection and branch/path tests targeting reachable decisions |
| Local logic | Fast, independent, repeatable unit tests with clear Arrange/Act/Assert and an expected result from the contract |
| Dependency mismatch | Integration tests crossing the actual interface, using realistic database/schema and controlled external substitutes |
| Complete user workflow | System/E2E checks from the normal UI, CLI or API entry point to observable and persisted effects |
| Fitness for user need | Acceptance examples and representative-user validation with honestly recorded participation |
| Access or isolation | Authorized and unauthorized operations using synthetic records, including cross-account rejection |
| Retries and partial failure | Duplicate requests, interrupted operations and relevant concurrent interleavings, checking persisted state |
| Capacity or latency | Agreed operation, workload, duration, environment and thresholds; measure load, stress or endurance as needed |

Black-box and white-box are test-design perspectives that can apply across levels. Mocks help isolate logic but do not establish that the real provider integration works. Choose levels according to concrete risks. Document why a relevant high-risk area remains untested. Coverage helps identify gaps and requires a defined metric and scope. Agree its target from the project obligations and risk. A percentage alone cannot establish correctness.

## Implement the increment

Identify existing consumers and historical states. Preserve existing behavior except where requirements change it. Work through normal entry points, reuse existing representations and logic, and keep transactions, retries and concurrent operations consistent. Favor descriptive names, cohesive functions, clear errors and comments explaining consequential decisions. Remove dead code introduced by the change.

Use the existing branch and review strategy. Link the change to stories and acceptance cases. Run the relevant build, static checks and tests. When a case fails, record the defect, diagnose the cause, correct it and repeat the original case plus affected regression checks. Generated tests need an oracle grounded in agreed behavior, because they may reproduce the implementation's mistaken assumption.

## CI and release

When CI is in scope, use reproducible dependencies, build/static checks and appropriate automated tests on the team's push/PR events. Keep results associated with the revision. Separate continuous integration, delivery readiness and actual deployment. A configured workflow has a pending execution state until a run is observed.

For delivery, record configuration without secrets, execution instructions, required external services, migrations, backup/recovery steps and authorization. Verify a representative end-to-end operation in the target environment when available. Specify rollback limits after new data writes. A healthy endpoint can coexist with a broken integration.

For incidents, collect a failing request and compare the point of failure with the last known working path. Distinguish customer authentication from upstream service authentication. Check only the configuration or provider evidence that discriminates the hypotheses. Verify the original workflow after recovery. Keep credentials out of evidence.

## Review evidence and improve

Maintain story -> requirement -> design -> code/change -> case -> observed result links. Report passed, failed, blocked and pending work accurately. Inspect the increment against its Definition of Done and update the backlog with findings. Record a concrete retrospective improvement and its next verification point. Human acceptance and independent review remain pending until actually supplied.
