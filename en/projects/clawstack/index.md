# clawstack

> A set of starter configs and workspace templates for OpenClaw: a budget config and a fully free one, rules for routing tasks to models, security guidance for a local machine or a VPS, four starter skills and install scripts. It also states the boundary between the open part and the paid layers — hosting, migration, support — rather than blurring it.

- Canonical URL: https://homgorn.github.io/en/projects/clawstack/
- Repository: https://github.com/homgorn/clawstack
- Language: HTML
- License: MIT
- Footprint: 175 KB
- Updated: 2026-03-16
- Category: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://homgorn.github.io/clawstack/
- Tags: MIT

## How It Helps
For someone already running OpenClaw whose bill is higher than expected, with a config that lives on one machine and cannot be reproduced on the second. The point is a predictable bill and settings you can hand to a colleague.

## Commercial Model
I set it up on your account: model selection against a budget, config migration, limits and monitoring. You get a running instance plus documentation for your own hardware.

## Offer & Turnaround
I build and hand over a running instance on your account with budget configs and monitoring, from $15/hour. t.me/notview

## Scope & Limitations
The README says so itself — this is a starter kit, not a hosted product, and the "80% cheaper" figure is a claim from the description rather than a measurement. The paid layers (hosting, monitoring, premium skill packs) exist so far only as a plan, and the old/ folder is archive material, not current documentation.

## Documentation Highlights
OpenClaw deployment toolkit focused on three things: lower running cost, safer defaults, and a clean path from self-hosted use to an optional paid service layer.
Quick Start · Context Map · Open-Core Model · Docs Index · Roadmap · Research Spec
### Why this repo exists
Most OpenClaw setups fail in one of four places:
- they are too expensive for day-to-day usage;
- they ship with unsafe defaults or weak operational hygiene;
- they are hard to reproduce across machines and teams;
- they jump from "DIY notes" straight to "pay us" without a usable open-source core.
ClawStack is intended to solve that with a docs-first, config-first public repo:
- starter configs for budget and free setups;
- workspace templates for model discipline and task routing;
- security guidance for local and VPS deployments;
- starter skills and operational patterns;
- an optional paid layer for setup, hosting, support, and premium integrations.
### Product split
The safest model here is open-core, but with strict boundaries.
| Layer | What users get | How it should be sold |
| --- | --- | --- |
| Open source | Configs, docs, workspace templates, starter skills, self-hosting path | Free, fully usable, no lock-in |
| Service layer | Done-for-you setup, migration, support, hardening, custom integrations | One-time and recurring services |
| Hosted product | Dashboard, managed updates, billing, team controls, alerts | Optional SaaS later, not required for core value |
What should stay open:
- all baseline configs needed to self-host;
- all security guidance and safe default patterns;
- starter skills and workspace templates;
- migration path in and out of the paid layer.
What can be paid without damaging trust:
- setup and migration work;
- managed hosting and monitoring;
- premium skill packs and vertical integrations;
- team dashboards, billing, analytics, and SLA-backed support.
More detail: docs/open-core-model.md
### Current public scope
This repository is intentionally honest about its current state.
- It is a real public starter kit now.
- It is not yet a full hosted product.
- The source research is in the root markdown files.
- The old/ folder is archive material, not canonical product truth.
Public assets available now:
- configs/openclaw-budget.json
- configs/openclaw-free.json
- workspace/SOUL.md
- workspace/AGENTS.md
- workspace/COSTRULES.md
- workspace/HEARTBEAT.md
- skills/weekly-intel/SKILL.md
- skills/config-audit/SKILL.md
- skills/provider-watch/SKILL.md
- skills/incident-brief/SKILL.md
### Quick start
1. Read docs/quick-start.md.
2. Pick a config from configs/README.md.

## Backed Client Services
- LLM spend audit and cost reduction ($500–$900)
- Semantic cache and prompt compression ($400–$700)
- LLM FinOps monthly retainer ($200–$400)
- AI Model Cost Optimisation Audit ($60–$160)
- Hosting, CDN and Page Cache Setup ($80–$200)

## Quickstart
```bash
git clone https://github.com/homgorn/clawstack.git
cd clawstack
ls -la && cat README.md
```

## FAQ
- **How can clawstack be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to clawstack?** I build and hand over a running instance on your account with budget configs and monitoring, from $15/hour. t.me/notview
- **What runtime stack and dependencies does clawstack use?** Primary language: HTML. Taxonomy: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks. Verified code footprint: 175 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for clawstack?** Live public deployment: https://homgorn.github.io/clawstack/. The README says so itself — this is a starter kit, not a hosted product, and the "80% cheaper" figure is a claim from the description rather than a measurement. The paid layers (hosting, monitoring, premium skill packs) exist so far only as a plan, and the old/ folder is archive material, not current documentation.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
