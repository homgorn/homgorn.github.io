# Open-Source ИИ-агент и автоматизация для WordPress

> Инструменты автоматической проверки контента, Schema.org и многоязычной поддержки на WordPress.

- Canonical: https://homgorn.github.io/ru/cases/wp-oss-ai-agent/
- Project Dossier: https://homgorn.github.io/ru/projects/wp-oss-ai-agent/
- GitHub: https://github.com/homgorn/wp-oss-AI-agent
- Live HTTP 200: https://homgorn.github.io/wp-oss-AI-agent/
- Stack & License: TypeScript · MIT

## Architecture Breakdown
- 1. Исходная задача: Инструменты автоматической проверки контента, Schema.org и многоязычной поддержки на WordPress.
- 2. Открытая архитектура (TypeScript, MIT): Реализована в публичном репозитории homgorn/wp-oss-AI-agent (typescript) — без проприетарного вендор-лока и скрытой ежемесячной подписки.
- 3. Верификация и контроль качества: Подтверждена открытой кодовой базой, проверками структуры и живым деплоем HTTP 200 (https://homgorn.github.io/wp-oss-AI-agent/) — без придуманных цифр ROI или утечек приватных данных.
- 4. Модель коммерческой адаптации: Ставлю такую связку на ваш хостинг и настраиваю под ваши правила: какие роли, что можно публиковать без спроса, что нет. Обычно 5–10 дней вместе с Docker-стендом и обучением команды.

## README Highlights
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

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
