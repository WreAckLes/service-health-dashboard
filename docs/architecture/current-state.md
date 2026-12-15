# Current architecture

```mermaid
flowchart LR
  USER[Browser or API client] --> URLS[Django URL routing]
  URLS --> DASH[Dashboard view and template]
  URLS --> HEALTH[Health JSON view]
  URLS --> METRICS[Metrics JSON view]
  CSV[CSV file] --> CMD[ingest_metrics management command]
  CMD --> VALIDATE[Column, timestamp, and count validation]
  VALIDATE --> ORM[Django ORM]
  METRICS --> ORM
  ORM --> DB[(SQLite configured locally)]
  DASH --> TEMPLATE[metrics/dashboard.html]
```

## Boundaries

- The CSV management command is the current ingestion path; no HTTP event-ingestion endpoint is implemented in the inspected source.
- Django is configured for SQLite. PostgreSQL is not configured in the current tree.
- `/health/` reports a static process response; it does not check the database or other dependencies.
- The metrics route has no authentication or pagination beyond a fixed latest-100-record slice.
- No deployment architecture has been verified.
