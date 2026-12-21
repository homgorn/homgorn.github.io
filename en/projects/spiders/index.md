# Spiders

> Spiders is a set of Scrapy spiders for downloading news. Each spider subclasses a base class and declares XPath paths to the article title, date, text, topics and authors, as well as to social repost counters, likes, views and comment counts. It is run with scrapy crawl plus a date argument that bounds how far the crawl goes, logs can be written to a file, and a new spider is written by copying an existing one.

- Canonical URL: https://homgorn.github.io/en/projects/spiders/
- Repository: https://github.com/homgorn/Spiders
- Language: Python
- License: GPL-3.0
- Footprint: 61 KB
- Updated: 2025-12-27
- Category: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers
- Category Hub: https://homgorn.github.io/en/category/data-scraping-kg/
- Tags: Python, GPL-3.0 copyleft

## How It Helps
It suits anyone collecting news from specific sites: you do not write a parser from scratch, only the paths for a new source. A single output format also makes downstream processing and aggregation easier.

## Commercial Model
GPL-3.0 requires publishing derivatives with full source, so modified versions of this code can only be sold together with their sources. The practical work is writing spiders for a client's specific sources and keeping them working.

## Offer & Turnaround
Upstream sources are handed over under GPL-3.0 with attribution; what is paid for is writing and maintaining spiders for a client's sources.

## Scope & Limitations
This is the upstream README, not the fork, and its documentation is in Russian. The GPL-3.0 licence obliges you to release any derivative under GPL with full source, and because every site is described by hand-written XPath paths, a change in a source's markup means editing those paths; the project is small and few new spiders appear.

## Quickstart
```bash
git clone https://github.com/homgorn/Spiders.git
cd Spiders
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can Spiders be used legally in commercial work?** License GPL-3.0: source modifications must preserve copyleft terms. Commercial offering covers setup, DevOps hardening, and custom integrations.
- **What deliverables and timeline apply to Spiders?** Upstream sources are handed over under GPL-3.0 with attribution; what is paid for is writing and maintaining spiders for a client's sources.
- **What runtime stack and dependencies does Spiders use?** Primary language: Python. Taxonomy: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers. Verified code footprint: 61 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for Spiders?** Deployed on your VPS/Cloudflare/Docker environment upon request. This is the upstream README, not the fork, and its documentation is in Russian. The GPL-3.0 licence obliges you to release any derivative under GPL with full source, and because every site is described by hand-written XPath paths, a change in a source's markup means editing those paths; the project is small and few new spiders appear.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
