# Architecture

## Initial service boundaries

- **API:** FastAPI exposes health, configuration, source-management, and reporting endpoints.
- **Database:** PostgreSQL stores source registrations, collection metadata, normalized public posts, analysis results, and audit events.
- **Workers:** Celery workers process scheduled ingestion and analytics jobs asynchronously.
- **Queue/cache:** Redis brokers jobs and may cache short-lived derived data.
- **Frontend:** Arabic RTL dashboard consumes the API; English can be offered as a secondary locale.

## Collection safety

Collection must be opt-in per source, limited to public or explicitly authorized material, rate-limited, and auditable. The initial configuration disables Telegram collection. Do not implement private-chat access, access-control bypass, credential/session extraction, deanonymization, or sensitive-person profiling.

## Reliability

Jobs should be idempotent, deduplicated, retried with bounded backoff, and recorded with status and timestamps. Persist source and job state in PostgreSQL; Redis is not the system of record.

## Secrets and retention

Use environment variables or a secret manager. Never commit real credentials. Apply configurable retention and deletion workflows, and avoid storing unnecessary personal data.
