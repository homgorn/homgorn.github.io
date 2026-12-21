# google-seo-automation

> Python automation suite for Google Analytics 4, Tag Manager, Search Console, Google Ads, and AI Overviews monitoring.

- Canonical URL: https://homgorn.github.io/en/projects/google-seo-automation/
- Repository: https://github.com/homgorn/google-seo-automation
- Language: Python
- License: MIT
- Footprint: 370 KB
- Updated: 2026-11-21
- Category: SEO, AEO, GEO & Growth / Technical SEO & Competitor Audits / Search Console & GA4 API Automation
- Category Hub: https://homgorn.github.io/en/category/seo-aeo-geo/
- Live Demo: https://github.com/homgorn/google-seo-automation
- Tags: Analytics and reporting, APIs and integrations, Process automation, Databases and storage, Python, MIT, LLM serving and local inference, Marketing and promotion, RAG and document search

## How It Helps
Automates recurring SEO reporting, indexing checks, and conversion analytics across Google marketing APIs.

## Commercial Model
MIT-licensed toolkit; services include custom setup, credential wiring, and automated SEO monitoring.

## Offer & Turnaround
Owned open-source project: installation, customization, and transfer available.

## Scope & Limitations
Requires authorized Google Search Console, GA4, and Tag Manager API access.

## Documentation Highlights
Automated Google Analytics 4, Google Tag Manager, Google Search Console,
Google Ads and AI Overviews (AEO) workflows over a self-updating internal
knowledge base of Google APIs, built from official machine-readable discovery
documents.
Status: knowledge base, tooling and 116 regression tests are operational.
GA4/GTM/GSC/Ads integrations are scaffolded and verified; live API calls
require credentials (see project/.env.example).
### What works
- 312 API endpoints extracted from 7 Google Discovery documents automatically
- Full-text search over the wiki (SQLite FTS5, zero external dependencies)
- Knowledge graph — 123 subject-predicate-object triples over 12 entities
- Multi-level indexes — Markdown, JSON, per-source, plus a machine-readable graph
- Change detection via SHA256 + changelog audit trail
- Freshness checks with a 14-day threshold and cron scheduling
- 116 regression tests covering 12 defects found during development
- 8 of 11 features verified (PASS); 3 blocked on external credentials only
- Mutation guard — Google Ads budgets and GTM publishing require explicit
ALLOWMUTATIONS=1
### Quick start
```
cd project # 1. Check environment and install dependencies ./init.sh # 2. Create / update database schema (idempotent, with migrations) python scripts/init_db.py # 3. Fetch fresh documentation from Google python scripts/sync_wiki.py --full # 4. Regenerate wiki indexes and the knowledge graph python scripts/wiki_index.py # 5. Verify everything is up to date python scripts/sync_wiki.py --check-freshness
```
syncwiki.py, wikiquery.py and wikiindex.py run on the Python 3.10+
standard library. No pip install is needed to read or sync the wiki.
### Using the wiki
```
python scripts/wiki_query.py stats # overview python scripts/wiki_query.py endpoints --source gtm # endpoints by source python scripts/wiki_query.py search "workspace tag" # full-text search python scripts/wiki_query.py endpoint workspaces.tags.create python scripts/wiki_query.py collisions --source ga4_admin # template collisions python scripts/wiki_query.py changes --limit 10 # change history
```
### API sources (measured 2026-10-12)
| Source | Discovery document | Endpoints |
| --- | --- | --- |
| Google Analytics Admin API v1alpha | analyticsadmin.googleapis.com | 166 |
| Google Tag Manager API v2 | tagmanager.googleapis.com | 106 |
| Google Business Profile API v1 | mybusinessbusinessinformation.googleapis.com | 15 |
| Google Analytics Data API v1beta | analyticsdata.googleapis.com | 11 |
| Google Search Console API v1 | searchconsole.googleapis.com | 11 |
| Google Indexing API v3 | indexing.googleapis.com | 2 |
| PageSpeed Insights API v5 | pagespeedonline.googleapis.com | 1 |
| Google Merchant API v1 | merchantapi.googleapis.com | 0 (no methods published) |
| Total |  | 312 |

## Quickstart
```bash
git clone https://github.com/homgorn/google-seo-automation.git
cd google-seo-automation
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can google-seo-automation be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to google-seo-automation?** Owned open-source project: installation, customization, and transfer available.
- **What runtime stack and dependencies does google-seo-automation use?** Primary language: Python. Taxonomy: SEO, AEO, GEO & Growth / Technical SEO & Competitor Audits / Search Console & GA4 API Automation. Verified code footprint: 370 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for google-seo-automation?** Live public deployment: https://github.com/homgorn/google-seo-automation. Requires authorized Google Search Console, GA4, and Tag Manager API access.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
