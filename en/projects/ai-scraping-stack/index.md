# AI-Scraping-Stack

> You paste in a handful of competitor URLs and get back screenshots, a business read, a design audit and a generated website. Under the hood are ten scraping providers with cascade fallback: when one fails the next takes over, and a vision model reads the screenshots to work out what the competitor is actually doing.

- Canonical URL: https://homgorn.github.io/en/projects/ai-scraping-stack/
- Repository: https://github.com/homgorn/AI-Scraping-Stack
- Language: Python
- License: MIT
- Footprint: 272 KB
- Updated: 2026-09-10
- Category: AI & Autonomous Agents / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://homgorn.github.io/AI-Scraping-Stack/
- Tags: 3D and spatial data, AI agents and orchestration, APIs and integrations, Python, MIT, LLM serving and local inference, MCP and agent integration, Scraping and data collection, Web frameworks

## How It Helps
For an agency or freelancer who has to dissect three competitors tonight and would rather hand the client a working page than a slide deck. There is a near-zero-cost mode: Jina plus a local Ollama model and the free OpenRouter tier.

## Commercial Model
I sell it as a service: a niche teardown plus a first working version of the site on this base, after which the client takes it forward. The MIT licence lets me hand the source over and reuse it in my own builds.

## Offer & Turnaround
I dissect a niche and build the teardown with a landing page in 3–5 days. refertur.net@gmail.com

## Scope & Limitations
The repo is new — there are no public deployments and no load numbers to point at — so a human still has to review the generated code and copy. It needs at least one paid provider key or a local Ollama model.

## Documentation Highlights
6-layer intelligent web intelligence platform — Scrape, Analyze, Synthesize, See.
### What is it?
AI Scraping Stack transforms competitor URLs into structured intelligence and ready-made code.
```
Input: competitor URLs Output: screenshots + business analysis + design audit + generated website
```
### Architecture (6 Layers)
```
┌─────────────────────────────────────────────────┐ │ L6: MCP Server → AI agents call as tools │ │ L5: Dashboard → Human controls via UI │ │ L4: API Gateway → FastAPI REST + SSE │ │ L3: Intelligence → LLM Router + Vision (VLM) │ │ L2: Synthesis → Multi-agent: N URLs → site │ │ L1: Provider Router→ 10+ providers, cascade │ └─────────────────────────────────────────────────┘
```
### Key Features
- 10+ Scraping Providers — Jina, Scrapling, Crawl4AI, ScraperAPI, Firecrawl, ZenRows, Scrapingdog, ScrapeGraphAI
- Cascade Fallback — if one provider fails, the next takes over automatically
- Multi-Agent Synthesis — Extractor → Ranker → Researcher → Architect → Coder
- Visual Intelligence — Screenshots analyzed by VLM (businessintel, designaudit, competitoranalysis)
- Zero-Cost Mode — Everything works free: Jina + Ollama + OpenRouter free tier
- MCP Integration — AI agents scrape directly from Claude/Cursor
### Quick Start
```
# 1. Install git clone https://github.com/homgorn/ai-scraping-stack.git cd ai-scraping-stack pip install -r requirements.txt scrapling install ollama pull llama3.2 # 2. Configure cp .env.example .env # Edit .env with your keys # 3. Run uvicorn api:app --reload --port 8100 # Open landing.html in browser
```
### API Endpoints
| Method | Endpoint | Description |
| --- | --- | --- |
| POST | /scrape | Single URL scrape + LLM analysis |
| POST | /scrape/bulk | N URLs parallel |
| POST | /analyze | Raw text → LLM analysis |
| POST | /synthesize | N URLs → website code |
| POST | /screenshot | Capture screenshot |
| POST | /screenshot/audit | Full visual audit |
| POST | /vision/analyze | VLM screenshot analysis |
| GET | /sitemap | Discover site structure |
| GET | /history | Scrape history |
| GET | /stats | Aggregate statistics |
### Provider Strategies
| Strategy | Providers | Cost |
| --- | --- | --- |
| free | Jina → Crawl4AI | $0 |
| smart | Jina → Scrapling → Crawl4AI → ScraperAPI | $0→paid |
| stealth | Scrapling Stealth → Scrapingdog → ScraperAPI | $0→paid |
| premium | Firecrawl → Crawl4AI | $0.002/page |
### Vision Tasks
| Task | Output | Use Case |
| --- | --- | --- |
| businessintel | JSON: company, audience, pricing | Competitor research |
| designaudit | UX analysis: hierarchy, colors | Design inspiration |
| competitoranalysis | JSON: USPs, pricing tier | Market analysis |
| techstack | JSON: framework, UI library | Tech research |
### Docs
- USAGE.md — Complete user guide (English)
- CONTEXTMAP.md — Full system map
- AGENT.md — AI agent context
- ROADMAP.md — Development roadmap
- skills/ — Automation playbooks
- DEPLOYRAILWAY.md — Deploy to Railway
- DEPLOYTIMEWEB.md — Deploy to Timeweb Cloud
- DEPLOYSHAREDHOSTING.md — Deploy frontend to shared hosting

## Backed Client Services
- Single-purpose agent (2–4 tools) with basic evals ($400–$600)
- Provider fallback and cascade layer ($400–$700)
- MCP tool-surface audit and reduction ($320–$560)
- Agentic web-intelligence pipeline (URL to insight to HTML) ($600–$1 100)
- Screenshot analysis with vision-language models ($280–$500)
- Public multi-tenant MCP server for a SaaS product ($4 500–$8 000)

## Quickstart
```bash
git clone https://github.com/homgorn/AI-Scraping-Stack.git
cd AI-Scraping-Stack
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can AI-Scraping-Stack be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to AI-Scraping-Stack?** I dissect a niche and build the teardown with a landing page in 3–5 days. refertur.net@gmail.com
- **What runtime stack and dependencies does AI-Scraping-Stack use?** Primary language: Python. Taxonomy: AI & Autonomous Agents / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters. Verified code footprint: 272 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for AI-Scraping-Stack?** Live public deployment: https://homgorn.github.io/AI-Scraping-Stack/. The repo is new — there are no public deployments and no load numbers to point at — so a human still has to review the generated code and copy. It needs at least one paid provider key or a local Ollama model.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
