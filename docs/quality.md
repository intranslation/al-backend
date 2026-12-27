# Code quality checks

How to run the checks, and what to do when one fails. The rules themselves live in `pyproject.toml`; this page doesn't repeat them.

## When they run

| When | What runs |
|---|---|
| Claude Code edits a Python file | Import sorting and formatting |
| Every commit (`pre-commit`) | Ruff and mypy |
| Every pull request and push to `main` (GitHub Actions) | Everything |

The commit hooks work only after `uv run pre-commit install`, and can be skipped. A failing pull request can still be merged until `main` is protected, in phase 4 of the [harness plan](harness.md).

## What each check catches

| Check | Catches |
|---|---|
| Ruff lint | Unused imports, likely bugs, naming, outdated syntax, Django mistakes |
| Ruff format | Inconsistent formatting |
| mypy (`strict`) | Missing annotations, wrong types, values that may be `None` |
| Django check | Broken settings, models or URLs |
| Migrations | Model changes without a migration |
| pytest | Behavior that doesn't match what the tests expect |

Ruff and mypy don't check whether the business rules are right. Only tests do, and only for the behavior they cover.

## Run them

Fix what can be fixed automatically:

```
uv run ruff check . --fix
uv run ruff format .
```

Then confirm that everything passes, without changing any files:

```
uv run python scripts/check.py
```

It runs every check, even after one fails, and shows the output of the ones that failed. If you have `make`, `make check` does the same.

If a commit hook changes a file, the commit stops. Review the change, `git add` it and commit again.

Read the diff after `--fix`. It can remove an import you were about to use.

## When a check fails

1. Read the error code, such as `F401` or `no-untyped-def`. `uv run ruff rule F401` explains a Ruff rule.
2. Fix the code. Don't silence the error just to make the check pass.
3. If the tool is wrong, or the fix would make the code worse, add an exception as described below.

## Exceptions

Keep an exception to one line and name the exact code. Code comments are not allowed, so give the reason in the commit message or pull request:

```python
value = untyped_call()  # type: ignore[no-untyped-call]
from .signals import handler  # noqa: F401
```

Don't use:

- `# type: ignore` or `# noqa` without a code, because they also hide future errors
- `Any` or `cast()` just to silence mypy
- file-wide exceptions, such as `# ruff: noqa` or `# mypy: ignore-errors`

If mypy reports an unused `type: ignore`, delete it.

### Exceptions already in place

- **Migrations:** skipped by Ruff, and their mypy errors are ignored, because Django generates them.
- **`drf_yasg`:** has no type information, so mypy ignores its missing types. Code that uses it is still checked.
- **`factory` (`factory-boy`):** only partly typed, so mypy allows calls to its untyped functions.

## Ask first

Get approval before you:

- turn off `strict` or any other mypy option
- ignore a Ruff rule or exclude more files
- add a mypy override for another package
- add, remove or replace a quality tool
