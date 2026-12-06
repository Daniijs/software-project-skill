# software-project

English · [Español](README.es.md)

A portable skill for taking a software idea through to a verifiable release, or continuing work in an existing repository. Use it with applications, libraries, services, command-line tools and automations. It adapts the process to the size and risk of the change.

| Edition | Instructions and resources | Download |
| --- | --- | --- |
| English | [Browse English skill](en/software-project/SKILL.md) | [English ZIP](https://github.com/Daniijs/software-project-skill/releases/latest/download/software-project-en.zip) |
| Español | [Ver la skill en español](software-project/SKILL.md) | [ZIP en español](https://github.com/Daniijs/software-project-skill/releases/latest/download/software-project-es.zip) |

## Use

Pick one edition. Both archives contain a folder named `software-project` with the same skill identifier. Each includes its own guides and templates. The skill has no runtime dependencies or required external accounts.

- **Claude Code** — copy the folder into your project's `.claude/skills/`.
- **Codex** — copy it into your project's `.agents/skills/`.
- **Other assistants, including Antigravity and ChatGPT** — use the folder or ZIP if your environment supports importing skills. In a chat with file access, attach the extracted files and ask the assistant to follow SKILL.md and consult the linked references as needed.
- If the assistant can already read this repository, point it to the entry file for your chosen edition in the table above.

## Try it

- “I need a tool to organize photos. Define the first increment I can test on a sample directory.” Look for a reversible trial using sample files.
- “Add cancellation to this booking service. Read the existing rules and tests first.” Check who can cancel, which state gets saved and what happens if the request is repeated.
- “Our health check passes but customers cannot complete a purchase. Help diagnose the failure and verify recovery.” Look for evidence from the purchase flow itself.

A request for a plan should result in planning. To propose an improvement, open an issue or pull request with a reproducible situation and the decision the assistant should handle better. When changing guidance, update both editions. MIT licensed.
