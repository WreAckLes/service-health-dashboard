# Service Health Dashboard

A Django-based service reliability dashboard foundation. It accepts timestamped service metrics from CSV, stores them, and exposes a JSON endpoint with a simple derived health classification.

## Current implementation

- Django and Python.
- SQLite for local development.
- CSV ingestion through a Django management command.
- Unique service/timestamp constraint to avoid duplicate metric records.
- Dashboard page at `/`.
- Process health endpoint at `/health/`.
- Latest 100 metric records at `/api/metrics/`.

The API derives a record status of `degraded` when its error rate is at least 5% or its latency is at least 500 ms; otherwise it returns `healthy`. These are demonstration thresholds, not configurable service-level objectives. The health endpoint currently checks that the Django process can respond; it does not perform a database or dependency readiness check.

## Run locally

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Import sample metrics

```sh
python manage.py ingest_metrics sample_metrics.csv
```

Required CSV columns:

`service,recorded_at,request_count,error_count,latency_ms`

Timestamps must include a timezone. Counts and latency must be non-negative, and error count cannot exceed request count. Re-importing a service/timestamp updates the existing record.

## Tests and checks

```sh
python manage.py check
python manage.py test
```

GitHub Actions runs Django's system check and test suite on pushes and pull requests.

## Configuration

For non-local deployment, set a strong `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=False`, and provide `DJANGO_ALLOWED_HOSTS`. The current settings use SQLite; PostgreSQL deployment configuration, production hardening, authentication, and monitoring integrations remain future work.

## Project status

**Working local MVP / active development.** The included CSV values are sample data, not live monitoring telemetry.
