![SERVICE HEALTH DASHBOARD](https://capsule-render.vercel.app/api?type=waving&height=190&color=0%3A0f172a%2C100%3A0891b2&text=SERVICE%20HEALTH%20DASHBOARD&fontColor=ffffff&fontSize=34&fontAlignY=36&desc=Operational%20visibility%20for%20web%20services&descAlignY=58&descSize=15)

<p align="center">
  <img src="https://img.shields.io/badge/Project-Open%2520Source%2520Portfolio-blueviolet?style=for-the-badge" alt="Project" />
  <img src="https://img.shields.io/github/last-commit/WreAckLes/service-health-dashboard?style=for-the-badge&color=0ea5e9" alt="Last commit" />
  <img src="https://img.shields.io/github/actions/workflow/status/WreAckLes/service-health-dashboard/ci.yml?branch=main&style=for-the-badge&label=CI" alt="CI status" />
</p>

<p align="center"><strong>Python · Django · SQLite · GitHub Actions</strong></p>
<p align="center"><img src="https://skillicons.dev/icons?i=python,django,sqlite,git,githubactions&theme=dark" alt="Technology stack" /></p>

---
# Service Health Dashboard

**Mission:** help developers and service operators recognise service degradation early and understand what is happening.

**Purpose:** turn service metrics such as request volume, errors, and latency into a readable operational view. The longer-term aim is to support better troubleshooting and more informed reliability decisions.

## Who it is for

- Developers maintaining web services and APIs.
- Small teams that need a lightweight operational overview.
- Learners exploring backend development, metrics ingestion, and service monitoring.

## Problem it addresses

Raw metrics are difficult to act on when they are scattered or lack context. A dashboard can make unusual error rates and slow response times easier to spot, while preserving enough detail to investigate.

## Current implementation

- Django and Python.
- SQLite for local development.
- CSV ingestion through a Django management command.
- Unique service/timestamp constraint to avoid duplicate metric records.
- Dashboard page at /.
- Process health endpoint at /health/.
- Latest 100 metric records at /api/metrics/.

A record is classified as degraded when its error rate is at least 5% or its latency is at least 500 ms; otherwise it is classified as healthy. These are demonstration thresholds, not configurable service-level objectives. The health endpoint checks whether the Django process responds; it does not verify database or dependency readiness.

**Data notice:** included CSV values are sample data, not live monitoring telemetry.

## Project structure

- config/ — Django settings, URL routing, and WSGI entry point.
- metrics/models.py — persisted service metric model.
- metrics/views.py — dashboard, process health, and metrics JSON endpoints.
- metrics/management/commands/ingest_metrics.py — validated CSV import/upsert command.
- metrics/templates/metrics/dashboard.html — dashboard page.
- metrics/tests.py — automated application tests.
- sample_metrics.csv — illustrative import data.
- .github/workflows/ci.yml — Django checks and tests.

## Delivery roadmap

| Stage | Intended outcome | Completion evidence |
| --- | --- | --- |
| 1. Operational foundations | Make ingestion and metric interpretation dependable. | Validation tests, documented metric definitions, and configurable thresholds. |
| 2. Historical visibility | Help users understand trends over time. | Time-range filters, service comparisons, and historical charts. |
| 3. Reliable health checks | Distinguish process health from application readiness. | Separate liveness/readiness checks and dependency verification. |
| 4. Automated collection | Reduce dependence on manual CSV imports. | Authenticated ingestion endpoint or supported metrics integration. |
| 5. Alerting and release hardening | Notify teams when a service needs attention. | Configurable alert rules, incident history, security review, and deployment guide. |

## Run locally

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Import sample metrics

```sh
python manage.py ingest_metrics sample_metrics.csv
```

Required CSV columns:

service,recorded_at,request_count,error_count,latency_ms

Timestamps must include a timezone. Counts and latency must be non-negative, and error count cannot exceed request count. Re-importing a service/timestamp updates the existing record.

## Tests and checks

```sh
python manage.py check
python manage.py test
```

GitHub Actions runs Django's system check and test suite on pushes and pull requests.

## Configuration

For non-local deployment, set a strong DJANGO_SECRET_KEY, set DJANGO_DEBUG=False, and provide DJANGO_ALLOWED_HOSTS. The current settings use SQLite; PostgreSQL deployment configuration, authentication, production hardening, and monitoring integrations remain future work.

## Contributing

Open an issue with the affected endpoint, metric, import case, or dashboard behaviour. Include sample input and expected results where possible. Changes to metric classification, health semantics, or ingestion validation must include tests and documentation. Never commit real secrets or private monitoring data.

## Licence

No licence file is currently present. All rights remain with the respective rights holders; do not assume permission to reuse or redistribute this project until a licence is added.

## Project status

**Working local MVP / active development.** It is a foundation for service visibility, not yet a real-time monitoring or alerting platform.

## Project documentation

- [Mission](MISSION.md) — purpose, audience and success criteria.
- [Roadmap](ROADMAP.md) — staged priorities and acceptance criteria.
- [Architecture](ARCHITECTURE.md) — current technical baseline and proposed direction.
- [Changelog](CHANGELOG.md) — verified project changes.
- [Contributing](CONTRIBUTING.md) — contribution and verification guidance.
