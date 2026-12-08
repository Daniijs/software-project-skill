# Contributing

Thanks for helping improve `software-project`.

## Before you start

- Open an issue for anything larger than a typo, so the change can be agreed first.
- Changes to the instructions (`software-project/SKILL.md` and `references/`) change how assistants behave. Describe the request you tried, what the assistant did, and what you expected.

## Development

Requirements: Python 3.10 or later. The scripts use only the standard library.

```sh
python -m unittest discover -s tests -t tests
python -I tools/package_skill.py check
python -I software-project/scripts/check_traceability.py docs/requirements
```

CI runs the same checks on Ubuntu and Windows for every pull request. Line coverage of the scripts must stay at or above 80 percent.

## Pull requests

- Branch from `develop` and open the pull request against `develop`. `main` holds releases only.
- Use [Conventional Commits](https://www.conventionalcommits.org/) for commit messages (`feat:`, `fix:`, `docs:`, `test:`, `ci:`, `chore:`).
- Keep one change per pull request and fill in the template.
- Add or update tests for every change to a script.
- Add the change to the `Unreleased` section of [CHANGELOG.md](CHANGELOG.md).

## Releases

A release merges `develop` into `main`, tags `vX.Y.Z`, and publishes `software-project.zip` built with `python -I tools/package_skill.py build software-project.zip`, together with its SHA-256 checksum.
