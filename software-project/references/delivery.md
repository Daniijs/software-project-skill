# Implementation, testing and operations

Reproduce the workflow with a representative example. Identify the riskiest acceptance criterion and choose a test that would fail if that behavior broke.

| Risk | Relevant check |
| --- | --- |
| Calculation or limit | Unit test just below, at and just above the boundary. |
| Mismatch between components | Integration test from the consumer to its dependency or contract. |
| Account permissions | Use synthetic data to check owner access and rejection of another account. |
| Retries and duplicates | Repeat a request and interleave two operations. Verify persisted state. |
| Confusing user experience | Walk through the actual interface, including errors and recovery. |
| Response time | Measure the workflow under the agreed load in the agreed environment. |

Run the build, static checks and tests appropriate to the existing stack. Interpret coverage alongside the scenarios exercised. Record the version, environment and observed outcome. Distinguish passed, failed, blocked and pending. After a fix, rerun the original case before declaring it passed.

For AI-assisted changes, verify decisions, dependencies, field names and compatibility against the actual project. A generated test can repeat the implementation's mistaken assumption. Check critical behavior against an example supplied by the user or an agreed contract.

In CI, run reproducible checks and keep the result associated with the commit. If deployment is in scope, identify environment configuration, migrations and a success signal. Verify a representative operation after deployment. A health endpoint can respond while the primary integration fails.

For example, when a provider query returns a generic error, distinguish user authentication from service authentication. Check the provider's status and the trace for that request. After correcting configuration, repeat the query with test data and verify the end-to-end result.
