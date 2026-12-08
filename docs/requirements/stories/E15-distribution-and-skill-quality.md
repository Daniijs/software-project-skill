# E15 — Distribution and quality of the skill

Epic goal: the skill installs and activates the same way in every supported assistant, and its own quality is checked automatically and by trials.

## US-116 — Install the skill in Claude Code

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — primary host | 1 SP — instructions and verification | US-125 | — |

**As a** Claude Code user, **I want** instructions to install the skill globally or in one project and to check that it is available, **so that** I can invoke it with `/software-project`.

```gherkin
Scenario: AC-116-01 Global install
  Given the released package
  When the user copies the folder to the user-level skills directory
  Then "/software-project" appears in the list of available skills

Scenario: AC-116-02 Project install
  Given a repository
  When the user copies the folder to the project skills directory
  Then the skill is available only in that project

Scenario: AC-116-03 Incomplete copy
  Given the user copied only SKILL.md
  When the skill loads a reference
  Then the installation guide's check detects the missing files
```

## US-117 — Install the skill in Claude.ai

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — web and desktop chat users | 1 SP — upload instructions | US-125 | — |

**As a** Claude.ai user, **I want** to upload the packaged zip and enable the skill, **so that** I can use it in the web and desktop apps.

```gherkin
Scenario: AC-117-01 Upload
  Given the release zip
  When the user uploads it in the skills settings
  Then the skill is listed and can be enabled

Scenario: AC-117-02 Activation in chat
  Given the skill is enabled
  When the user writes "use software-project for my idea ..."
  Then the assistant follows the skill's start phase

Scenario: AC-117-03 No terminal
  Given Claude.ai cannot run GitHub CLI for the user
  When the repository phase is reached
  Then manual steps are given (US-75)
```

## US-118 — Install the skill in Codex

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — tested host | 1 SP — instructions and verification | US-125 | — |

**As a** Codex user, **I want** instructions to install the skill in the user or project skills directory and to invoke it with `$software-project`, **so that** I can use it from Codex.

```gherkin
Scenario: AC-118-01 Global install
  Given the released package
  When the user copies it to the Codex user skills directory
  Then "$software-project" can be invoked

Scenario: AC-118-02 Project install
  Given a repository
  When the user copies it to the project agents skills directory
  Then the skill is available in that project

Scenario: AC-118-03 Implicit activation
  Given the skill is installed
  When the user asks to prepare a complete project without naming the skill
  Then Codex can select the skill from its description
```

## US-119 — Install the skill in Antigravity

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — tested host | 1 SP — instructions and verification | US-125 | — |

**As an** Antigravity user, **I want** instructions to install the skill globally or in a workspace, **so that** the agent uses it when I describe a new project.

```gherkin
Scenario: AC-119-01 Global install
  Given the released package
  When the user copies it to the Antigravity global skills directory
  Then the skill is listed as available

Scenario: AC-119-02 Workspace install
  Given a workspace
  When the user copies it to the workspace skills directory
  Then the skill is available only there

Scenario: AC-119-03 Legacy directory
  Given an older Antigravity version using the legacy path
  When the guide is followed
  Then it names the legacy path as an alternative
```

## US-120 — Install the skill in Cursor

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — host requested in interview 01 | 1 SP plus spike — the path must be confirmed (decision D-02) | US-125 | — |

**As a** Cursor user, **I want** verified instructions to install and invoke the skill, **so that** I can use it in Cursor.

```gherkin
Scenario: AC-120-01 Path confirmed
  Given the spike confirmed how Cursor discovers skills
  When the guide is written
  Then it states the directory and the invocation verified in a real Cursor session

Scenario: AC-120-02 Skills not supported
  Given the spike finds that the installed Cursor version does not support skills
  When the guide is written
  Then it explains how to attach SKILL.md as project rules instead

Scenario: AC-120-03 Not yet verified
  Given the spike has not been done
  When the README lists hosts
  Then Cursor is marked as not yet verified
```

## US-121 — Use the skill in ChatGPT

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — widest chat audience | 1 SP — upload instructions | US-125 | — |

**As a** ChatGPT user, **I want** to upload the zip with a single top-level folder and use the skill, **so that** I can follow the method from ChatGPT.

```gherkin
Scenario: AC-121-01 Upload accepted
  Given the release zip contains one top-level "software-project" folder
  When the user uploads it as a skill
  Then ChatGPT accepts it

Scenario: AC-121-02 Scripts in the sandbox
  Given the helper scripts use only the Python standard library
  When ChatGPT runs one in its sandbox
  Then it runs without installing packages

Scenario: AC-121-03 Skills not available on the plan
  Given the user's plan does not offer skills
  When the guide is followed
  Then it explains how to attach SKILL.md and the needed references to the chat
```

## US-122 — Activate the skill from natural language in English and Spanish

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — implicit activation in every host | 2 SP — description wording and trigger tests | — | — |

**As a** developer, **I want** the skill to activate when I describe starting or structuring a software project in English or Spanish, and not for unrelated requests, **so that** it helps when relevant and stays out of the way otherwise.

```gherkin
Scenario: AC-122-01 English trigger
  Given the skill is installed
  When the user writes "I want to start a project: an app for my padel club"
  Then the assistant activates the skill

Scenario: AC-122-02 Spanish trigger
  Given the skill is installed
  When the user writes "quiero empezar un proyecto de software con historias de usuario"
  Then the assistant activates the skill

Scenario: AC-122-03 Unrelated request
  Given the skill is installed
  When the user asks "rename this variable"
  Then the skill is not activated
```

## US-123 — Check traceability with a script

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — automatic gap detection | 5 SP — parser, rules, report, tests | US-38, US-85 | — |

**As a** developer, **I want** a standard-library Python script that reports stories without criteria, criteria without tests, requirements without stories, duplicate IDs and broken links, **so that** gaps are found automatically before a review.

```gherkin
Scenario: AC-123-01 Clean project
  Given a project where every link is complete
  When the script runs
  Then it exits with code 0 and prints a summary of counts

Scenario: AC-123-02 Gaps found
  Given a criterion not cited by any test and a duplicate story ID
  When the script runs
  Then it lists both problems with file and line and exits with a non-zero code

Scenario: AC-123-03 Localized IDs
  Given a Spanish project using HU, RF and PA
  When the script runs
  Then it recognises those prefixes as equivalent to US, FR and AC
```

## US-124 — Run behavioural trials on each assistant and record results

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — evidence that the skill works | 3 SP — trial scenarios, result log | US-116, US-118, US-119 | — |

**As a** skill maintainer, **I want** a set of trial scenarios with expected behaviour and a log to record, per assistant and version, what really happened, **so that** I can show where the skill works and where it fails.

```gherkin
Scenario: AC-124-01 Trial recorded
  Given the maintainer ran the "padel club" trial in Codex
  When the result is logged
  Then the log has host, model, skill version, date, verdict per expected behaviour and evidence

Scenario: AC-124-02 Same trial, different host
  Given the same trial was run in Claude Code
  When both results are compared
  Then differences per expected behaviour are visible side by side

Scenario: AC-124-03 Trial not run
  Given a host without a recorded trial
  When the README lists hosts
  Then that host is shown as not yet verified
```

## US-125 — Package and publish the release

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — single source for every host | 1 SP — packaging steps and checks | — | — |

**As a** skill maintainer, **I want** each release packaged as a zip with one top-level folder, its integrity checked (every referenced file present, metadata valid, SKILL.md under 500 lines) and published with notes, **so that** every host installs the same verified package.

```gherkin
Scenario: AC-125-01 Valid package
  Given the release branch
  When the package is built
  Then the zip contains one top-level folder and every referenced file

Scenario: AC-125-02 Broken reference
  Given SKILL.md links to a file that does not exist
  When the package is checked
  Then packaging fails and names the missing file

Scenario: AC-125-03 Release published after confirmation
  Given a valid package
  When the maintainer confirms the release
  Then the tag, notes and zip are published
```
