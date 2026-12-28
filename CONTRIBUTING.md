# Contributing

Thanks for helping improve Service Health Dashboard.

## Start here
Read MISSION.md, ROADMAP.md and ARCHITECTURE.md. Review existing issues and understand the metric definitions before changing ingestion or dashboard behaviour.

## Data and reliability
- Validate all imported files and metric values.
- Document units, timestamps, thresholds and assumptions.
- Never present sample data as live telemetry.
- Keep liveness and dependency readiness distinct.
- Avoid committing credentials, production metrics or sensitive operational data.

## Code quality
- Follow existing Python and Django conventions.
- Add tests for ingestion, API responses and health-state logic.
- Handle malformed files and unavailable data safely.
- Keep migrations and configuration documented.

## Pull requests
Explain the operational problem, describe changed metrics or endpoints, link the issue, and list test commands and actual outcomes. Include screenshots for dashboard changes.

## Documentation
Update the relevant Markdown files when metric definitions, endpoints, setup, storage or operational behaviour changes.
