# E11 — Continuous integration and delivery (phase F10)

Epic goal: every change is built and tested automatically, broken changes cannot be merged, and deliveries are repeatable and checked.

## US-99 — Generate the CI workflow for the project's stack

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — automatic feedback on every change | 3 SP — templates for common stacks | US-83, US-95 | F10 |

**As a** developer, **I want** a CI workflow for my stack that checks out the code, installs exact dependencies, audits them, builds, runs the tests with coverage and the agreed threshold, stores the coverage report and writes a summary, **so that** every change gets the same automatic checks.

```gherkin
Scenario: AC-99-01 Node.js project
  Given a Node.js project with a test script
  When the skill generates the workflow
  Then it contains install, audit, build, test with coverage, report upload and summary steps

Scenario: AC-99-02 Python project
  Given a Python project
  When the skill generates the workflow
  Then it uses the Python equivalents for each step

Scenario: AC-99-03 Unknown stack
  Given a stack without a template
  When the workflow is requested
  Then the skill writes the generic steps and asks for the commands of each one
```

## US-100 — Run CI on the right events and require it before merging

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — broken code cannot be merged | 1 SP — triggers and required check | US-73, US-99 | F10 |

**As a** developer, **I want** the workflow to run on pushes to the main and integration branches and on pull requests to them, and to be a required check in the ruleset, **so that** a failing change cannot be merged.

```gherkin
Scenario: AC-100-01 Pull request checked
  Given a pull request to the integration branch
  When it is opened
  Then the workflow runs and its result appears on the pull request

Scenario: AC-100-02 Failing check
  Given the workflow fails
  When someone tries to merge
  Then the ruleset blocks the merge

Scenario: AC-100-03 Required check name
  Given the workflow job is renamed
  When the ruleset still requires the old name
  Then the skill warns that the ruleset must be updated
```

## US-101 — Plan the deployment environments

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — repeatable delivery | 2 SP — environments and delivery modes | US-48 | F10 |

**As a** developer, **I want** a deployment plan naming each environment (local, staging, production), how each container is deployed there, its configuration without secrets, and whether we practise continuous delivery or continuous deployment, **so that** releases are repeatable.

```gherkin
Scenario: AC-101-01 Plan written
  Given a web client, an API and a database
  When the plan is written
  Then each container has a target platform, a trigger and its environment variables listed by name

Scenario: AC-101-02 Free hosting constraint
  Given the project has no budget
  When platforms are proposed
  Then the skill proposes free tiers and records their limits

Scenario: AC-101-03 Deployment needs authorization
  Given the plan is ready
  When the developer has not confirmed a deployment
  Then the skill deploys nothing
```

## US-102 — Record evidence of a green pipeline run

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — configured is not the same as working | 1 SP — evidence rule | US-100 | F10 |

**As a** reviewer, **I want** the link or screenshot of a successful run, with commit, date and number of tests, recorded in the project documents, **so that** the pipeline is proven to work and not only configured.

```gherkin
Scenario: AC-102-01 Run observed
  Given the workflow ran successfully on the main branch
  When the evidence is recorded
  Then the record has run link, commit, date and test count

Scenario: AC-102-02 Run not observed
  Given the workflow was committed but never ran
  When the documentation is written
  Then the pipeline is described as configured and its execution as pending

Scenario: AC-102-03 Figures updated
  Given a later run has more tests
  When the documents are updated
  Then every place that cites the test count shows the same value
```

## US-103 — Check each deployment and plan rollback

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — a healthy endpoint is not a working product | 2 SP — smoke test and rollback limits | US-101 | F10 |

**As a** developer, **I want** a smoke test of one real operation after each deployment and a rollback plan stating its limits after new data is written, **so that** a broken deployment is detected and reversible.

```gherkin
Scenario: AC-103-01 Smoke test after deploy
  Given a new version is deployed to staging
  When the smoke test runs
  Then it performs a representative operation end to end and records the result

Scenario: AC-103-02 Health check only
  Given the health endpoint answers but login fails
  When the deployment is checked
  Then the skill reports the deployment as failed

Scenario: AC-103-03 Database migration
  Given a release with a schema change
  When the rollback plan is written
  Then it states from which point a rollback needs a data restore
```
