# homgorn-mcp-stack

> Локальный MCP-сервер, который даёт ИИ-ассистенту доступ к вашим данным только на чтение: инвентаризация WordPress, WooCommerce, репозиториев GitHub и файлов на диске. Внутри есть слой доказательств со ссылками, DOM и скриншотами, снимки конкурентов и экспорт в Markdown, JSON, CSV и bundle для импорта в WordPress; всё покрыто тестами.

- Canonical URL: https://homgorn.github.io/ru/projects/homgorn-mcp-stack/
- Repository: https://github.com/homgorn/homgorn-mcp-stack
- Language: TypeScript
- License: MIT
- Footprint: 77 KB
- Updated: 2026-06-22
- Category: ИИ-агенты и автоматизация / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Tags: 3D и пространственные данные, Автоматизация процессов, CMS и генераторы сайтов, TypeScript, MIT, MCP и подключение агентов, Мессенджеры и чат-боты

## How It Helps
Если вы хотите спрашивать ассистента «что у меня на сайте и в магазине» и получать выгрузку для контента или SEO, но боитесь дать ИИ права на запись, — здесь по умолчанию режим чтения, а любое действие с записью закрыто подтверждением.

## Commercial Model
Отдаю репозиторий целиком под свободной лицензией и дописываю адаптер под ваш сервис — обычно это 2–4 дня работы.

## Offer & Turnaround
Передам репозиторий целиком и добавлю адаптер под ваш сервис за 2–4 дня, t.me/notview.

## Scope & Limitations
Это именно слой чтения: публиковать контент, менять товары и заводить страницы он не умеет, а Playwright-автоматизация браузера и расписание мониторинга пока в роадмапе. Уведомления в Telegram существуют только как preview.

## Documentation Highlights
Локальный open-source Model Context Protocol (MCP) stack для Kwork, WordPress, WooCommerce, GitHub, filesystem-инвентаризации, snapshots, evidence и read-only automation.
Репозиторий собран как рабочая база для:
- индексации правил, страниц и структур;
- read-only мониторинга Kwork и конкурентов;
- подготовки кворков, FAQ, портфолио и SEO-контента;
- дальнейшего подключения Playwright browser-automation, scheduled monitoring и explicit write workflows;
- локального хранения wiki, research, runbooks и экспортов в Markdown, JSON и CSV.
### Что уже есть
- typed config and manifest layer
- stdio MCP transport
- stateful Streamable HTTP MCP transport
- filesystem adapter for read-only root inspection
- WordPress adapter pack for read-only site inventory
- WooCommerce adapter pack for read-only store inventory
- GitHub adapter pack for read-only repository inventory
- safety layer with read-only defaults and confirmation gates
- evidence layer for URL, DOM, screenshot, and selector records
- snapshots layer for competitor, portfolio, and price snapshots
- exporters for Markdown, JSON, CSV, and WordPress import bundles
- style layer for human-readable response guidance
- Telegram notifier preview layer
- durable wiki and file index
- tests for core, server, HTTP, filesystem, WordPress, WooCommerce, GitHub, safety, evidence, snapshots, exporters, style, and telegram
### Почему это не просто "ещё один MCP сервер"
Этот репозиторий держит отдельно:
- core - типы, manifest и policy primitives
- server - MCP runtime и transports
- adapters - доменные read-only пакеты
- docs - архитектура и roadmap
- wiki - живая проектная память и индексы
Такой слой легче расширять без спагетти-кода. WordPress и WooCommerce логично жить как отдельный сайт-пакет, GitHub - как read-only inventory pack, evidence/snapshots/exporters работают как исследовательский контур, а Telegram - как уведомления и handoff-канал.
### Current packs
- filesystem for local root inspection
- wordpress for site inventory and REST index discovery
- woocommerce for store inventory and public API discovery
- github for repository inventory and API normalization
- safety for read-only defaults and write gates
- evidence for URL, DOM, screenshot, and selector records
- snapshots for competitor, portfolio, and price captures
- exporters for Markdown, JSON, CSV, and WordPress import bundles
- style for human response guidance
- telegram for notification planning and previewing
### Быстрый старт
```
npm install npm test npm run typecheck npm run dev:stdio npm run dev:http
```

## Backed Client Services
- MCP-сервер под одну внутреннюю систему ($360–$640)
- MCP-сервер с OAuth 2.1, PKCE и per-user токенами ($1 400–$2 450)
- Локальный MCP-стек на машине клиента (данные не уходят наружу) ($1 750–$3 150)
- On-prem RAG с локальными моделями (ничего не уходит наружу) ($1 575–$2 625)
- Ретейнер на сопровождение MCP-серверов ($160–$400)
- Telegram-бот для заявок и записи ($160–$280)

## Quickstart
```bash
git clone https://github.com/homgorn/homgorn-mcp-stack.git
cd homgorn-mcp-stack
npm install && npm run build
```

## FAQ
- **Как легально использовать homgorn-mcp-stack в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по homgorn-mcp-stack?** Передам репозиторий целиком и добавлю адаптер под ваш сервис за 2–4 дня, t.me/notview.
- **Какой технологический стек и окружение нужны для homgorn-mcp-stack?** Основной стек: TypeScript. Направление: ИИ-агенты и автоматизация / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters. Размер кодовой базы: 77 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для homgorn-mcp-stack?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Это именно слой чтения: публиковать контент, менять товары и заводить страницы он не умеет, а Playwright-автоматизация браузера и расписание мониторинга пока в роадмапе. Уведомления в Telegram существуют только как preview.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
