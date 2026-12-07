# Interview minutes 01 — Scope of skill v2

| Field | Value |
| --- | --- |
| Date | 2026-12-06 |
| Place | Chat session in Claude Code (desktop app) |
| Attendees | Daniel (product owner and developer); Claude, an AI assistant (facilitator, prepared the questions) |
| Technique | Structured interview. The facilitator proposed a default answer for each question; the product owner accepted or changed it |
| Prior input | Review of v1.3.0, which found that the package text never mentions Git hosting, task tracking, Gherkin, CI, test levels or the report. The product owner accepted the proposed priority list ("Perfecto") and asked to develop the skill with the same method it will apply |

## Questions and answers

| # | Question | Answer (product owner) |
| --- | --- | --- |
| 1 | Language of the skill and of this repository's documentation? | Everything in English. The repository should be international so users anywhere can use the skill |
| 2 | Team: solo, or does Pedro join (Scrum Master or test user)? | Pedro does not join. It is a personal project for now |
| 3 | Deadlines and sprint length? | No deadlines. Sprints are just the project phases |
| 4 | Task tracking: Microsoft Teams Planner, or CSV plus GitHub Projects? | CSV and GitHub Projects. The skill must not present Teams as mandatory; it should only ask for a record of the project's tasks to be kept |
| 5 | Who tests the skill's usability? | The product owner, on the coding assistants he uses: Antigravity, Codex, Claude Code, Cursor and others |
| 6 | Keep v1.3.0's behaviour as a "professional mode" next to the course method? | Clarification requested. See decision D-01 below |
| 7 | A formal report in Google Docs, or Markdown in the repository? | Markdown in the repository |
| 8 | Changes to the proposed 22-story backlog? | Be very exhaustive. No epic disguised as a story: when many requirements come out of one story, split it. Stories must be as specific as possible |

## Conclusions

1. The repository, the skill and its documentation are written in English. Generated projects still follow the user's language (a requirement captured in US-08).
2. Solo Scrum adaptation: no invented ceremonies or velocity, and phases instead of time-boxed sprints.
3. Task tracking is tool-agnostic. The skill offers a CSV export and GitHub issues and Projects, and mentions Planner, Jira or Trello only as examples.
4. Cursor is added as a supported host. Its skill installation path must be confirmed in Sprint 1 (spike in US-120).
5. Behavioural and usability trials are run by the product owner on each assistant. Results are recorded only when observed.
6. The backlog was rewritten into specific stories. The 22 proposed stories became 128, grouped into 15 epics.
7. Follow-up answer to question 6 (same day): option (b). The skill applies the full engineering method and drops the academic report, defence and rubric pack. Course-specific vocabulary in criteria was generalised to clients and organisations.
8. Follow-up question from the product owner (same day): is security always taken into account, as decided in the Nexus AI Start-Stop-Continue? Answer: only partially. Epic E16 was added and approved ("Sí, escríbela").

## Open decisions

| ID | Decision | Owner | Status |
| --- | --- | --- | --- |
| D-01 | How the academic course method relates to general use: (a) one full method for everyone, plus an optional academic pack for report, defence and rubric; (b) no academic pack; (c) the academic method as default and a lighter professional mode | Product owner | Decided 2026-12-06: option (b). The academic pack is removed; US-108 to US-113 moved to Won't |
| D-02 | Cursor installation path and invocation | Skill maintainer (spike US-120) | Decided 2026-12-07 after [spike S1-08](../design/cursor-spike.md): `.cursor/skills/` in the project, natural-language invocation. Still to be checked in a real Cursor session (US-120, Sprint 2) |

## Next steps

- The product owner reviews the backlog and story cards in [stories/](stories/) and answers D-01.
- After approval: open a GitHub issue per story, create the GitHub Project and milestones (needs confirmation), and start Sprint 1.
