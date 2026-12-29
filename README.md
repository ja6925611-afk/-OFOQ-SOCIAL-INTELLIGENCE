# OFOQ Social Intelligence

Arabic-first social intelligence and Telegram analytics platform focused on lawful analysis of publicly accessible sources.

> This is an independent project. It does not modify or depend on OFOQ MOVIES.

## Goals

- Arabic RTL interface with optional English support.
- Register and monitor public Telegram channels and posts that the operator is authorized to access.
- Analyze keywords, topics, posting frequency, engagement signals, and public repost patterns.
- Produce source-linked reports and CSV/JSON exports.
- Run background jobs with retries, audit logs, and configurable retention.

## Research references

- [OSINT tools reference: YouTube, Facebook and trend discovery](docs/OSINT-TOOLS-REFERENCE.md) — curated links and a responsible workflow for public trend research.
- [Cipher387 OSINT catalogue integration](docs/OSINT-INTEGRATION.md) — integration scope, adapter contract, status and safety/cost gates.
- [Machine-readable OSINT tool catalogue](integrations/osint/catalog.json) — structured registry for selected YouTube, Facebook and keyword-trend resources.
- Original source: https://github.com/cipher387/osint_stuff_tool_collection

## Privacy and responsible use

- No account compromise, credential theft, session hijacking, or bypassing access controls.
- No access to private chats, private groups, protected content, or unauthorized deleted content.
- Minimize personal data; do not build sensitive personal profiles or attempt deanonymization.
- Respect Telegram terms, applicable law, rate limits, and source restrictions.
- Keep credentials in environment variables; never commit tokens, session files, or collected private data.

## Planned architecture

- API: Python and FastAPI
- Database: PostgreSQL with migrations
- Background processing: Celery and Redis
- Frontend: Arabic RTL web application
- Local development: Docker Compose

## Planned repository structure

```text
backend/       API, domain services, ingestion and analytics
frontend/      Arabic RTL dashboard
tests/         automated tests
docs/          architecture, setup, research references and operations
.env.example  documented environment variables (no secrets)
docker-compose.yml
```

## Roadmap

- [ ] Requirements and data model
- [ ] FastAPI application and configuration
- [ ] PostgreSQL schema and migrations
- [ ] Authentication and role-based access control
- [ ] Compliant public-source ingestion with rate limits
- [ ] Arabic text normalization and topic analytics
- [ ] Dashboard, audit trail, and CSV/JSON exports
- [ ] Automated tests and deployment documentation

## Current status

This README documents the intended foundation. Features are not considered implemented until code and tests demonstrate them. No live Telegram collection is claimed at this stage. The OSINT reference and catalogue are discovery integrations only. Live API adapters, scheduled collection, database persistence and trend monitoring are not implemented yet.

## License

No license has been selected. Until a license is added, standard copyright restrictions apply; do not assume reuse or commercial rights.
