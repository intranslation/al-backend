# AGENTS.md

API for **agenda-feita**: service bookings between customers and shopkeepers.

## Stack
- Python >= 3.13, managed with `uv` (`pyproject.toml`, `uv.lock`)
- Django + Django REST Framework
- `drf-yasg` for Swagger documentation (`/swagger/`)
- SQLite in development (`db.sqlite3`, not versioned)

## Structure
- `admin/`: project configuration package (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- `caminhu/`: main app
  - `views.py`: HTTP only (requests, responses, permissions)
  - `serializers.py`: input format and output
  - `services.py`: business rules, with no HTTP
  - `models.py`: data
- `scripts/`: project tooling, such as the check command
- `tests/`: tests, with test data built by `factories.py`
- `manage.py`: Django command entry point

## Commands
- Install dependencies: `uv sync`
- Install the git hooks, once per clone: `uv run pre-commit install`
- Configure the environment: copy `.env.example` to `.env` and set `SECRET_KEY`
- Development server: `uv run python manage.py runserver`
- Create migrations: `uv run python manage.py makemigrations`
- Apply migrations: `uv run python manage.py migrate`
- Project check: `uv run python manage.py check`
- Tests: `uv run pytest`

## Quality checks
Auto-fix first:
- `uv run ruff check . --fix`
- `uv run ruff format .`

Work is not done until this passes. It runs lint, format, types, the Django check, the migrations check and tests:
- `uv run python scripts/check.py`

Fix the code instead of silencing errors. Ask before loosening any rule in `pyproject.toml`. If a check fails or you need an exception, read `docs/quality.md`.

## Domain (`caminhu/models.py`)
- `User`: `AbstractUser`, `AUTH_USER_MODEL = "caminhu.User"`
- `Calendar` (sample): belongs to a `User`; has `name`, `start_date` and `end_date`
- The other booking models were removed for now and will be redesigned with English names.

## Conventions
- Write code, documentation and docstrings in English, including model and field names.
- Never write code comments. Use clear names, small functions and tests to explain the code. The only exception is a tool directive such as `# type: ignore[code]` or `# noqa: CODE`, following `docs/quality.md`.
- `AUTH_USER_MODEL` is customized. Never import `django.contrib.auth.models.User`; use `get_user_model()` or `settings.AUTH_USER_MODEL`.
- Every model change comes with its migration.
- Don't commit `db.sqlite3`, `.env` or credentials.

## Open items
- Define the DRF configuration (`REST_FRAMEWORK`): authentication, permissions and pagination.
- Redesign the booking models. The open questions are in `docs/harness.md`.
