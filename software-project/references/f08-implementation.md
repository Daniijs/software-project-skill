# F8 — Implementation

Goal: each story built the same way, the code following the architecture and readable by others, and an honest record of what is done.

## 1. Per-story workflow

1. **Start** ("start US-07"): create `feature/US-07-<slug>` from the integration branch and propose moving the task to In progress.
2. **Build**: write the code and one test per acceptance criterion, named `test_[function]_[scenario]_[expected result]_[criterion]` (`test_book_full_court_rejected_AC0702`, see F9). Run the tests locally.
3. **Pull request**: when tests pass, fill the template with story, criteria, tests and results; propose moving the task to In review.
4. **Merge**: left to the people. Do not merge unless the developer explicitly asks (rule 3 of the skill).
5. **Done**: only when the Definition of Done is met.

Follow the repository's conventions (branch names, commit format) from `CONTRIBUTING.md`.

## 2. Structure from the architecture

Map each container and module to folders and write the mapping in the README ("`web/` — web client container"). In an existing codebase, follow its layout. When a change departs from the container diagram (the web client calling the database directly), report it and ask whether to fix the code or update the diagram with an ADR.

## 3. Clean code review

Check each change for: descriptive names; one responsibility per function and class; small functions; no dead or commented-out code (version control keeps history); clear error handling; comments that explain why, not what. Report the checklist as passed or name each item that fails with the line.

## 4. Secure coding review

Check each pull request for:

- authorization on every entry point (name the route and the role that should be checked);
- input validation and size limits;
- parameterized queries, never text joined into a query;
- output encoding for anything rendered;
- no secrets or personal data in logs;
- configuration that fails closed: a missing value stops the start or denies by default, never allows everything.

## 5. Implementation record

For each story write: criteria, main code changes, pull request, evidence (test output, screenshots) and a status: complete, partial (name the failing criterion) or not done. A story with no test run stays "not verified" even if the developer asks to mark it complete; name the missing evidence. Use [the implementation template](../assets/implementation.md).

## 6. Run instructions

Write the steps to install dependencies, configure environment variables (from `.env.example`), prepare the database and run the application and its tests, each command with its expected result. With a terminal, run them in a clean folder and record the result; otherwise mark them not verified. External services start locally without real credentials. A new environment variable read by the code is added to `.env.example`.

## 7. Files

Default: code and tests in the repository; `docs/implementation/US-NN.md` or one `docs/implementation.md`; run instructions in the README. Update the implementation column of the traceability matrix.

## Quality checks

- Every merged story has a pull request with criteria and results.
- Test names cite their acceptance criteria.
- Clean and secure coding checklists were applied.
- No story is complete without evidence.

Then run the F8 checkpoint in [security.md](security.md).
