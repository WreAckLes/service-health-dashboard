# Service Health Dashboard

A small Django application for importing service metrics from CSV, displaying a dashboard, and exposing recent records through a JSON endpoint. It is a local functional MVP, not a production monitoring or alerting service.

## Implemented functionality

- Django dashboard route at `/`.
- Process health response at `/health/` (`{"status":"ok"}`).
- JSON metrics response at `/api/metrics/`, limited to the latest 100 records, with a derived healthy/degraded status.
- `ingest_metrics` management command that validates CSV fields and timestamps and upserts records by service and timestamp.
- A sample CSV whose values are illustrative.

The code does not currently implement event ingestion over an HTTP API, alert delivery/history, external monitoring integrations, authentication for metrics, or deployment configuration.

## Technology

- Python 3.12 in the current CI workflow; Django 5.2.x range from `requirements.txt`.
- SQLite is configured for local development.
- Django templates, ORM, and management commands.
- GitHub Actions runs Django system checks and the test suite on pushes and pull requests.

## Local setup

Requirements: Python 3.12 (or a compatible supported Python version) and pip.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The default settings use SQLite and a development-only secret key; do not expose this configuration as a public deployment.

### Environment settings

| Variable | Use |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key; set a unique secret outside local development. |
| `DJANGO_DEBUG` | Defaults to `True`; set to `False` outside local development. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names when `DJANGO_DEBUG=False`. |

These are names from the current settings module, not values to commit. There is no production deployment guide or PostgreSQL configuration yet.

## Import sample metrics

```sh
python manage.py ingest_metrics sample_metrics.csv
```

Required CSV columns: `service,recorded_at,request_count,error_count,latency_ms`. Timestamps must include a timezone. Counts and latency must be non-negative, and `error_count` cannot exceed `request_count`. Imports update an existing row for the same service and timestamp.

## API

`GET /api/metrics/` returns an object with `count` and `results`. Each result includes `service`, `recorded_at`, request/error counts, derived `error_rate`, `latency_ms`, and a simple `status`. `GET /health/` is a process-level health response, not a dependency/readiness check. No authentication or API schema is currently configured.

## Tests and checks

```sh
python manage.py check
python manage.py test
```

The current suite covers dashboard rendering, the health response, and a degraded status case. CSV edge cases and wider API behavior are not yet covered. CI does not test a production deployment.

## Architecture

See [architecture notes](docs/architecture/current-state.md) for the application flow. No live demo or deployed environment has been verified.

## Roadmap

1. Add tests for CSV validation, duplicate imports, API limits, and status edge cases.
2. Decide and implement ingestion-run observability and alert semantics.
3. Add production settings and database/deployment configuration only when an actual target environment is selected.
4. Document and verify operational behavior before describing this as a production monitoring service.

## Screenshots

No genuine screenshots are currently committed. See the [capture checklist](docs/screenshots/README.md).

## Contributing, security, and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). No license file is present in the current repository; reuse terms are not stated.
