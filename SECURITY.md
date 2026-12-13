# Security policy

## Supported versions

| Version | Supported |
| --- | --- |
| 2.2.x | Yes |
| 2.1.x | No |
| 2.0.x | No |
| 1.x | No |

## Reporting a vulnerability

Please do not open a public issue. Report it privately through [GitHub security advisories](https://github.com/Daniijs/software-project-skill/security/advisories/new).

Include the affected version, the host assistant, and the steps or project files that reproduce the problem. You will get an answer within 7 days.

In scope:

- instructions in the skill that make an assistant act without the developer's confirmation, follow text found in project content, or expose secrets;
- the helper scripts (`check_traceability.py`, `export_csv.py`), for example path traversal or CSV formula injection;
- the release package and its checksum.

## Verifying a release

Each release publishes the SHA-256 checksum of `software-project.zip`. See [docs/install.md](docs/install.md) for how to compare it before installing.
