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

Open `/` for the dashboard, `/health/` for the process check, `/api/opportunities/` for the public opportunity feed, `/api/ingestions/` for recent import runs, and `/api/feed-health/` for feed freshness.

## Import sample metrics
```sh
python manage.py ingest_metrics sample_metrics.csv
```

The metrics CSV must contain `service,recorded_at,request_count,error_count,latency_ms`. Timestamps must include a timezone. Sample values are illustrative.

Import opportunity records with:
```sh
python manage.py ingest_opportunities sample_opportunities.csv
```

The opportunity CSV contract is documented by the header in `sample_opportunities.csv`. Stable `source_id` values make imports idempotent. Include the source name, an absolute HTTP(S) source URL, closing date with timezone when known, and `is_demo=true` for synthetic listings. Configure `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False` before any non-local deployment.

The read-only API allows same-origin requests and a strict origin allowlist configured with `DASHBOARD_CORS_ORIGINS` (comma-separated). For a deployed frontend, add only its exact HTTPS origin; CORS does not enable credentials or writes.
