# Spike S1-08 — How Cursor discovers and invokes skills (decision D-02)

| Field | Value |
| --- | --- |
| Issue | [#9](https://github.com/Daniijs/software-project-skill/issues/9) |
| Question | Where must the skill be installed for Cursor to find it, and how is it invoked? (D-02, [interview 01](../requirements/interview-01.md)) |
| Unblocks | US-120 (install the skill in Cursor) and the Cursor row of the [C4 host table](c4.md#how-the-hosts-load-the-containers) |
| Time box | One working session |
| Date | 2026-12-07 |
| Evidence collected | Documentation and the official release announcement. No Cursor session was run: Cursor is not installed on the machine used for this spike |

## Findings

| # | Finding | Source | Confidence |
| --- | --- | --- | --- |
| 1 | Cursor supports Agent Skills from release 2.4 (announced 23 January 2026). Skills are `SKILL.md` files that "can include custom commands, scripts, and instructions" | [Cursor 2.4: Skills](https://forum.cursor.com/t/cursor-2-4-skills/149402), official forum | High |
| 2 | Skills are "discoverable by the agent and applied only when relevant", so they are selected from their description | Same announcement | High |
| 3 | Project skills are loaded from `.cursor/skills/`, searched recursively. The skill's name comes from the folder that contains `SKILL.md` | Search summary of [cursor.com/docs/skills](https://cursor.com/docs/skills) | Medium: page not read in full, see note |
| 4 | For compatibility, Cursor also reads `.agents/skills/`, `.claude/skills/` and `.codex/skills/` in the project, and `~/.claude/skills/` and `~/.codex/skills/` for the user | Same | Medium |
| 5 | A skill can contain `scripts/`, `references/` and `assets/` folders. This is the structure of [ADR-0001](../adr/0001-phase-package-with-progressive-loading.md) | Same | Medium |
| 6 | Subagents cannot use skills; the workaround is to tell the subagent to read the skill file | Cursor staff reply in the announcement thread | High, for 2.4 |
| 7 | Explicit invocation by a slash command with the skill's name is not confirmed. The documentation mentions built-in commands such as `/create-skill` and `/migrate-to-skills` | Search summary | Low |

**Note on the documentation.** On 2026-12-07 the URLs `cursor.com/docs/skills`, `cursor.com/docs/skills.md` and `cursor.com/docs/context/skills.md` answered with a permanent redirect to another domain. The redirect was not followed, because that domain is not Cursor's. Findings 3 to 5 and 7 therefore come from a search engine's summary of the official pages, not from reading them. This is why their confidence is medium or low.

## Decision proposed for D-02

1. **Install path.** Copy the `software-project` folder to `.cursor/skills/software-project/` in the project.
   - Alternative, one copy for several tools: `.agents/skills/software-project/`. Cursor reads it (finding 4). The changelog of Antigravity CLI 1.5.25 says it reads the user-level `~/.agents/skills`. Whether it reads the workspace folder is checked by the S1-06 trials, which install the prototype there.
   - A user already running the skill in Claude Code or Codex needs nothing more: Cursor reads `~/.claude/skills/` and `~/.codex/skills/` (finding 4).
2. **Invocation.** Describe the project in natural language and rely on the skill description (finding 2). The description must stay specific to project work (NFR-05). If a slash command works in the verified session, the guide adds it.
3. **Older Cursor (before 2.4) or skills disabled.** Attach the instructions as a project rule, as AC-120-02 asks. In the rules settings, create a rule that applies when requested and paste `SKILL.md`. The phase references are then read by their relative links from the package folder.
4. **Status.** Until a real session confirms points 1 and 2, the README lists Cursor as "documented, not yet verified" (AC-120-03). AC-120-01 needs a real session, so US-120 stays open for Sprint 2.

## Verification still required

The product owner, or anyone with Cursor 2.4 or later, runs this check in Sprint 2. The result is recorded as a behavioural trial (IR-32).

1. Copy `evals/prototype/software-project-proto` to `.cursor/skills/` in an empty folder and open the folder in Cursor.
2. Ask in the agent chat: "app to book padel courts in my club, use software-project-proto".
3. Expected: the agent restates the idea and asks to confirm, as in [SCR-01](conversation-prototype.md#scr-01--restatement-of-the-idea), and writes no file.
4. Repeat with the folder in `.agents/skills/` instead, and with a slash command (`/software-project-proto`).
5. Record Cursor's version, the model, each path's result and whether the slash command worked.

## Outcome

- D-02 has an answer to verify, not a confirmed one. The decision is moved to "Proposed: `.cursor/skills/`, natural-language invocation; verification pending" in the interview's open decisions, when the Sprint 1 records are closed.
- No change to the architecture is needed: Cursor uses the same folder structure as the other hosts.
- Risk recorded for the threat model: Cursor loads skills from the user-level Claude and Codex directories. A skill installed for one tool is active in another, which widens what runs in each host. See T-08 in the [threat model](threat-model.md).
