# F7 — Repository and collaboration

Goal: a repository where the rules for branches, commits, reviews and releases are written down and, where the host allows it, enforced.

Every remote action (creating the repository, rulesets, labels, releases) follows rule 3 of the skill: show the exact list, act only after confirmation, report each link afterwards.

## 1. Repository

Propose name, visibility, default branch and collaborators; create it only after confirmation. If the workspace is already a Git repository with a remote, reuse it and propose only the missing settings. A naming pattern required by the developer's organisation wins.

## 2. Branch strategy

| Situation | Proposal |
| --- | --- |
| Team with planned releases | `main` for releases, `develop` for integration, feature branches from `develop` |
| Solo or continuous delivery | Trunk-based: `main` with short feature branches, merged often |

Name branches after the story: `feature/US-07-book-court`, `fix/DEF-03-slot-overlap`. Point out a branch without a story ID when review is requested. If the team keeps merged branches visible, write that in the guide and never delete branches.

## 3. Protection

Propose a ruleset for the main and integration branches: pull request required, at least one approval, required status checks, no force push, no deletion. A solo developer cannot approve their own pull requests: explain it and propose zero approvals with required checks. If the plan does not allow rulesets on private repositories, explain the alternatives (make it public, upgrade, rely on the written rules) and change nothing.

## 4. Files

| File | Content | Template |
| --- | --- | --- |
| `README.md` | Problem, what the product does, status, how to install and run (or "completed in F8" if no code yet), structure, links to the project documents | [readme](../assets/readme.md) |
| `CONTRIBUTING.md` | Branch naming, commit format, pull request and review rules, Definition of Done, one example per rule | [contributing](../assets/contributing.md) |
| `.github/pull_request_template.md` | Story and issue (with the closing keyword), criteria covered, tests run with result ("not run" needs a reason), review checklist | [pull request](../assets/pull-request.md) |
| `.github/ISSUE_TEMPLATE/` | Story form (role, capability, benefit, priority, criteria) and bug form (steps, expected, actual, version, environment), with a warning not to paste passwords or tokens | [issue templates](../assets/issue-templates.md) |
| `.gitignore` | Dependencies, build output, `.env` files and local editor files for the stack | [gitignore](../assets/gitignore.txt) |
| `.env.example` | Every environment variable with a fake value and a description | — |
| `SECURITY.md` | How to report a vulnerability privately | [security policy](../assets/security-policy.md) |

An existing README or guide is updated: add missing sections, keep the content. A team that already uses another commit format gets its own format documented.

## 5. Commit convention

Propose `type(scope): summary` with types `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, and an example per type that mentions the story (`feat(booking): book a free court (US-07)`). Commits the assistant writes follow the convention. If the developer does not want assistant attribution, add no co-author or attribution lines.

## 6. Releases

Tag each delivered increment with a semantic version (`v0.1.0` for the first) and notes listing stories, fixes and known issues, after confirmation. A change that breaks a public interface after 1.0.0 gets a new major version. If acceptance tests failed, list the failures and ask for explicit confirmation before tagging.

## 7. Hosts without commands

- Chat-only host: provide the files and numbered steps for the GitHub web interface.
- GitHub CLI installed but not logged in: ask the developer to run `gh auth login` themselves; never ask for a token in the chat.
- Host that writes files but cannot run commands: write the files and list only the remaining manual steps.

## 8. Security

Propose, and apply only after confirmation: the `SECURITY.md` policy, automatic dependency update proposals and secret push protection. A feature the plan does not offer is reported and the rest applied. A real key found in a tracked file is reported as "revoke it and remove it from history" without printing its value. Then run the F7 checkpoint in [security.md](security.md).

## Quality checks

- Branch strategy, commit convention and review rules are written in `CONTRIBUTING.md`.
- The pull request template asks for criteria and test results.
- No secret in tracked files; `.env.example` has fake values.
- Remote actions were confirmed and their links reported.
