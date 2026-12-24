# Code quality checks

How to run the checks, and what to do when one fails. The rules themselves live in `pyproject.toml`; this page doesn't repeat them.

**Nothing enforces these checks yet.** They run only when someone runs them. Phase 3 of the [harness plan](harness.md) adds CI and branch protection.

## What each check catches

| Check | Catches |
|---|---|
| Ruff lint | Unused imports, likely bugs, naming, outdated syntax, Django mistakes |
| Ruff format | Inconsistent formatting |
| mypy (`strict`) | Missing annotations, wrong types, values that may be `None` |

They don't check whether the business rules are right. That needs tests.

## Run them

Fix what can be fixed automatically:

```
uv run ruff check . --fix
uv run ruff format .
```

Then confirm that everything passes, without changing any files:

```
uv run ruff check .
uv run ruff format --check .
uv run mypy .
```

Read the diff after `--fix`. It can remove an import you were about to use.

## When a check fails

1. Read the error code, such as `F401` or `no-untyped-def`. `uv run ruff rule F401` explains a Ruff rule.
2. Fix the code. Don't silence the error just to make the check pass.
3. If the tool is wrong, or the fix would make the code worse, add an exception as described below.

## Exceptions

Keep an exception to one line, name the exact code, and give the reason:

```python
value = untyped_call()  # type: ignore[no-untyped-call]  # library has no types
from .signals import handler  # noqa: F401  # imported to register the signal
```

Don't use:

- `# type: ignore` or `# noqa` without a code, because they also hide future errors
- `Any` or `cast()` just to silence mypy
- file-wide exceptions, such as `# ruff: noqa` or `# mypy: ignore-errors`

If mypy reports an unused `type: ignore`, delete the comment.

### Exceptions already in place

- **Migrations:** skipped by Ruff, and their mypy errors are ignored, because Django generates them.
- **`drf_yasg`:** has no type information, so mypy ignores its missing types. Code that uses it is still checked.

## Ask first

Get approval before you:

- turn off `strict` or any other mypy option
- ignore a Ruff rule or exclude more files
- add a mypy override for another package
- add, remove or replace a quality tool
