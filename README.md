# Service Health Dashboard

A small service-reliability dashboard foundation with a Python data-ingestion path. The focus is dependable ingestion, validated metrics, and transparent service status.

## Stack
- Django + Python
- SQLite for local development; PostgreSQL is planned for deployment
- CSV ingestion command for repeatable metric imports

## Run locally
```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `/` for the dashboard, `/health/` for the process check, and `/api/metrics/` for the latest ingested records.

## Import sample metrics
```sh
python manage.py ingest_metrics sample_metrics.csv
```

The CSV must contain `service,recorded_at,request_count,error_count,latency_ms`. Timestamps must include a timezone. The sample values are illustrative. Configure `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False` before any non-local deployment.
