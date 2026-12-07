# F6 — Sprint planning

Goal: a plan per sprint with a goal, the selected stories broken into tasks, the rules for done, and the work exported where the team tracks it.

For Kanban or sequential projects recorded in the charter, adapt: Kanban gets work-in-progress limits and a board instead of sprints; a sequential project gets milestones instead of sprints.

## 1. Sprint plan

For each sprint write the Sprint Goal (one sentence of value), the selected stories in order, the capacity assumption and the risks. Use [the sprint template](../assets/sprint.md).

- A new team has no velocity: say so, plan by judgement and measure after the first sprint. Never invent a velocity.
- A project without deadlines ends each sprint when its goal is met; do not invent dates.
- Before selecting a story, check its dependencies are done or selected first.

## 2. Definition of Done

Propose these items and ask which apply: code reviewed; tests passing; coverage target met; acceptance criteria passed; tested in a staging environment; documentation updated; accepted by the product owner. A removed item keeps its reason ("no staging environment: tested locally"). A story missing any item is not done, and the skill names the missing item. Use [the DoD template](../assets/definition-of-done.md).

**Definition of Ready** is optional. If the team adopts it (role, criteria, estimate, dependencies resolved, questions answered), report stories that fail it before selection. If the product owner selects one anyway, record the risk and the missing items. If the team declines it, skip readiness checks.

## 3. Events

Propose planning, daily, review and retrospective with durations proportional to the sprint (for two weeks: planning up to 4 h, daily 15 min, review up to 2 h, retrospective up to 1.5 h) and their purpose. A solo developer replaces the daily with a progress note per session, and review and retrospective become labelled solo reflections. An event that did not take place is recorded as not held, never with invented minutes.

## 4. Tasks

Break each selected story into tasks (design, code, a test per criterion, documentation), each with an ID such as `US-04-T1` linked to its story. A task written as a user story is moved under the story it serves.

## 5. Board

Propose states with the condition to enter each one: Backlog, To do, In progress, In review (pull request open), Done (Definition of Done met), Blocked (with the reason). If the team already uses a tracker, map these states to its columns instead of replacing them. A story whose acceptance tests do not pass never enters Done.

## 6. Export

**CSV, always.** One row per story and task: ID, title, type, epic, priority, estimate, sprint, state, dependencies, criteria checklist. With a terminal run `python -I <skill-folder>/scripts/export_csv.py <project> <output.csv>`; it quotes commas and quotes and neutralizes values that a spreadsheet would run as formulas. Without one, write the CSV by hand with the same columns and quoting. If the user names a tracker, give its import steps without making it mandatory.

**GitHub, optional.** Only with an authenticated GitHub CLI and after the developer confirms the exact list (rule 3 of the skill):
- one issue per story with its card and criteria checklist, labels for priority, type and sprint, and a milestone per sprint; existing issues are updated or skipped, never duplicated;
- a Projects board with the agreed states and the priority, estimate and sprint fields, containing every story issue.

List each created link afterwards. Without confirmation, create nothing. A missing permission (such as the project scope) is reported with the command to grant it, and nothing is created. On a host without a terminal, give manual steps with the same fields.

## 7. Security

Run the F6 checkpoint in [security.md](security.md): security tasks from the threat model and the baseline get stories or tasks in the sprint where their feature is built, not a later "security sprint".

## 8. Files

Default: `docs/planning/sprint-NN.md`, `docs/planning/definition-of-done.md`, `docs/planning/backlog.csv`. Record the board link, if any, in the charter.

## Quality checks

- Each sprint has a goal and stories whose dependencies are met.
- No invented velocity or dates.
- The Definition of Done is explicit and removed items have a reason.
- The CSV exists; GitHub items were created only after confirmation.
