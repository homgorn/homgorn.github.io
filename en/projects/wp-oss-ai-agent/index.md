# wp-oss-AI-agent

> Two pieces: a TypeScript orchestrator with a planner, a subagent router, memory and a policy engine, plus a self-hosted WordPress plugin with REST endpoints, WP-CLI commands, a snippet registry and an approval screen. A goal is split across roles — writer, editor, SEO, publisher, research, moderation — and every action goes through a policy check, a dry run and a human confirmation.

- Canonical URL: https://homgorn.github.io/en/projects/wp-oss-ai-agent/
- Repository: https://github.com/homgorn/wp-oss-AI-agent
- Language: TypeScript
- License: MIT
- Footprint: 226 KB
- Updated: 2026-04-04
- Category: Web, Astro, CMS & Design Systems / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents
- Category Hub: https://homgorn.github.io/en/category/web-astro-cms/
- Live Demo: https://homgorn.github.io/wp-oss-AI-agent/
- Tags: AI agents and orchestration, Process automation, CMS and site generators, TypeScript, MIT, LLM serving and local inference, Marketing and promotion, MCP and agent integration

## How It Helps
For a content team or store owner who wants a pipeline for publishing and product updates with a real person still in the loop: the agent prepares the draft and the changes, you decide.

## Commercial Model
I install this on your hosting and tune it to your rules: which roles, what may go live without asking, what may not. Usually 5–10 days including the Docker stack and team training.

## Offer & Turnaround
I deploy the agent layer onto your WordPress or WooCommerce in 5–10 days and set the policies and approval flow. t.me/notview

## Scope & Limitations
It needs your own hosting, Docker and an LLM key — this is not a SaaS you open and start using. The project is young (one star, first completed milestone), it does not have the polish of a commercial plugin yet, and parts of the README are empty.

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
- Multi-tool agent with memory and admin UI ($1 750–$3 150)
- Self-hosted AI agent for WordPress + WooCommerce ($2 100–$3 850)
- Technical SEO Audit — Baseline ($120–$280)
- Core Web Vitals Optimisation ($100–$320)
- robots.txt, Sitemap and .htaccess Setup ($20–$60)
- WooCommerce Store Setup ($700–$1 575)

## Quickstart
```bash
git clone https://github.com/homgorn/wp-oss-AI-agent.git
cd wp-oss-AI-agent
npm install && npm run build
```

## FAQ
- **How can wp-oss-AI-agent be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to wp-oss-AI-agent?** I deploy the agent layer onto your WordPress or WooCommerce in 5–10 days and set the policies and approval flow. t.me/notview
- **What runtime stack and dependencies does wp-oss-AI-agent use?** Primary language: TypeScript. Taxonomy: Web, Astro, CMS & Design Systems / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents. Verified code footprint: 226 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for wp-oss-AI-agent?** Live public deployment: https://homgorn.github.io/wp-oss-AI-agent/. It needs your own hosting, Docker and an LLM key — this is not a SaaS you open and start using. The project is young (one star, first completed milestone), it does not have the polish of a commercial plugin yet, and parts of the README are empty.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
