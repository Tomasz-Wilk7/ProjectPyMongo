# Copilot instructions

## Commands
- Install dependencies (uv): `uv sync`
- Run dev server: `uv run python manage.py runserver`
- Run all tests: `uv run python manage.py test`
- Run a single test: `uv run python manage.py test PyMongoApp.tests.TestClass.test_method`

## Architecture
- Django project config lives in `projektpymongodjango/` (settings, root URLs, ASGI/WSGI). Root `urls.py` currently only wires the admin route.
- The only app is `PyMongoApp/`; `views.py` defines `index`, which renders `index.html` (extending `base.html`) from the project-level `templates/` directory and creates a module-level `DB` via `get_database()`.
- MongoDB access is direct via `pymongo` in `PyMongoApp/get_mongodb.py`, which returns the `Projekt_PyMongo` database from a local MongoDB instance.
- Django’s default DB is SQLite (`db.sqlite3`), and `PyMongoApp/models.py` does not define any models yet.

## Project requirements (MongoDB interface)
- Provide UI or endpoints to add 10 documents to each target collection.
- Display the contents of individual collections with an option to limit the number of returned documents.
- Include 6 example find queries that filter documents by specified criteria.
- Include 6 example update operations that modify documents matching specified criteria.
- Include 3 example delete operations that remove documents matching specified criteria.

## Conventions
- Templates are project-level; `index.html` extends `base.html`, and `settings.py` includes `BASE_DIR / "templates"` in `TEMPLATES["DIRS"]`.
- Keep the app registration consistent with `PyMongoApp.apps.PymongoappConfig` in `INSTALLED_APPS`.
- Python 3.14 is required and dependencies are tracked in `pyproject.toml` with a `uv.lock` lockfile.
