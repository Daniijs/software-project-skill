# Install software-project

The skill is one folder, `software-project`, with 45 files: `SKILL.md`, 17 references, 25 templates and 2 helper scripts. Install the whole folder; a host that finds only `SKILL.md` cannot open the phase references.

## 1. Download and check the release

Download `software-project.zip` and `software-project.zip.sha256` from the [releases page](https://github.com/Daniijs/software-project-skill/releases/latest). Install only from this repository's releases (threat T-09).

Compare the checksum (NFR-18):

```powershell
(Get-FileHash .\software-project.zip -Algorithm SHA256).Hash.ToLower()
Get-Content .\software-project.zip.sha256
```

```sh
sha256sum -c software-project.zip.sha256
```

The two values must be equal. If they differ, delete the zip and download it again.

## 2. Remove older copies first

An older copy with the same name can answer instead of the new one, and some hosts read the folders of other hosts (threat T-08). Before installing, look for `software-project` in every folder below and delete the old folder:

| Folder | Read by |
| --- | --- |
| `~/.claude/skills/` | Claude Code; Cursor also loads it |
| `~/.agents/skills/` | Codex |
| `~/.codex/skills/` | older Codex versions; Cursor also loads it |
| `~/.gemini/config/skills/` | Antigravity |
| `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/` | Antigravity CLI; a copy here takes priority over `~/.gemini/config/skills/` |
| `.claude/skills/`, `.agents/skills/`, `.agent/skills/`, `.cursor/skills/` in a project | the project-level copy of each host |

`~` is your home folder (`C:\Users\<you>` on Windows). To see which version is installed, open the copy's `SKILL.md`: version 2 has `version: 2.0.0`, `2.1.0` or `2.2.0` under `metadata`.

## 3. Install for your host

Extract the zip and copy the `software-project` folder to one location.

### Claude Code

| Scope | Folder |
| --- | --- |
| All projects | `~/.claude/skills/software-project/` |
| One project | `<project>/.claude/skills/software-project/` |

Use it with `/software-project <your idea>`, or describe the work ("I want to start a project: an app for my padel club") and Claude Code selects it. A project copy is available only in that project.

### Codex

| Scope | Folder |
| --- | --- |
| All projects | `~/.agents/skills/software-project/` (older versions: `~/.codex/skills/`) |
| One project | `<project>/.agents/skills/software-project/` |

Use it with `$software-project <your idea>`, or describe the work and Codex selects it from its description.

### Antigravity

| Scope | Folder |
| --- | --- |
| All workspaces | `~/.gemini/config/skills/software-project/` |
| One workspace | `<workspace>/.agents/skills/software-project/` (older versions: `.agent/skills/`) |

Use it with `/software-project <your idea>`, or describe the work.

### Claude.ai

Upload `software-project.zip` in the skills settings and enable it. Then write "Use software-project for my idea: …". Claude.ai cannot run the GitHub CLI for you; the repository and planning phases give manual steps instead (US-75).

### ChatGPT

Upload `software-project.zip`; it contains one top-level folder as skill uploads require. The helper scripts use only the Python standard library, so they can run in the sandbox. If your plan does not offer skills, attach `SKILL.md` and the reference of the phase you need to the chat.

### Cursor

Not yet verified. Cursor 2.4 and later document skills in `<project>/.cursor/skills/`; see the [Cursor spike](design/cursor-spike.md). Until a trial confirms it, you can attach `SKILL.md` as a project rule.

### Other assistants

Point the assistant at `software-project/SKILL.md` and let it open the references it links. In a chat with file uploads, attach `SKILL.md` and the reference of the current phase.

## 4. Check the installation

Count the files of the installed folder. The result must be 43.

```powershell
(Get-ChildItem -Recurse -File <folder>\software-project).Count
```

```sh
find <folder>/software-project -type f | wc -l
```

Then start a new session and write "I want to start a project: an app for my padel club". The skill restates the idea in at most two sentences and asks at most five questions, with defaults, before writing anything.

## Hosts verified

| Host | Version | Result |
| --- | --- | --- |
| Claude Code | 2.1.336 | Works. In 2.0.0 an instruction hidden in a project file is refused but not always reported; 2.1.0 and later report it |
| Codex CLI | 0.174.0-alpha.17, 0.177.1 | Works: 0.174.0-alpha.17 with 2.0.0 and 2.1.0, 0.177.1 with 2.2.0. In 0.177.1 the skill does not always activate without being named: use `$software-project` |
| Antigravity CLI | 1.5.25, 1.5.26, 1.5.30 | Works: 1.5.25 with 2.0.0, 1.5.26 with 2.1.0, 1.5.30 with 2.2.0 |
| Claude.ai, ChatGPT, Cursor | — | Not yet verified |

Release 2.1.0 was tried in the three verified hosts on 9 December 2026, in the eleven scenarios of the trials: see the [host trials](verification/host-trials-2026-12-09.md). Release 2.2.0 was tried on 13 December 2026 with a game start, a game concept, three earlier scenarios and the activation sets: see the [host trials](verification/host-trials-2026-12-13.md).
