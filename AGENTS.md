# AGENTS.md

API for **agenda-feita**: service bookings between customers and shopkeepers.

## Stack
- Python >= 3.13, managed with `uv` (`pyproject.toml`, `uv.lock`)
- Django + Django REST Framework
- `drf-yasg` for Swagger documentation (`/swagger/`)
- SQLite in development (`db.sqlite3`, not versioned)

## Structure
- `admin/`: project configuration package (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- `caminhu/`: main app (models, views, admin)
- `manage.py`: Django command entry point

## Commands
- Install dependencies: `uv sync`
- Development server: `uv run python manage.py runserver`
- Create migrations: `uv run python manage.py makemigrations`
- Apply migrations: `uv run python manage.py migrate`
- Project check: `uv run python manage.py check`
- Tests: `uv run python manage.py test`

## Quality checks
Auto-fix first:
- `uv run ruff check . --fix`
- `uv run ruff format .`

Work is not done until all of these pass:
- `uv run ruff check .`
- `uv run ruff format --check .`
- `uv run mypy .`

Fix the code instead of silencing errors. Ask before loosening any rule in `pyproject.toml`. If a check fails or you need an exception, read `docs/quality.md`.

## Domain (`caminhu/models.py`)
- `User`: `AbstractUser`, `AUTH_USER_MODEL = "caminhu.User"`
- The booking models were removed for now and will be redesigned with English names.

## Conventions
- Write code, documentation, comments and docstrings in English, including model and field names.
- `AUTH_USER_MODEL` is customized. Never import `django.contrib.auth.models.User`; use `get_user_model()` or `settings.AUTH_USER_MODEL`.
- Every model change comes with its migration.
- Don't commit `db.sqlite3`, `.env` or credentials.

## Open items
- Initial migrations not generated yet. The old `db.sqlite3` was created with the default `User` and needs to be recreated.
- Define the DRF configuration (`REST_FRAMEWORK`): authentication, permissions and pagination.
- Redesign the booking models. The open questions are in `docs/harness.md`.
