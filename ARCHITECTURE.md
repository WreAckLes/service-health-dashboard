# Service Health Dashboard — Architecture

## Current verified shape
The project is a Python/Django application using SQLite. The documented baseline includes CSV metrics ingestion, sample data, a dashboard, /health/ and /api/metrics/ endpoints.

## Current data flow
CSV metrics are ingested into the application's local data workflow and presented through the Django dashboard and metrics API. The current baseline is not evidence of a live telemetry pipeline.

## Proposed target architecture
1. A defined source provides metrics through an agreed ingestion mechanism.
2. An ingestion layer validates timestamps, types and required fields.
3. A storage layer retains metric history using an appropriate database.
4. Django endpoints expose validated metric data.
5. The dashboard visualises service status and trends.
6. A separate readiness check evaluates required dependencies where configured.

## Decisions to confirm
- Metric schema, units and retention policy.
- CSV-only, push-based or pull-based ingestion.
- Production database and migration approach.
- Health thresholds and alert semantics.
- Authentication, access control and deployment environment.

## Reliability and security
Validate uploaded files, constrain file size and type, avoid exposing sensitive operational data, and distinguish liveness from readiness.

## Status
The target monitoring architecture is proposed. Live telemetry, alerting and dependency checks are not established in the current baseline.
