# F2 — Product backlog and user stories

Goal: an ordered backlog of small, valuable, testable stories that covers the whole release scope.

## 1. Epics and coverage

Break the vision into at least one epic per capability in scope, and each epic into stories. Before closing, check that every scope item has a story and report any uncovered capability ("waiting list is in scope and has no story"). Epics planned for a later release stay coarse: a one-line description marked unrefined.

## 2. Overview first

Before writing cards, show an overview table: ID, title, epic, priority, estimate and planned sprint, with the total estimate. With more than 40 stories, group it by epic with a subtotal per epic. Stories removed from the overview get no card.

## 3. Write each story

Use the form "As a [specific role], I want [capability], so that [benefit]".

- Replace "user" with the specific role when the product has several kinds of user.
- If the benefit is missing, ask for it or propose one for confirmation.
- Rewrite invalid stories:

| Problem | Rewrite |
| --- | --- |
| The system as the role ("As the system, I want to save bookings") | A technical task linked to the story it serves |
| A disguised epic ("manage users, courts, bookings and reports") | One story per managed object and action |
| Several quality attributes ("fast, secure and usable") | One measurable non-functional requirement each (F3) |
| A purely technical benefit | The user or business benefit behind it |

## 4. Acceptance criteria

Every story has at least three Given/When/Then scenarios: the main flow, one valid alternative or validation, and one error. IDs are AC-<story>-<n> ([identifiers](identifiers.md)).

- Expected results are concrete and observable: not "the booking is saved" but the court, the time and the confirmation shown.
- Use the business language of the domain, not table names or HTTP codes.
- **Limits.** For each numeric or date limit, add scenarios just below, on and just above it ("at most 2 active bookings": 1, 2 and 3; "until 24 hours before": 24 h 1 min, exactly 24 h, 23 h 59 min). Add empty, maximum and invalid inputs where they apply.
- **Failure.** A story that saves data has a scenario for what the user sees when the save fails.
- **Abuse.** A story that reads, changes or exposes data, or depends on a role, has at least one abuse scenario: another user's data, oversized or malformed input, repeated requests, or a lower role trying a higher action. If a story has no data or roles (a colour theme stored on the device), note why no abuse scenario is needed.

## 5. Split, check and refine

**Split** stories that are too large and name the technique: workflow step, business rule, CRUD operation, role, acceptance criterion or quality layer. Splits are vertical: reject "frontend story" plus "backend story" and propose slices that each deliver value.

**INVEST.** Check independence, negotiability, value, estimability, small size and testability, and explain any failing criterion. A story that passes is ready for planning. Not estimable (an unknown external API): propose a spike. Not testable ("a nicer experience"): ask for an observable outcome.

**Spike.** A time-boxed investigation SP-nn with a question, a time box, the evidence to collect and the decision it enables. It is a technical item linked to its story, never a user story and never estimated in points. When its evidence is recorded, ask to estimate the linked story again.

## 6. Priority, estimate, dependencies and order

- **MoSCoW.** Each story gets Must, Should, Could or Won't with a one-line reason, labelled proposed until the product owner confirms. Each Won't records the condition that would bring it back ("after 100 active members"). If Must holds more than 60 percent of the estimated effort, warn that the release has no room for negotiation and ask to review.
- **Estimate.** Propose a Fibonacci value (1, 2, 3, 5, 8, 13) with a rationale relative to a reference story, labelled proposed. A story at 13 points or more must be split. For a team, explain Planning Poker: private votes, simultaneous reveal, discussion of the extremes, vote again.
- **Dependencies.** Each card lists the stories it depends on. Report a cycle and propose how to break it. Suggest reshaping stories when a dependency exists only because of a horizontal split. No story in scope depends on a Won't story.
- **Order** by value, risk, dependencies and learning. No story comes before a story it depends on. A risky Must story, or its spike, goes early, with the risk stated. Explain the first items. If the product owner moves a story where its dependencies do not allow it, explain the conflict and propose the nearest valid order.

## 7. Cards and files

Each card has: ID, title, epic, story text, priority and reason, estimate and rationale, dependencies, related rules and requirements ("pending F3" until F3), status and acceptance criteria. Use [the story card template](../assets/story.md). Default files: `docs/requirements/backlog.md` (ordered overview) and `docs/requirements/stories/` with one file per epic (one heading per story) or one per story, as the developer prefers. Identifiers are never reused: a deleted story keeps its ID, marked removed.

## Quality checks

- Every scope item has a story; every story has a card with at least three criteria, including limits, a failure and an abuse scenario where they apply.
- No horizontal split, no system role, no disguised epic, no estimate of 13 or more.
- The order respects dependencies; Must is at most 60 percent of the effort, or the warning was given.

Then run the F2 checkpoint in [security.md](security.md).
