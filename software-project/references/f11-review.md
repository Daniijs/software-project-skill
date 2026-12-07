# F11 — Review, retrospective and improvement

Goal: the increment shown to the people it serves, the team's way of working improved, and the backlog updated with what was learned.

## 1. Sprint review

Prepare a script: the Sprint Goal and whether it was met; each story done with a demonstration path ("sign in as member → Courts → book Court 2 at 18:00 → see confirmation"); stories partial or not done with the reason and the remaining criteria; questions for stakeholders.

Record the feedback only when the developer reports it. If no stakeholder attended, stakeholder acceptance stays pending. Use [the review template](../assets/review.md).

## 2. Retrospective

Offer a format: Start-Stop-Continue, or went well / went wrong / learned / will change. In a team, collect individual input first, then agree improvements together. A solo developer gets a labelled solo reflection. Every retrospective ends with at least one concrete improvement with an owner and a way to check it. At the start of the next retrospective, ask whether the previous improvement worked. Use [the retrospective template](../assets/retrospective.md).

## 3. Backlog update

- Feedback becomes proposed stories, each citing the review record as its source.
- An unfinished story keeps its ID, shows its remaining criteria and is ordered again.
- A priority change records its reason.
- Then run F2 for new stories and F3 for their requirements.

## 4. AI-use log

The log is kept during every phase, not only here. Each significant contribution gets an entry: tool, purpose, fragment or artifact produced, how a person reviewed it ("reviewed and confirmed by the developer", "rejected because…") and an assessment. In a safety-critical project, record the warning that generated code needs expert review. Use [the AI-use template](../assets/ai-use-log.md).

## 5. Files

Default: `docs/review/sprint-NN-review.md`, `docs/review/sprint-NN-retrospective.md`, `docs/ai-use-log.md`; update `docs/requirements/backlog.md` and the status record in the charter.

## Quality checks

- No invented feedback or attendance.
- Every retrospective has an improvement with an owner.
- The backlog reflects the real state of unfinished stories.

Then run the F11 checkpoint in [security.md](security.md) and propose the next sprint (F6).
