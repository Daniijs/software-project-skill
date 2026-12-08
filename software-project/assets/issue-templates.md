<!-- Save each block as a file in .github/ISSUE_TEMPLATE/ -->

## story.yml

```yaml
name: User story
description: A capability for a role, with acceptance criteria
labels: [story]
body:
  - type: input
    id: role
    attributes: {label: As a (role)}
    validations: {required: true}
  - type: input
    id: capability
    attributes: {label: I want (capability)}
    validations: {required: true}
  - type: input
    id: benefit
    attributes: {label: So that (benefit)}
    validations: {required: true}
  - type: dropdown
    id: priority
    attributes: {label: Priority, options: [Must, Should, Could, Won't]}
  - type: textarea
    id: criteria
    attributes: {label: Acceptance criteria (Given / When / Then)}
    validations: {required: true}
```

## bug.yml

```yaml
name: Bug report
description: Something does not work as expected
labels: [bug]
body:
  - type: markdown
    attributes:
      value: "Do not paste passwords, tokens or personal data. Report security problems privately as SECURITY.md explains."
  - type: textarea
    id: steps
    attributes: {label: Steps to reproduce}
    validations: {required: true}
  - type: textarea
    id: expected
    attributes: {label: Expected result}
    validations: {required: true}
  - type: textarea
    id: actual
    attributes: {label: Actual result}
    validations: {required: true}
  - type: input
    id: version
    attributes: {label: Version}
  - type: input
    id: environment
    attributes: {label: Environment (system, browser, device)}
```
