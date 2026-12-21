# trendpulse

> A small service where you pass in a theme and a platform — say "battle royale" and mobile — and get back a concept: the idea, the audience, a monetisation angle, the risks and a list of sources. It is FastAPI underneath, with routing between OpenRouter and Gemini plus fallback, retrieval-augmented generation, a circuit breaker and rate limiting, shipped as a Docker image and a pip package.

- Canonical URL: https://homgorn.github.io/en/projects/trendpulse/
- Repository: https://github.com/homgorn/trendpulse
- Language: HTML
- License: MIT
- Footprint: 328 KB
- Updated: 2026-04-23
- Category: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / RSS, News & Trend Intelligence Feeds
- Category Hub: https://homgorn.github.io/en/category/data-scraping-kg/
- Live Demo: https://homgorn.github.io/trendpulse/
- Tags: MIT

## How It Helps
An indie studio that needs to step back half a step and weigh options before spending budget on a prototype and new art. You end up with a shortlist of ideas and their sources instead of an empty presentation.

## Commercial Model
I assemble the same setup for any niche where hypotheses have to be tested quickly — not just games, but any market where decisions are made blind. Usually 3–5 days of work.

## Offer & Turnaround
I build the same hypothesis generator for your niche in 3–5 days. t.me/notview

## Scope & Limitations
It generates a written concept, it does not test demand: no surveys, no real competitor sales figures, no substitute for analytics. It needs at least one LLM provider key, and the project is young with no public deployments.

## Documentation Highlights
TrendPulse is an open-source AI platform for game studios to discover market trends and generate game concepts. Features multi-provider LLM routing (OpenRouter, Gemini), RAG-based retrieval, circuit breaker, rate limiting.
### Quick Start
```
pip install trendpulse export OPENROUTER_API_KEY=your_key trendpulse generate --theme "battle royale" --platform mobile
```
Or with Docker:
```
docker run -p 8000:8000 -e OPENROUTER_API_KEY=your_key ghcr.io/homgorn/trendpulse:latest
```
### Features
| Feature | Description |
| --- | --- |
| REST API | FastAPI-based HTTP API with /health, /ready, /metrics, /v1/generate endpoints |
| CLI | Command-line interface for programmatic access |
| Multi-Provider LLM | OpenRouter (300+ models) + Google Gemini with automatic fallback |
| Circuit Breaker | Configurable failure threshold and recovery timeout |
| Rate Limiting | In-memory rate limiter with configurable limits |
| Observability | Prometheus metrics, OpenTelemetry tracing support |
| Error Handling | Structured error codes with proper HTTP status mapping |
### Architecture
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ │ REST API │--->│ Service │--->│ LLM Gateway│ │ (FastAPI) │ │ (Business │ │ (Routing + │ └──────────────┘ │ Logic) │ │ Fallback) │ └──────────────┘ └──────┬───────┘ │ ┌────────────────────────────────────┼────────────┐ │ Adapters Layer │ │ ┌──────────────┐ ┌───────────┐│ │ │ OpenRouter │ │ Gemini ││ │ └──────────────┘ └───────────┘│ └────────────────────────────────────┘
```
Core: API (api.py), Service (service.py), Gateway (gateway.py), Adapters (OpenRouter, Gemini)
### Install
- pip or uv package manager
- API keys for at least one LLM provider
### Installation
```
# Clone repository git clone https://github.com/homgorn/trendpulse.git cd trendpulse # Create virtual environment python -m venv .venv # Activate (Windows) .venv\Scripts\activate # Activate (Linux/macOS) source .venv/bin/activate # Install dependencies pip install -e ".[dev]"
```
### Environment Configuration
Create a .env file:
```
# LLM Providers (at least one required) OPENROUTER_API_KEY=sk-or-... GEMINI_API_KEY=... # Optional Configuration DEFAULT_PROVIDER=openrouter FALLBACK_PROVIDER=gemini LOG_LEVEL=INFO # Rate Limiting RATE_LIMIT_REQUESTS=30 RATE_LIMIT_WINDOW_SECONDS=60 # Observability OTEL_ENABLED=false OTEL_ENDPOINT=http://localhost:4317
```
### Run Locally
```
uvicorn trendpulse.api:app --host 127.0.0.1 --port 8100 --reload
```
API available at: http://127.0.0.1:8100
### API Reference
### Endpoints
### GET /health
Health check — always returns {"status": "ok"}
```
curl http://127.0.0.1:8100/health
```

## Backed Client Services
- Lead funnel and conversion reporting ($500–$900)
- Market intelligence content generation pipeline ($1 050–$1 925)
- Content Repurposing (article → email/social/script) ($20–$50)
- Newsroom and Press Setup ($40–$100)

## Quickstart
```bash
git clone https://github.com/homgorn/trendpulse.git
cd trendpulse
ls -la && cat README.md
```

## FAQ
- **How can trendpulse be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to trendpulse?** I build the same hypothesis generator for your niche in 3–5 days. t.me/notview
- **What runtime stack and dependencies does trendpulse use?** Primary language: HTML. Taxonomy: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / RSS, News & Trend Intelligence Feeds. Verified code footprint: 328 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for trendpulse?** Live public deployment: https://homgorn.github.io/trendpulse/. It generates a written concept, it does not test demand: no surveys, no real competitor sales figures, no substitute for analytics. It needs at least one LLM provider key, and the project is young with no public deployments.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
