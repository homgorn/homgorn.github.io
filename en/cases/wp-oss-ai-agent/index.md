# WordPress Open-Source AI Automation Plugin

> Automated content checks, Schema.org enrichment, and multilingual workflow helpers for WordPress sites.

- Canonical: https://homgorn.github.io/en/cases/wp-oss-ai-agent/
- Project Dossier: https://homgorn.github.io/en/projects/wp-oss-ai-agent/
- GitHub: https://github.com/homgorn/wp-oss-AI-agent
- Live HTTP 200: https://homgorn.github.io/wp-oss-AI-agent/
- Stack & License: TypeScript · MIT

## Architecture Breakdown
- 1. Problem Framing: Automated content checks, Schema.org enrichment, and multilingual workflow helpers for WordPress sites.
- 2. Open-Source Architecture (TypeScript, MIT): Built cleanly inside public repository homgorn/wp-oss-AI-agent (typescript), avoiding vendor lock-in and proprietary SaaS seat fees.
- 3. Verification & Quality Control: Verified against public source controls, schema/markup validation, and live HTTP 200 endpoint (https://homgorn.github.io/wp-oss-AI-agent/) — with zero unverified performance claims or private credential leakage.
- 4. Commercial Adaptation Model: I install this on your hosting and tune it to your rules: which roles, what may go live without asking, what may not. Usually 5–10 days including the Docker stack and team training.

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
