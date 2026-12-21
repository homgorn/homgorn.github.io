# homgorn-mcp-stack

> A local MCP server that gives an AI assistant read-only access to your data: inventory of WordPress, WooCommerce, GitHub repositories and files on disk. It includes an evidence layer with links, DOM and screenshots, competitor snapshots, and exporters to Markdown, JSON, CSV and a WordPress import bundle; the whole thing is under tests.

- Canonical URL: https://homgorn.github.io/en/projects/homgorn-mcp-stack/
- Repository: https://github.com/homgorn/homgorn-mcp-stack
- Language: TypeScript
- License: MIT
- Footprint: 77 KB
- Updated: 2026-06-22
- Category: AI & Autonomous Agents / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Tags: 3D and spatial data, Process automation, CMS and site generators, TypeScript, MIT, MCP and agent integration, Messengers and chatbots

## How It Helps
When you want to ask an assistant what is on your site and in your store and get an export you can turn into content or SEO work, but you do not want to hand an AI write access, this runs read-only by default and gates anything that would change state behind an explicit confirmation.

## Commercial Model
I hand over the whole repository under its permissive licence and write the adapter for your service — usually 2–4 days of work.

## Offer & Turnaround
I hand over the full repository and add an adapter for your service in 2–4 days. t.me/notview

## Scope & Limitations
It is strictly a read layer: it cannot publish content, change products or create pages, and Playwright browser automation plus scheduled monitoring are still on the roadmap. The Telegram notifier is preview-only.

## Documentation Highlights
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
```
npm install npm test npm run typecheck npm run dev:stdio npm run dev:http
```
### Wiki
- wiki/RESEARCH.md - research log
### Documentation
- docs/architecture.md
- docs/roadmap.md
- docs/superpowers/plans/2026-06-21-mcp-platform-baseline.md
### Safety
- Read-only first.
- No secret collection.
- No writes to external services without explicit confirmation.
- Keep local evidence, indexes and exports current so the stack can be resumed without context loss.
Homgorn MCP Stack is a local-first open-source Model Context Protocol (MCP) platform for Kwork support, WordPress and WooCommerce workflows, GitHub inventory, filesystem inspection, and read-only automation.
It is designed as a small core with adapter packs around it:
- core for config and manifest primitives
- server for MCP transports and runtime wiring
- adapters for read-only integrations
- docs and wiki for durable project memory
Current focus:
- Kwork site and competitor research
- content drafts and portfolio indexing
- SEO-ready exports for WordPress import
- future Playwright browser capture, scheduled monitoring, and explicit write workflows
The default operating mode is safe and read-only. Any action that could change account state should stay gated behind explicit confirmation.

## Backed Client Services
- Internal MCP server over one business system ($360–$640)
- MCP server with OAuth 2.1, PKCE and per-user tokens ($1 400–$2 450)
- Local-first MCP stack on the client's own machine ($1 750–$3 150)
- On-prem RAG with local models (nothing leaves the network) ($1 575–$2 625)
- MCP agent-ops retainer ($160–$400)
- Telegram Lead Capture & Booking Bot ($160–$280)

## Quickstart
```bash
git clone https://github.com/homgorn/homgorn-mcp-stack.git
cd homgorn-mcp-stack
npm install && npm run build
```

## FAQ
- **How can homgorn-mcp-stack be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to homgorn-mcp-stack?** I hand over the full repository and add an adapter for your service in 2–4 days. t.me/notview
- **What runtime stack and dependencies does homgorn-mcp-stack use?** Primary language: TypeScript. Taxonomy: AI & Autonomous Agents / Model Context Protocol (MCP) Servers / MCP Tool & Database Adapters. Verified code footprint: 77 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for homgorn-mcp-stack?** Deployed on your VPS/Cloudflare/Docker environment upon request. It is strictly a read layer: it cannot publish content, change products or create pages, and Playwright browser automation plus scheduled monitoring are still on the roadmap. The Telegram notifier is preview-only.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
