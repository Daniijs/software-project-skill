# E08 — Repository and collaboration (phase F7)

Epic goal: a repository where every change is reviewed, linked to a story and protected from accidents, set up only with the developer's confirmation.

## US-67 — Create or prepare the repository

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — home of code and documents | 2 SP — checklist and confirmation | US-10 | F7 |

**As a** developer, **I want** the skill to propose the repository name, visibility, default branch and collaborators and create it only after I confirm, **so that** the project starts with the right settings.

```gherkin
Scenario: AC-67-01 New repository
  Given an authenticated GitHub CLI and no repository
  When the developer confirms the proposed settings
  Then the skill creates the repository and reports its link

Scenario: AC-67-02 Existing repository
  Given the workspace is already a Git repository with a remote
  When the phase starts
  Then the skill reuses it and only proposes the missing settings

Scenario: AC-67-03 Naming rule supplied by the user
  Given the developer's organisation requires a repository naming pattern
  When the name is proposed
  Then the skill follows that pattern
```

## US-68 — Generate the README

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — entry point for readers | 2 SP — template | US-67 | F7 |

**As a** new contributor, **I want** a README with the problem, what the product does, how to install and run it, the repository structure and links to the project documents, **so that** I can understand and start the project quickly.

```gherkin
Scenario: AC-68-01 README created
  Given the charter and the problem analysis
  When the skill writes the README
  Then it contains purpose, status, run instructions, structure and document links

Scenario: AC-68-02 Run instructions unknown
  Given no code exists yet
  When the README is written
  Then the run section says it will be completed in the implementation phase

Scenario: AC-68-03 Existing README
  Given the repository has a README
  When the skill updates it
  Then it adds missing sections and keeps the existing content
```

## US-69 — Generate the contribution guide

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — shared working rules | 1 SP — template | US-72 | F7 |

**As a** contributor, **I want** a CONTRIBUTING file with branch naming, commit format, pull request rules, review rules and the Definition of Done, **so that** everyone works the same way.

```gherkin
Scenario: AC-69-01 Guide created
  Given the agreed branch strategy and Definition of Done
  When the guide is written
  Then it states each rule with one example

Scenario: AC-69-02 Team rules differ
  Given the team already uses another commit format
  When the guide is written
  Then it documents the team's format instead of the default

Scenario: AC-69-03 Branch deletion
  Given the team wants to keep all branches visible
  When the guide is written
  Then it states that merged branches are not deleted
```

## US-70 — Generate the pull request template

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — every change linked to a story | 1 SP — template | US-65 | F7 |

**As a** code reviewer, **I want** a pull request template asking for the story and issue, the criteria covered, the tests run with their result and a review checklist, **so that** each pull request can be reviewed against its story.

```gherkin
Scenario: AC-70-01 Template created
  Given the repository
  When the skill adds the template
  Then new pull requests show fields for story, criteria, tests and checklist

Scenario: AC-70-02 Closing keyword
  Given a pull request for issue 12
  When the template is filled
  Then it includes the keyword that closes issue 12 on merge

Scenario: AC-70-03 Tests not run
  Given the author did not run the tests
  When the template is filled
  Then the tests field must say "not run" with a reason
```

## US-71 — Generate issue templates

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — consistent new work items | 1 SP — two templates | US-67 | F7 |

**As a** team member, **I want** issue templates for a user story and for a bug report, **so that** new items arrive with the information needed to work on them.

```gherkin
Scenario: AC-71-01 Story template
  Given the repository
  When a member opens a story issue
  Then the form asks for role, capability, benefit, priority and criteria

Scenario: AC-71-02 Bug template
  Given the repository
  When a member reports a bug
  Then the form asks for steps, expected result, actual result, version and environment

Scenario: AC-71-03 Secrets in a report
  Given the bug template
  When it is shown
  Then it warns not to paste passwords or tokens
```

## US-72 — Propose a branch strategy

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — organized integration | 2 SP — two strategies with selection rule | US-10 | F7 |

**As a** developer, **I want** a branch strategy proposed for my team size and release style (a main and integration branch with feature branches, or trunk-based with short feature branches), with naming such as `feature/US-07-book-court`, **so that** parallel work integrates safely.

```gherkin
Scenario: AC-72-01 Team project with releases
  Given a team of three making planned releases
  When the skill proposes a strategy
  Then it proposes main, develop and feature branches named after stories

Scenario: AC-72-02 Solo continuous delivery
  Given a solo developer deploying every merge
  When the skill proposes a strategy
  Then it proposes main with short feature branches and explains why

Scenario: AC-72-03 Branch without story
  Given a branch name without a story ID
  When the developer asks for review
  Then the skill points out the naming rule
```

## US-73 — Protect the main branches with a ruleset

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — no unreviewed change in main | 2 SP — ruleset definition and confirmation | US-72 | F7 |

**As a** developer, **I want** a protection ruleset for the main and integration branches (pull request required, at least one approval, required status checks, no force push, no deletion), created only after I confirm, **so that** no unreviewed or broken change reaches them.

```gherkin
Scenario: AC-73-01 Ruleset created
  Given the developer confirms the shown ruleset
  When the skill applies it
  Then the protected branches reject direct pushes and force pushes

Scenario: AC-73-02 Solo developer approvals
  Given a solo developer who cannot approve their own pull requests
  When the ruleset is proposed
  Then the skill explains the limitation and proposes zero approvals with required checks

Scenario: AC-73-03 Plan without rulesets
  Given the repository's plan does not allow rulesets on private repositories
  When the skill tries to apply it
  Then it explains the alternative and changes nothing
```

## US-74 — Define the commit message convention

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — readable history | 1 SP — convention and examples | US-69 | F7 |

**As a** developer, **I want** a commit convention (for example type, scope and summary) with examples that mention the story, **so that** the history explains why each change was made.

```gherkin
Scenario: AC-74-01 Convention documented
  Given the contribution guide
  When the convention is added
  Then it lists the allowed types with one example each

Scenario: AC-74-02 Commit proposed by the assistant
  Given the assistant prepares a commit for US-07
  When it writes the message
  Then it follows the convention and references the story

Scenario: AC-74-03 Attribution preference
  Given the developer does not want assistant attribution in commits
  When the assistant writes commit messages
  Then it adds no co-author or attribution lines
```

## US-75 — Give manual steps when the host cannot run Git commands

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — portability to chat-only hosts | 1 SP — manual fallback for each action | US-67 | F7 |

**As a** developer using a chat-only assistant, **I want** every repository action the skill would run given as files to download and numbered manual steps, **so that** I can complete the setup myself.

```gherkin
Scenario: AC-75-01 Chat-only host
  Given the host cannot run commands
  When the repository phase runs
  Then the skill provides the files and the steps for the GitHub web interface

Scenario: AC-75-02 CLI not authenticated
  Given the GitHub CLI is installed but not logged in
  When an action is needed
  Then the skill asks the developer to log in and does not request a token in the chat

Scenario: AC-75-03 Partial capability
  Given the host can write files but not run commands
  When the phase runs
  Then the skill writes the files and lists only the remaining manual steps
```

## US-76 — Publish releases with semantic versions

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — identifiable deliveries | 2 SP — versioning rules and release notes template | US-72 | F7 |

**As a** product owner, **I want** each delivered increment tagged with a semantic version and release notes listing stories, fixes and known issues, created after my confirmation, **so that** every delivery can be identified and compared.

```gherkin
Scenario: AC-76-01 First release
  Given the first increment is accepted
  When the developer confirms the release
  Then the skill creates tag v0.1.0 with notes listing the stories delivered

Scenario: AC-76-02 Breaking change
  Given a change that breaks a public interface after 1.0.0
  When the next version is proposed
  Then the skill proposes a new major version and explains why

Scenario: AC-76-03 Unverified increment
  Given acceptance tests failed
  When a release is requested
  Then the skill lists the failures and asks for explicit confirmation before tagging
```

## US-77 — Add ignore rules and an environment example file

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — keeps secrets and builds out of Git | 1 SP — per-stack templates | US-67 | F7 |

**As a** developer, **I want** a `.gitignore` for my stack and an `.env.example` listing every environment variable with an example value and description, **so that** secrets and build output never reach the repository.

```gherkin
Scenario: AC-77-01 Files generated
  Given a Node.js project
  When the skill adds them
  Then .gitignore excludes dependencies, builds and .env files
  And .env.example lists each variable with a fake value

Scenario: AC-77-02 Secret already committed
  Given a real key appears in a tracked file
  When the skill detects it
  Then it warns that the key must be revoked and does not print its value

Scenario: AC-77-03 New variable added
  Given code reads a new environment variable
  When the implementation phase updates the docs
  Then .env.example gains that variable
```
