# Harness plan

The harness is the set of guides, checks and limits that lets agents (and people) work on this project safely.

**Principle:** the guide says what to do; the checks show when something is wrong. Whenever possible, turn a rule into an automatic check.

**Status:** in progress. The checklists below track what is done.

## Order of work

| Phase | Section | Done when |
|---|---|---|
| 0 | Working baseline | `uv sync`, `check` and `migrate` run on a clean clone |
| 1 | Code quality | Ruff and mypy pass with no errors |
| 2 | Tests | `uv run pytest` passes on a clean clone |
| 3 | Single check command | One command runs everything, locally and in CI |
| 4 | Safety limits | Critical actions are blocked or need confirmation |
| 5 | Project guide | `AGENTS.md` describes commands and structure that already exist |
| 6 | Code practices | There is a real endpoint to use as an example |

The guide and the practices come last because they should describe code that exists, not guesses.

## Phase 0: Working baseline

- [X] Install `uv` and create `.venv` with `uv sync`
- [X] Remove `db.sqlite3` from git, keeping the local file
- [X] Add `db.sqlite3` and `.env` to `.gitignore`
- [X] Move `SECRET_KEY` to an environment variable and generate a new one (the old one is in the git history)
- [X] Create `.env.example`
- [X] Settle the open decisions about the models
- [X] Generate the initial migrations and recreate the local database

## Phase 1: Code quality

- [X] Ruff for linting and formatting
- [X] mypy with `django-stubs` and `djangorestframework-stubs`
- [X] Confirm that the stubs support the Django version in use
- [X] Keep all configuration in `pyproject.toml`

See [Code quality checks](quality.md) for how to use them.

## Phase 2: Tests

- [X] pytest with `pytest-django`
- [X] Factories for the main models

## Phase 3: Single check command

One command, used by agents, people and CI:

1. Lint and formatting
2. Types
3. `manage.py check`
4. Missing migrations (`makemigrations --check --dry-run`)
5. Tests

- [X] Create the command (`uv run python scripts/check.py`)
- [X] Configure `pre-commit` to run Ruff and mypy on every commit, using the versions in `uv.lock`
- [X] Add `uv run pre-commit install` to the setup steps in `AGENTS.md`
- [X] Run it in GitHub Actions on every pull request
- [X] Claude Code hook that formats edited files

## Phase 4: Safety limits

Without approval, an agent must not:

- commit secrets, `.env` or databases
- delete or recreate the database
- edit migrations that have already been applied
- push directly to `main`
- add dependencies

- [ ] Configure permissions in `.claude/settings.json`
- [ ] Protect `main` on GitHub

## Phase 5: Project guide

- [ ] Update `AGENTS.md` with the architecture and final commands
- [ ] Define "done": the single check command passes and new behavior has a test
- [ ] List what needs confirmation first
- [ ] Make sure Claude Code and other agents read the same guide

## Phase 6: Code practices

- [ ] Build one complete booking endpoint as the reference
- [ ] Define where things live: validation, business rules, queries and permissions
- [ ] Reuse rule: look for existing code before creating something new

## Open decisions

The booking models were removed for now. The model questions below apply to their redesign.

- [ ] Development environment: Windows or WSL?
- [ ] Calendar start and end: dates only, or times too?
- [ ] Special dates (holidays, days off): JSON or a table?
- [ ] What are the payment method options?
- [ ] How is the length of a booking defined? This changes the time conflict rule.
- [ ] DRF authentication, default permissions and pagination
- [ ] Time zone and language: currently `UTC` and `en-us`

## Out of scope for now

Custom subagents, skills and per-folder guides. Add them only when an agent repeats the same mistake.
