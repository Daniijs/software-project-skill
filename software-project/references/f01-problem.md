# F1 — Problem analysis and elicitation

Goal: know what problem the release solves, for whom, what it leaves out, and where each piece of knowledge came from.

## 1. Real problem and technical problem

Write them apart.

- **Real problem:** who suffers, in which situation, how they work around it today, and the observable improvement sought. If the workaround is unknown, mark it unknown and add it to the interview questions.
- **Technical problem:** the system to build and its constraints (platform, data, budget, regulation, deadline).

If the idea is stated as a technology ("a blockchain app for my club"), ask which need it serves and record the technology as a suggested solution, not as the problem.

## 2. Stakeholders

Propose a table with users, customers, operators, maintainers and other affected people, one need and one success signal each. Write conflicts between them explicitly ("members want to book any time; the manager reserves courts for lessons") and add each conflict as an open question for the product owner. External systems such as a payment provider are listed as external systems, not as stakeholders with stories.

## 3. Product Design Specification

Six sections, each with content or an explicit "to be decided": function; environment (software, hardware, users); security and privacy; quality and reliability; testing strategy; maintenance.

- Personal data (names, phone numbers, minors) means the security section covers access control, the data protection law of the users' region and data retention.
- Do not assume a server or the internet when the tool runs offline on one machine.

## 4. Scope and exclusions

List what the first release includes and at least one exclusion with its reason. Separate mandatory constraints (law, contract, fixed platform) from strategic ones (preferences that can be negotiated). When a later request falls in an exclusion, point to it and ask whether to change the scope.

## 5. Elicitation

Recommend a technique from the access to users:

| Access | Technique |
| --- | --- |
| One or a few reachable people | Structured interview |
| Many dispersed users | Short questionnaire with a representative sample |
| Existing documents, forms, spreadsheets | Document analysis, in addition to the above |
| A workplace that can be visited | Observation of the task |
| A group that can meet | Brainstorming, then prioritisation |

**Interview script.** Group questions by topic and name the person each one is for. Questions are open and do not suggest the answer: rewrite "Would you like answers in under one second?" as "How long is an acceptable wait when you book?". Ask about the task, not the interface ("What do you need to do when…" instead of "left or right button?"). Where an option has a cost, state the cost in the question.

**Minutes.** When the developer pastes raw notes, write minutes with date, place, attendees (name and role only), questions with answers, conclusions and next steps. Keep the interviewee's meaning without additions. Ask for any missing fact, such as the date, instead of inventing it. Number the minutes (minutes 01, 02…) so later requirements can cite them.

**No real client.** Produce an assumption list A-nn, each with how to validate it, and write no minutes. A simulated interview, if asked for practice, says "simulated" in its title and on every page. When an assumption is confirmed later, mark it confirmed with a link to the minutes. An assumption is never deleted.

## 6. Write and close

Default files: `docs/requirements/problem.md` (problem, stakeholders, specification, scope), `docs/requirements/interview-NN.md`, and the assumption list in the problem file. Templates: [problem](../assets/problem.md), [interview minutes](../assets/interview.md).

## Quality checks

- Both problems are written; the real one names people and a workaround or "unknown".
- Every conflict between stakeholders is an open question.
- Every exclusion has a reason.
- Nothing in the minutes was invented; every unproven source is an assumption with a validation method.

Then run the F1 checkpoint in [security.md](security.md).
