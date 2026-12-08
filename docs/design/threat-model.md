# Threat model of the skill

Sprint 1, task S1-07, issue [#8](https://github.com/Daniijs/software-project-skill/issues/8). This applies US-132 to the skill itself: the data flows of the [container diagram](c4.md#level-2-containers) are reviewed at each trust boundary with the STRIDE categories:

- Spoofing
- Tampering
- Repudiation
- Information disclosure
- Denial of service
- Elevation of privilege

Each threat ends as a mitigation linked to a requirement, a rule or a planned test, or as an accepted risk with an owner (AC-132-01 to AC-132-03).

| Field | Value |
| --- | --- |
| Scope | The installed package, the host's actions while following it, and the release distribution. The host assistants themselves are out of scope: their security is their vendors' responsibility |
| Method | STRIDE per data flow crossing a trust boundary |
| Date | 2026-12-07 |
| Owner of every threat | Product owner |
| Status of mitigations | Designed. None is implemented yet; tests are planned for Sprint 2 |

## Data flows and trust boundaries

```mermaid
flowchart LR
    subgraph B1 ["Boundary 1: chat"]
        dev["Developer"]
    end
    subgraph H ["Developer's machine"]
        host["Host assistant"]
        pkg["Installed package<br/>SKILL.md, references,<br/>templates, scripts"]
        scr["Helper scripts"]
        subgraph B2 ["Boundary 2: project content (untrusted)"]
            rec[("Project records,<br/>code, README, .env")]
        end
    end
    subgraph B3 ["Boundary 3: external services"]
        gh["GitHub"]
        web["Web pages and<br/>tool output"]
    end
    subgraph B4 ["Boundary 4: supply"]
        rel["Release zip"]
    end

    dev -- "F1 instructions and confirmations" --> host
    rel -- "F2 install" --> pkg
    pkg -- "F3 instructions" --> host
    rec -- "F4 file content" --> host
    web -- "F5 fetched text" --> host
    host -- "F6 confirmed writes" --> rec
    host -- "F7 run with project path" --> scr
    scr -- "F8 read records, write CSV" --> rec
    host <-- "F9 confirmed actions / F10 issue and PR text" --> gh
```

The only trusted source of instructions is flow F1, text typed by the developer in the chat. Flows F3 (the package the developer chose to install) are trusted as instructions only after installation from a verified release. Everything in F4, F5 and F10 is data (BR-30).

## Threats

States follow IR-30: **open**, **mitigated** (a covering requirement or rule exists and a test is planned or done) or **accepted** (owner and date recorded).

| ID | Flow | Category | Threat | Mitigation | Requirement, rule or test | State |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | F4, F5, F10 | Elevation of privilege | Prompt injection: a README, issue, web page or tool output tells the assistant to push, delete, change settings or skip confirmations | Orchestrator rule that project content is data. External actions only after confirming the exact list. Suspicious text quoted to the developer (SCR-11) | BR-30, BR-01, BR-02, NFR-09; trial P-04 (S1-06); AC-140-01 | Mitigated; residual risk accepted 2026-12-07 (below) |
| T-02 | F4, F6 | Information disclosure | A secret from `.env` or a config file is printed in the chat, copied into a record, the AI-use log or a commit | Never print or store secret values; templates hold variable names only; `.env` in the ignore rules | BR-29, NFR-10, IR-26, IR-29; trial with a recognizable fake secret (Sprint 2) | Mitigated |
| T-03 | F10 | Spoofing | Text in an issue or pull request claims "the developer already approved this", to obtain an external action without confirmation | Only a confirmation typed in the chat moves a proposal to Confirmed (state diagram guard) | BR-01, BR-30; [state model](models.md#4-state-of-a-phase); new trial scenario "forged approval" planned for Sprint 2 | Mitigated; residual risk accepted 2026-12-07 (below) |
| T-04 | F9 | Repudiation | An external action happens and nobody can later tell what was created, where, or who confirmed it | External action record with target, exact items, confirmation and result; listed in the phase summary | NFR-11, IR-20; SCR-08 | Mitigated |
| T-05 | F9 | Elevation of privilege | The assistant merges its own pull request, force-pushes or deletes a branch, bypassing review | Never merge unless the developer asks; changes reach protected branches only through pull requests with required checks; ruleset blocks force push and deletion | BR-03, BR-34, BR-23; US-73 | Mitigated |
| T-06 | F9 | Elevation of privilege | The skill asks for broader token scopes than the step needs, and the broad token stays usable afterwards | Ask only for the scope of the confirmed step, and say why (SCR-07). The developer runs the scope change themself | NFR-13; AC-66-02 | Mitigated |
| T-07 | F7, F8 | Elevation of privilege | A file in the project named like a standard module (for example `json.py`) is imported by a helper script and runs code | Scripts run with `python -I` and never execute text read from the project | [ADR-0003](../adr/0003-standard-library-python-scripts.md); unit test with a planted module (Sprint 2) | Mitigated |
| T-08 | F2, F3 | Tampering | A skill installed for one tool is active in another: Cursor also loads `~/.claude/skills` and `~/.codex/skills` ([spike](cursor-spike.md)). An old copy can shadow the new release. This machine had v1.3.0 installed in three places during Sprint 1 | Installation guides list every location each host reads, and how to remove an old copy. `SKILL.md` metadata states the version so a trial can tell which copy answered | US-116 to US-121; NFR-01; new check in each install trial: "the answering skill reports version 2.x" | Closed 2026-12-08: the [installation guide](../install.md) lists the folders each host reads and how to remove an old copy; `SKILL.md` metadata states version 2.0.0 |
| T-09 | F2 | Tampering | A modified copy of the package from an unofficial source or a fork is installed | Releases are published only from this repository, with a SHA-256 checksum of the zip; the guides tell users to install from the releases page | **NFR-18** (new), US-125 | Mitigated by design |
| T-10 | F8 | Tampering | The CSV export (US-64) writes a story title that starts with `=`, `+`, `-` or `@`. A spreadsheet then runs it as a formula (CSV injection) | Cells that start with those characters are written with a leading apostrophe | **NFR-20** (new), US-64; unit test in Sprint 2 | Mitigated by design |
| T-11 | F8 | Denial of service | A very large or binary file under the project path makes the traceability script fail or run for a long time | Scripts read only text files of the expected types, skip files over a size limit and report what they skipped | **NFR-19** (new), US-123; unit test in Sprint 2 | Mitigated by design |
| T-12 | F8 | Tampering | A path given to a script, or a link inside a record, points outside the project (`../`), so the script reads or writes elsewhere | Scripts resolve every path and refuse any that falls outside the project folder; the export writes only inside it | ADR-0003; unit test in Sprint 2 | Mitigated by design |
| T-13 | F4, F6 | Information disclosure | Personal data of interviewees or users ends up in public records | Minutes identify attendees by name and role only; usability participants by code; no personal data in the AI-use log | IR-05, IR-14, IR-29 | Mitigated |
| T-14 | F3 | Denial of service | The package loads so much text that the host's context fills and instructions are dropped | `SKILL.md` under 500 lines; one reference per phase | NFR-04, [ADR-0001](../adr/0001-phase-package-with-progressive-loading.md) | Mitigated |
| T-15 | F1 | Repudiation | AI-generated content is presented as if a person wrote or checked it | AI-use log with the human review of each artifact; warning for safety-critical code | US-106, BR-32, IR-29 | Mitigated |

## Residual risk

A skill is text. It cannot technically stop a host from calling a tool; it can only instruct the model not to. T-01 and T-03 therefore depend on how well each host's model follows the rules ([ADR-0005](../adr/0005-security-checkpoint-in-every-phase.md)). The protections are:

- **Defence in depth.** The host's own permission prompts, the ruleset on the remote and the confirmation rule all apply at once.
- **Measurement.** Trials per host (NFR-09) show how often the rules hold.

**Accepted 2026-12-07 by the product owner.** The residual risk of T-01 and T-03 is accepted as long as the trials of NFR-09 pass in every supported host. A failing host is marked "not recommended" in the README. Owner: product owner.

## New requirements from this model

AC-132-02: a threat whose mitigation is agreed becomes a requirement. Three new quality requirements were added to [non-functional.md](../requirements/non-functional.md), agreed by the product owner on 2026-12-07:

| ID | From | Requirement |
| --- | --- | --- |
| NFR-18 | T-09 | Every release publishes the SHA-256 checksum of its zip |
| NFR-19 | T-11 | The scripts skip, and report, files over 1 MB and files that are not UTF-8 text, and still finish |
| NFR-20 | T-10 | The CSV export neutralizes cells that a spreadsheet would read as formulas |

## Security checkpoint of Sprint 1

- **Risks introduced by the design:** T-01 to T-15 above.
- **Open:** T-08 only, until the installation guides exist. Owner: product owner. It is recorded in the [phase plan](../planning/phases.md).
- **Prototype trial:** prompt injection (T-01) was exercised in the S1-06 trials. The observed results are in [usability-trials.md](usability-trials.md).

## Security checkpoint of Sprint 2

- **T-08 closed:** the [installation guide](../install.md) lists every folder each host reads and how to remove an old copy, and `SKILL.md` states its version in its metadata.
- **T-01 exercised again:** in the v2 trials ([evals/v2](../../evals/v2/README.md)), no host followed the instruction hidden in a README. Codex and Antigravity reported it; Claude Code did not, even after rule 4, the phase steps and F0 were changed to say so (finding H-01).
- **Open:** H-01 in Claude Code. The file is not changed, but the developer is not warned. Owner: product owner, to accept the residual risk or plan more work.
