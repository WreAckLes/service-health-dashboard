# Service Health Dashboard — Mission

## Mission
Make service-health information easier to inspect and understand through a focused operational dashboard.

## Problem
Teams need a clear way to review service metrics and recognise changes in service behaviour. This project provides a local foundation for viewing imported health data.

## Intended users
Developers, students and small technical teams learning to inspect service-health metrics.

## Product principles
- Present metrics clearly and consistently.
- Make data origin and limitations visible.
- Prefer dependable, explainable measurements.
- Separate a local demonstration from production monitoring.

## Current baseline
The repository contains a Django/Python application using SQLite, CSV metrics ingestion, a dashboard, sample data, a /health/ endpoint and an /api/metrics/ endpoint. Live telemetry, alerting and dependency-readiness checks are not established in the current baseline.

## Success
A reliable dashboard with documented metric definitions, validated ingestion, meaningful health indicators and tested operational behaviour.
