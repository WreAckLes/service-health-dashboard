# Contributing

## Workflow

- Open an issue or explain the problem and expected behavior in the pull request.
- Use a focused feature branch and pull request; do not push unreviewed changes directly to `main`.
- Keep changes aligned with the Django app and its current CSV-to-model workflow. Document any API or schema changes.

## Local checks

```sh
python -m pip install -r requirements.txt
python manage.py check
python manage.py test
```

Add or update focused tests for changed ingestion validation, model behavior, views, and API responses. Do not claim deployment behavior that has not been exercised.

## Security and dependencies

Never commit credentials, production telemetry, or real secrets. Review changes to settings and dependencies carefully. Production database and deployment choices are not yet configured in this repository.
