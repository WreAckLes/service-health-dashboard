# Service Health Dashboard — Roadmap

## Stage 1 — Baseline and metric definitions
- [x] Record the existing Django, SQLite and CSV-based baseline.
- [ ] Define each displayed metric, unit and expected range.
- [ ] Verify current dashboard and endpoint behaviour.

**Exit criteria:** metrics and existing functionality are understandable and reproducible.

## Stage 2 — Ingestion reliability
- [ ] Validate CSV headers, types, timestamps and missing values.
- [ ] Define duplicate and malformed-row handling.
- [ ] Add clear ingestion results and error reporting.

## Stage 3 — Health model
- [ ] Define service-health states and thresholds.
- [ ] Distinguish application health from dependency readiness.
- [ ] Add tests for boundary conditions and unavailable data.

## Stage 4 — Monitoring capabilities
- [ ] Evaluate a live telemetry source and its operational requirements.
- [ ] Add time-window selection and historical trends if supported by the data.
- [ ] Design alerting only after thresholds and delivery channels are agreed.

## Stage 5 — Deployment and operations
- [ ] Document production configuration and database requirements.
- [ ] Add deployment health checks and operational logging.
- [ ] Establish release and maintenance procedures.

## Not yet delivered
Live telemetry, alert delivery and dependency readiness must not be described as implemented until built and tested.
