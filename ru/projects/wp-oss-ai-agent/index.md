# wp-oss-AI-agent

> Система из двух частей: TypeScript-оркестратор с планировщиком, роутером субагентов, памятью и движком политик, и собственный плагин WordPress с REST-эндпоинтами, командами WP-CLI, реестром сниппетов и экраном согласования. Задача разбирается на роли — автор, редактор, SEO, публикация, исследование, модерация — и любое действие проходит через проверку политикой, пробный прогон и подтверждение человека.

- Canonical URL: https://homgorn.github.io/ru/projects/wp-oss-ai-agent/
- Repository: https://github.com/homgorn/wp-oss-AI-agent
- Language: TypeScript
- License: MIT
- Footprint: 226 KB
- Updated: 2026-04-04
- Category: Веб, Astro, CMS и дизайн-системы / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents
- Category Hub: https://homgorn.github.io/ru/category/web-astro-cms/
- Live Demo: https://homgorn.github.io/wp-oss-AI-agent/
- Tags: ИИ-агенты и оркестрация, Автоматизация процессов, CMS и генераторы сайтов, TypeScript, MIT, Обслуживание LLM и локальный инференс, Маркетинг и продвижение, MCP и подключение агентов

## How It Helps
Контентному отделу или владельцу магазина, которому нужен конвейер публикаций и обновления товаров, но с живым человеком в контуре: агент готовит черновик и правки, решаете вы.

## Commercial Model
Ставлю такую связку на ваш хостинг и настраиваю под ваши правила: какие роли, что можно публиковать без спроса, что нет. Обычно 5–10 дней вместе с Docker-стендом и обучением команды.

## Offer & Turnaround
Разворачиваю агентный слой на вашем WordPress или WooCommerce за 5–10 дней, настраиваю политики и согласование. t.me/notview

## Scope & Limitations
Нужен свой хостинг, Docker и ключ LLM — это не SaaS, который можно открыть и сразу пользоваться. Проект молодой (одна звезда, первая завершённая веха), качества коммерческого плагина пока нет, часть разделов README пустая.

## Documentation Highlights
Open-source AI agent operating system for WordPress — capability-first, policy-aware, self-hosted.
### What Is WordPress Agent OS
WordPress Agent OS is a full-stack AI agent orchestration system that enables autonomous AI agents, subagents, and skills to create, edit, develop, and maintain WordPress sites and WooCommerce stores — without relying on paid WordPress.com MCP services.
It is the leading open source AI automation platform for WordPress, offering a self-hosted AI alternative to closed, proprietary agent services. Whether you need AI content management for editorial workflows, AI WooCommerce automation for e-commerce, or full WordPress AI agent capabilities for site maintenance — this project delivers production-ready infrastructure.
Built as a monorepo with two main components:
- agent-layer — TypeScript orchestrator: planner agent, subagent router, skills framework, memory abstraction, policy engine, action bus
- wp-agent-bridge — Self-hosted WordPress plugin: 12 REST API endpoints, 4 WP-CLI commands, snippet registry, approval gate, admin dashboard
### Why It Exists
In March 2026, WordPress.com announced AI agents that can write and publish content — but it's a paid, closed service. WordPress Agent OS delivers the same capabilities as open-source, self-hosted software that runs on any WordPress installation.
If you're looking for a WordPress MCP alternative that gives you full control over your AI automation stack, this is it.
### Translations
| Language | File |
| --- | --- |
| English | README.md |
| Russian | README.ru.md |
| Spanish | README.es.md |
| Portuguese | README.pt.md |
| Chinese (Simplified) | README.zh.md |
| Korean | README.ko.md |
| Japanese | README.ja.md |
| Arabic | README.ar.md |
| Hindi | README.hi.md |
| Indonesian | README.id.md |
| Filipino/Tagalog | README.fil.md |
### Architecture
```
┌─────────────────────────────────────────────────────────────┐ │ Goal / Task Input │ └──────────────────────────┬──────────────────────────────────┘ │ ┌──────────────────────────▼──────────────────────────────────┐ │ Planner Agent │ │ (goal stack, policy profile, memory context) │ └──────────────────────────┬──────────────────────────────────┘ │ ┌──────────────────────────▼──────────────────────────────────┐ │ Subagent Router │ │ (writer → editor → SEO → publisher → research → moderation)│ └──────────────────────────┬──────────────────────────────────┘ │ ┌──────────────────────────▼──────────────────────────────────┐
```
### Docker Compose Services (7)
| Service | Image | Port | Purpose |
| --- | --- | --- | --- |
| Redis | redis:7-alpine | 6379 | Short-term memory cache |
| Postgres | pgvector/pgvector:pg16 | 5432 | Episodic memory + semantic search |
| Graphiti | getzep/graphiti:latest | 8000 | Entity graph memory |
| Neo4j | neo4j:5-community | 7474/7687 | Graph database for Graphiti |
| Zep | getzep/zep:latest | 8001 | Alternative graph memory |
| WordPress | wordpress:6.5-php8.2-apache | 8080 | WordPress + plugin |
| MySQL | mysql:8.0 | 3306 | WordPress database |

## Backed Client Services
- Агент с несколькими инструментами, памятью и админ-интерфейсом ($1 750–$3 150)
- Self-hosted AI-агент для WordPress + WooCommerce ($2 100–$3 850)
- Технический SEO-аудит сайта (базовый) ($120–$280)
- Оптимизация Core Web Vitals (INP/LCP/CLS) ($100–$320)
- Настройка robots.txt, sitemap.xml и правил доступа ($20–$60)
- Запуск магазина на WooCommerce ($700–$1 575)

## Quickstart
```bash
git clone https://github.com/homgorn/wp-oss-AI-agent.git
cd wp-oss-AI-agent
npm install && npm run build
```

## FAQ
- **Как легально использовать wp-oss-AI-agent в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по wp-oss-AI-agent?** Разворачиваю агентный слой на вашем WordPress или WooCommerce за 5–10 дней, настраиваю политики и согласование. t.me/notview
- **Какой технологический стек и окружение нужны для wp-oss-AI-agent?** Основной стек: TypeScript. Направление: Веб, Astro, CMS и дизайн-системы / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents. Размер кодовой базы: 226 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для wp-oss-AI-agent?** Публичное живое демо доступно по адресу: https://homgorn.github.io/wp-oss-AI-agent/. Нужен свой хостинг, Docker и ключ LLM — это не SaaS, который можно открыть и сразу пользоваться. Проект молодой (одна звезда, первая завершённая веха), качества коммерческого плагина пока нет, часть разделов README пустая.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
