# trendpulse

> Небольшой сервис, куда вы передаёте тему и платформу — например «battle royale» и mobile — и получаете концепцию: идею, аудиторию, модель монетизации, риски и список источников. Под капотом FastAPI, маршрутизация между OpenRouter и Gemini с откатом, RAG, защита от перегрузки и лимит запросов, есть Docker-образ и pip-пакет.

- Canonical URL: https://homgorn.github.io/ru/projects/trendpulse/
- Repository: https://github.com/homgorn/trendpulse
- Language: HTML
- License: MIT
- Footprint: 328 KB
- Updated: 2026-04-23
- Category: Данные, скрапинг и графы знаний / Browser Scraping & Anti-Bot Crawlers / RSS, News & Trend Intelligence Feeds
- Category Hub: https://homgorn.github.io/ru/category/data-scraping-kg/
- Live Demo: https://homgorn.github.io/trendpulse/
- Tags: MIT

## How It Helps
Инди-студии, которой нужно осесть на полшага назад и перебрать варианты, прежде чем тратить бюджет на прототип и арт. Вы получаете список идей с источниками, а не пустую презентацию.

## Commercial Model
Такую же связку собираю для любой ниши, где нужен быстрый прогон гипотез: не только игры, а любой рынок, где решения принимаются вслепую. Обычно это 3–5 дней работы.

## Offer & Turnaround
Собираю такой же генератор гипотез под вашу нишу за 3–5 дней, t.me/notview.

## Scope & Limitations
Это генератор текстовой концепции, а не проверка спроса: он не проводит опросы, не смотрит продажи конкурентов в реальных цифрах и не заменяет аналитику. Нужен как минимум один ключ LLM-провайдера, а проект молодой — публичных внедрений нет.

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
- Отчётность по воронке и конверсии лидов ($500–$900)
- Пайплайн генерации контента из рыночных данных ($1 050–$1 925)
- Переработка контента в другие форматы ($20–$50)
- Настройка пресс-центра и релизов ($40–$100)

## Quickstart
```bash
git clone https://github.com/homgorn/trendpulse.git
cd trendpulse
ls -la && cat README.md
```

## FAQ
- **Как легально использовать trendpulse в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по trendpulse?** Собираю такой же генератор гипотез под вашу нишу за 3–5 дней, t.me/notview.
- **Какой технологический стек и окружение нужны для trendpulse?** Основной стек: HTML. Направление: Данные, скрапинг и графы знаний / Browser Scraping & Anti-Bot Crawlers / RSS, News & Trend Intelligence Feeds. Размер кодовой базы: 328 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для trendpulse?** Публичное живое демо доступно по адресу: https://homgorn.github.io/trendpulse/. Это генератор текстовой концепции, а не проверка спроса: он не проводит опросы, не смотрит продажи конкурентов в реальных цифрах и не заменяет аналитику. Нужен как минимум один ключ LLM-провайдера, а проект молодой — публичных внедрений нет.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
