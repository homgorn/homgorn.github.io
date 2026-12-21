# Стек структурированного веб-парсинга для ИИ

> Извлечение данных из веба в чистый Markdown/JSON для RAG, мониторинга цен и наполнения каталогов.

- Canonical: https://homgorn.github.io/ru/cases/ai-scraping-stack/
- Project Dossier: https://homgorn.github.io/ru/projects/ai-scraping-stack/
- GitHub: https://github.com/homgorn/AI-Scraping-Stack
- Live HTTP 200: https://homgorn.github.io/AI-Scraping-Stack/
- Stack & License: Python · MIT

## Architecture Breakdown
- 1. Исходная задача: Извлечение данных из веба в чистый Markdown/JSON для RAG, мониторинга цен и наполнения каталогов.
- 2. Открытая архитектура (Python, MIT): Реализована в публичном репозитории homgorn/AI-Scraping-Stack (python) — без проприетарного вендор-лока и скрытой ежемесячной подписки.
- 3. Верификация и контроль качества: Подтверждена открытой кодовой базой, проверками структуры и живым деплоем HTTP 200 (https://homgorn.github.io/AI-Scraping-Stack/) — без придуманных цифр ROI или утечек приватных данных.
- 4. Модель коммерческой адаптации: Продаю как услугу: разбор ниши и первая рабочая версия сайта на этой базе, дальше клиент дорабатывает сам. Лицензия MIT — исходники можно поставить клиенту и переиспользовать в своих сборках.

## README Highlights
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
- USAGERU.md — Полное руководство (Русский)
- CONTEXTMAP.md — Full system map
- AGENT.md — AI agent context
- ROADMAP.md — Development roadmap
- skills/ — Automation playbooks
- DEPLOYRAILWAY.md — Deploy to Railway
- DEPLOYTIMEWEB.md — Deploy to Timeweb Cloud
- DEPLOYSHAREDHOSTING.md — Deploy frontend to shared hosting

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
