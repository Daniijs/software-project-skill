# F4 — Interaction design and prototype

Goal: every story reachable through a screen, command or API operation, a prototype at the right fidelity, and evidence from users kept apart from expert opinion.

## 1. Navigation map

Draw a map (Mermaid flowchart) where each screen has an ID (SCR-01), a name and the stories it serves, and each transition is labelled with the user action. Check both directions: a story with a user interface and no screen gets a proposed screen or a change to an existing one; a screen with no story ("Statistics") prompts the question whether to add a story or remove the screen.

## 2. User flows

One flow per functional requirement, from the start screen to the result, with the empty, loading, success, error and permission-denied states. Take the paths from the acceptance criteria (a "full court" criterion gives a "court not available" path). A frequent task longer than seven steps is flagged with proposed shortcuts.

## 3. Products without a graphical interface

| Product | Design instead of screens |
| --- | --- |
| Command-line tool | Commands, options, messages and exit codes, with the help text |
| Web API | Endpoint contracts: request, response and error for each operation |
| Library | Usage examples for each main task |

Usability is still validated: developers complete a task with the documented examples or commands.

## 4. Prototype

Recommend a fidelity and a type, and explain why: wireframe, mockup or navigable prototype; throwaway or evolutionary; horizontal (many screens, little depth) or vertical (one flow end to end). Early in the first design phase, a low-fidelity throwaway prototype of the main flows is usually enough.

- If the host has a connector to a design tool, create the frames there after the screens are confirmed and record their links.
- Otherwise give a screen-by-screen specification (elements, states, actions) to draw by hand or in any tool.

## 5. Heuristic evaluation

Evaluate screenshots or screen descriptions with Nielsen's ten heuristics. Each finding H-nn has heuristic, screen, problem, severity from 0 (not a problem) to 4 (catastrophe) and the action. When the assistant did it, label it "expert heuristic review", not a user test. With only the navigation map, explain that screens are needed and offer to evaluate the flows instead.

## 6. Usability test with users

Plan 3 to 5 representative users: participant profile and number, tasks taken from acceptance criteria (each task names its criterion, such as "book Court 2 tomorrow at 18:00 — AC-05-01"), measures (completed, time, errors, satisfaction) and a script. With fewer people available, record the limitation and keep the missing sessions pending. Use [the usability template](../assets/usability.md).

**Findings.** When the developer reports sessions, record per problem: sessions where it appeared, severity and the change applied or planned. Participants are identified by code only. If no session has taken place, keep the sessions planned and write no findings. A finding that changes a flow updates the affected story criteria and the matrix.

## 7. Files

Default: `docs/design/navigation.md` (map, flows, screens or contracts) and `docs/design/usability.md` (heuristic review, test plan, findings). Update the screens column of the traceability matrix.

## Quality checks

- Every UI story has a screen, every screen has a story.
- Every flow shows empty, loading, error and permission states.
- Expert review and user findings are kept apart; no finding is recorded for a session that did not happen.

Then run the F4 checkpoint in [security.md](security.md).
