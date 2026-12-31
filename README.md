# ColdTrace
Storage cost dashboard for AI teams (prototype with synthetic data).

## Features
- 12-month storage cost chart
- Safe-to-delete scoring
- Duplicate file API
- PostgreSQL schema with 16 tables

## Run
    docker compose up -d
Dashboard: http://localhost:8000
API docs: http://localhost:8000/docs

## Planned
Real storage scan, cleanup pull requests, training cost estimator.
