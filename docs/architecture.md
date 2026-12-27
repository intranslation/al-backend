# Architecture

**Status:** proposed. The code still uses the single `caminhu` app and hasn't been moved yet.

We use Django and DRF the standard way, with one change: business logic lives in use cases, not in views, serializers or models.

## Folder structure

One Django app per business area:

```
admin/                      project settings and root URLs
users/
    models.py
    migrations/
calendars/
    models.py               data and database constraints
    migrations/
    use_cases/
        create_calendar.py  one operation per file
    queries.py              reusable reads
    serializers.py          input format and output
    views.py                HTTP controllers
    urls.py
payments/
    ...                     same layout
tests/
    factories.py
    calendars/
        test_create_calendar.py
        test_api.py
```

Create a file only when the feature needs it. An app with no endpoints has no `views.py`.

## What goes where

| Layer | Does | Doesn't |
|---|---|---|
| `views.py` | Authentication, permissions, calling a use case, building the response | Contain business rules |
| `serializers.py` | Check input format, shape output | Contain business rules or override `save()` with logic |
| `use_cases/` | Apply business rules, write data, control the transaction | Know about requests, responses or serializers |
| `queries.py` | Reads that are reused or not trivial | Change data |
| `models.py` | Fields, relations, constraints | Coordinate work across models |

Calls go one way: `views` → `use_cases` / `queries` → `models`.

## Use cases

- One public function per file, named after the action: `create_calendar`, `confirm_booking`.
- Keyword-only, typed arguments. Pass `owner`, never `request`.
- Use the Django ORM directly.
- Use `transaction.atomic` when there is more than one write.
- Raise an error when a rule is broken. The view layer turns it into an HTTP response.

```python
def create_calendar(*, owner: User, name: str, start_date: date, end_date: date) -> Calendar:
    if end_date < start_date:
        raise ValidationError({"end_date": "End date can't be before the start date."})
    return Calendar.objects.create(owner=owner, name=name, start_date=start_date, end_date=end_date)
```

Every write goes through a use case, even a simple one, so there is only one place to look. Simple reads can use the ORM from the view.

## No repositories

The Django ORM already does that job. A repository on top would hide useful features such as `select_related`, add a file per model, and mainly pay off if we replaced the ORM, which we don't plan to do. Reusable reads go in `queries.py`.

## Apps

- Create an app for a business area, not for every model. Models that always change together belong in the same app.
- Use plural names. An app called `calendar` would clash with Python's own `calendar` module.
- An app may use another app's models, use cases and queries, but never its views or serializers.
- Avoid two apps that import each other. If that happens, they may be one app, or the logic belongs in the app that starts the action.
- Choose a model's app carefully. Moving a model with data to another app is hard.

## Tests

- **Use cases:** test every business rule here, by calling the function directly.
- **API:** test permissions, input errors and the response. Don't repeat every rule.
