# pr-playground

Demo target repository for **Patchter** (https://github.com/TDSxJONEY/patchter),
the autonomous PR-review agent.

## What this repo is for

Patchter is verified against real pull requests opened here. The branch
`patchter-demo/buggy-pr` contains deliberately flawed sample code (`app/calc.py`,
`app/report.py`) exercising the agent's detection paths:

- `eval()` on dynamic input (security)
- bare `except:` (maintainability)
- mutable default argument (correctness)
- silently swallowed exception (maintainability)
- TODO/FIXME markers (maintainability)
- lockfile/asset files (denylist handling)

## Normal flow

1. Push a branch and open a pull request against `main`.
2. Patchter reviews it: plan -> fetch PR -> fetch contents -> static analysis -> synthesis.
3. The review lands as a single sticky comment on the PR; `report.json` /
   `report.md` / `trace.jsonl` are attached as Actions artifacts.

## Local-only notes

Never put API keys in this repository. Keys live in the engine repository's
local gitignored `.env` and in repository secrets for Actions runs.