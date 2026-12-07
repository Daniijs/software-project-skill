# F10 — Continuous integration and delivery

Goal: every change checked automatically before it merges, a deployment plan without secrets, and evidence of what actually ran.

## 1. CI workflow

Generate a workflow for the stack (GitHub Actions by default, see [the CI template](../assets/ci-workflow.yml)) with these steps: check out; install exact dependencies (lock file); audit dependencies; build; run tests with coverage and fail below the agreed threshold; store the coverage report; write a summary. For an unknown stack, write the generic steps and ask for each command.

Run it on pushes to the main and integration branches and on pull requests to them, and make it a required check in the ruleset (F7). When a job is renamed, warn that the ruleset still requires the old name.

**Security gates:** static security analysis; detection of committed secrets, failing with the file name and never printing the value; a dependency audit that fails on a high or critical vulnerability in production dependencies (with package and fixed version) and only warns for development-only tools.

## 2. Deployment plan

Name each environment (local, staging, production) and for each container: target platform, trigger, environment variables listed by name (never their values). State whether the team practises continuous delivery (a person approves each deployment) or continuous deployment (every merge deploys). Without budget, propose free tiers and record their limits. Use [the deployment template](../assets/deployment.md).

Deploy nothing until the developer confirms the deployment (rule 3 of the skill).

## 3. Hardening

Apply a checklist to each deployed container and verify it with a request where possible:

- security headers: content security policy, framing protection, content-type sniffing protection;
- an explicit allow list of origins for cross-origin requests;
- session cookies with secure flags and a cross-site request forgery defence when client and API live on different domains;
- database not reachable from the internet; an automatic public API of a hosted database disabled or restricted to what the application needs;
- least-privilege accounts for the application and the pipeline.

## 4. Data and credentials

Keep test and demo seeds apart from production: the test seed cannot run against production by default. Production accounts get credentials entered by a person at deployment time, never stored in the repository. Warn when a seed contains a placeholder password or hash that must not reach production.

## 5. Evidence

Record a successful run with its link, commit, date and number of tests. A workflow committed but never run is described as configured, with its execution pending. When a later run changes the figures, update every document that cites them so they agree.

## 6. Check each deployment and plan rollback

After each deployment run a smoke test that performs one representative operation end to end (sign in and create a booking), not only a health check. If the health check answers but the operation fails, the deployment failed. The rollback plan states its limits: after a schema change or new data, say from which point a rollback needs a data restore.

## 7. Files

Default: `.github/workflows/ci.yml`, `docs/delivery/deployment.md`, `docs/delivery/pipeline-evidence.md`.

## Quality checks

- CI runs on pull requests and is required before merging.
- Secrets never appear in the workflow, the plan or the logs.
- Pipeline and deployment results are recorded only when observed.

Then run the F10 checkpoint in [security.md](security.md).
