# AI-Scraping-Stack

> Вставляете несколько адресов конкурентов — на выходе получаете скриншоты, разбор бизнеса, аудит дизайна и сгенерированный сайт. Под капотом десять скрапинг-провайдеров с каскадным откатом: отвалился один — подхватывает следующий, а нейросеть по скриншотам описывает, что конкурент вообще делает.

- Canonical URL: https://homgorn.github.io/ru/projects/ai-scraping-stack/
- Repository: https://github.com/homgorn/AI-Scraping-Stack
- Language: Python
- License: MIT
- Footprint: 272 KB
- Updated: 2026-09-10
- Category: ИИ-агенты и автоматизация / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Live Demo: https://homgorn.github.io/AI-Scraping-Stack/
- Tags: 3D и пространственные данные, ИИ-агенты и оркестрация, API и интеграции, Python, MIT, Обслуживание LLM и локальный инференс, MCP и подключение агентов, Скрапинг и сбор данных, Веб-фреймворки

## How It Helps
Агентству или фрилансеру, которому нужно за вечер разобрать трёх конкурентов и показать клиенту не отчёт, а работающую страницу с похожей логикой. Есть режим почти без затрат: Jina плюс локальная Ollama и бесплатный тариф OpenRouter.

## Commercial Model
Продаю как услугу: разбор ниши и первая рабочая версия сайта на этой базе, дальше клиент дорабатывает сам. Лицензия MIT — исходники можно поставить клиенту и переиспользовать в своих сборках.

## Offer & Turnaround
Разбираю нишу и собираю такой разбор с лендингом за 3–5 дней, refertur.net@gmail.com.

## Scope & Limitations
Репозиторий новый: публичных внедрений и нагрузочных замеров нет, поэтому сгенерированный код и текст всё равно смотрит человек. Нужен хотя бы один ключ платного провайдера либо локальная модель Ollama.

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
- USAGERU.md — Полное руководство (Русский)
- CONTEXTMAP.md — Full system map
- AGENT.md — AI agent context
- ROADMAP.md — Development roadmap
- skills/ — Automation playbooks
- DEPLOYRAILWAY.md — Deploy to Railway
- DEPLOYTIMEWEB.md — Deploy to Timeweb Cloud
- DEPLOYSHAREDHOSTING.md — Deploy frontend to shared hosting

## Backed Client Services
- Одноцелевой агент (2–4 инструмента) с базовыми eval-наборами ($400–$600)
- Слой фолбэка между LLM-провайдерами (каскад) ($400–$700)
- Аудит и сокращение поверхности инструментов MCP ($320–$560)
- Агентный пайплайн веб-разведки: URL → инсайты → HTML/React ($600–$1 100)
- Анализ скриншотов страниц vision-language моделями ($280–$500)
- Публичный multi-tenant MCP-сервер для SaaS-продукта ($4 500–$8 000)

## Quickstart
```bash
git clone https://github.com/homgorn/AI-Scraping-Stack.git
cd AI-Scraping-Stack
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать AI-Scraping-Stack в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по AI-Scraping-Stack?** Разбираю нишу и собираю такой разбор с лендингом за 3–5 дней, refertur.net@gmail.com.
- **Какой технологический стек и окружение нужны для AI-Scraping-Stack?** Основной стек: Python. Направление: ИИ-агенты и автоматизация / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters. Размер кодовой базы: 272 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для AI-Scraping-Stack?** Публичное живое демо доступно по адресу: https://homgorn.github.io/AI-Scraping-Stack/. Репозиторий новый: публичных внедрений и нагрузочных замеров нет, поэтому сгенерированный код и текст всё равно смотрит человек. Нужен хотя бы один ключ платного провайдера либо локальная модель Ollama.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
