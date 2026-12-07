# E14 — Proportionate scope for narrow requests

Epic goal: small requests on existing systems get a focused, safe change instead of a full documentation set. This behaviour comes from v1.3.0.

## US-114 — Handle a defect or incident without generating a full project

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — the skill must not overload small tasks | 2 SP — routing rule and evidence standard | — | Any |

**As a** developer maintaining a system, **I want** a bug fix or incident request to produce a focused plan or fix, with reproduction, root cause, the change, the original failing check and its result, **so that** I get help without a new set of project documents.

```gherkin
Scenario: AC-114-01 Plan for a defect
  Given an existing repository and "fix the double counting when an import is retried"
  When the skill handles the request
  Then it produces a focused plan with one acceptance example per rule
  And it creates no charter, backlog or architecture documents

Scenario: AC-114-02 Existing tracker
  Given the team tracks work in issues
  When the skill records the defect
  Then it uses the existing issue instead of a new document

Scenario: AC-114-03 Fix not executed
  Given the developer asked only for a plan
  When the skill answers
  Then it does not claim the fix is implemented or tested
```

## US-115 — Add a feature to an existing codebase reusing its records

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Should — consistent evolution | 2 SP — reuse rules | US-05 | Any |

**As a** developer of an existing product, **I want** a new feature to refine or add only the affected stories, requirements, design and tests, following the project's existing conventions, **so that** the documentation stays consistent without being rewritten.

```gherkin
Scenario: AC-115-01 Existing records reused
  Given a project with stories HU-01 to HU-40 in Spanish
  When the developer asks for a new feature
  Then the skill adds HU-41 in the same format and updates the matrix

Scenario: AC-115-02 Compatibility
  Given a public API used by mobile clients
  When the feature changes a response
  Then the skill identifies the affected consumers and proposes a compatible change

Scenario: AC-115-03 Project without records
  Given an existing codebase without any documentation
  When a feature is requested
  Then the skill documents only the feature and offers to create the rest later
```
