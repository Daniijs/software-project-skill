## US-NN — <Title>

- Epic: E-NN <name>
- Status: proposed | ready | in progress | in review | done | removed
- Priority: Must | Should | Could | Won't — <reason>
- Estimate: <1, 2, 3, 5 or 8> — <rationale> (13 or more must be split; unknown → spike SP-NN)
- Dependencies: <US-NN or "none">
- Related rules and requirements: <BR-NN, FR-NN, IR-NN, NFR-NN or "pending F3">
- Source: <minutes NN | A-NN | document>

**As** <specific role>, **I want** <capability>, **so that** <observable benefit>.

### Acceptance criteria

```gherkin
Scenario: AC-NN-01 <main path>
  Given <context>
  When <action>
  Then <observable result>

Scenario: AC-NN-02 <limit or boundary>
  Given <context>
  When <action>
  Then <observable result>

Scenario: AC-NN-03 <failure or abuse>
  Given <context>
  When <action>
  Then <observable result>
```

Links: screens <SCR-NN>, design <diagram>, pull request <link>, tests <names> (pending until each phase fills them).
