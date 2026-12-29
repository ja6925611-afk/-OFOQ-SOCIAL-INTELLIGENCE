# Cipher387 OSINT catalogue integration

## What this integration is
This change adds a curated, machine-readable registry of selected YouTube, Facebook and keyword-trend resources from [cipher387/osint_stuff_tool_collection](https://github.com/cipher387/osint_stuff_tool_collection). It is an integration layer for discovery and operator workflows, not a claim that every third-party service has an API or that automated collection is already running.

## Files
- `integrations/osint/catalog.json`: structured tool registry with categories, URLs, usage modes, capability notes and cost-verification flags.
- `docs/OSINT-TOOLS-REFERENCE.md`: existing human-readable research reference.
- `docs/OSINT-INTEGRATION.md`: this integration contract.

## Intended workflow for Ofoq trend research
1. Discover candidate topics with Google Trends, Yandex Wordstat and keyword suggestion sources.
2. Find public YouTube videos/channels and Facebook public posts using the listed search portals.
3. Collect only fields that are publicly available and permitted by the relevant platform/service: source URL, publication time, public view/reaction/comment/share counts and topic labels.
4. Normalize timestamps and language; deduplicate by canonical URL.
5. Calculate comparable engagement velocity only when publication time and counts are present. Label estimates as estimates; never treat raw views as proof of a trend.
6. Require repeated signals across multiple independent sources before marking a topic as a strong trend.
7. Produce a source-linked report and convert patterns into original Ofoq concepts. Do not copy another creator's footage, script, identity or branding.

## Connector contract for future adapters
An automated adapter must implement:
- `discover(query, since, until, locale)`
- `fetch_public_item(url)`
- `normalize(record)`
- `health_check()`

Normalized records should include `platform`, `source_url`, `external_id` (if public), `published_at`, `captured_at`, `text`, `views`, `likes`, `comments`, `shares`, `language`, and `collection_method`. Unknown values must remain null, not be guessed. Every record must preserve source URL and capture time.

## Integration status
- [x] Curated tool registry added.
- [x] YouTube discovery/transcript/comment resources catalogued.
- [x] Facebook public-search/posts/comments and Meta Ads Library resources catalogued.
- [x] Keyword/trend resources catalogued.
- [ ] Live API adapters implemented.
- [ ] Scheduled collection and retry queue implemented.
- [ ] Database persistence, audit events and export endpoints implemented.
- [ ] Automated tests and live-source health checks implemented.

No live Facebook or YouTube account connection is established by this change. No Facebook Page Insights access is claimed. No scraping job is enabled or scheduled.

## Cost and safety gates
- The catalogue does not label a service as free unless that status is explicitly verified; entries marked `verify_before_use` or `paid_or_quota_check_required` must be checked before use.
- Apify entries are not activated. Confirm current pricing and obtain operator approval before any paid run.
- Use official public portals or documented APIs where possible. Do not bypass login, privacy settings, rate limits, CAPTCHAs or access controls.
- Do not collect private messages, private-group content, credentials, session cookies or sensitive personal data.
- Keep API tokens in environment variables/secrets storage; never commit them.
- Do not automatically publish to any Ofoq account. Reports and creative drafts remain for human review.

## Upstream attribution and licensing
The upstream repository currently advertises GPL-3.0 for its repository. This project stores a curated factual registry and links rather than copying its source README wholesale. Individual linked services and software have their own terms and licenses; verify each before installation, redistribution or commercial use. Upstream: https://github.com/cipher387/osint_stuff_tool_collection
