# career-intelligence-platform

> Spec-driven Python platform for evidence-backed career intelligence, skill demand mapping, and AI profession analysis.

- Canonical URL: https://homgorn.github.io/en/projects/career-intelligence-platform/
- Repository: https://github.com/homgorn/career-intelligence-platform
- Language: Python
- License: MIT
- Footprint: 445 KB
- Updated: 2026-11-22
- Category: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / Reusable Agent Skills & Prompt Packs
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Tags: AI agents and orchestration, Process automation, Python, MIT, LLM serving and local inference, MCP and agent integration, Prompts and model work, RAG and document search

## How It Helps
Helps structure labor-market signals, role taxonomies, and skill transitions from verifiable data sources.

## Commercial Model
MIT-licensed platform; adaptable for HR analytics, EdTech portals, and competency intelligence systems.

## Offer & Turnaround
Owned open-source project: installation, customization, and transfer available.

## Scope & Limitations
Insights depend on configured data sources and periodic refresh cadence.

## Documentation Highlights
Spec-driven execution platform where every claim carries provenance,
every decision has a version, and no stage advances without passing a gate.
GitHub Actions is currently unavailable for this repository: the job is not
started because the account is locked due to a billing issue. All checks below
run locally and must pass before merging; CI will be re-enabled after billing
is restored.
### The problem this repository solves
Most AI career products optimize for AI usage: more prompts, more
recommendations, longer reports, more time in the app. This project optimizes
for a measurable customer outcome — a person performs a real task, adopts an
intervention, verifies it, and the result is recorded.
That single principle reshapes everything else:
| Principle | Consequence in this repo |
| --- | --- |
| Customer outcome AI feature | A non-AI recommendation is a valid, first-class outcome |
| Evidence assumption | Every recommendation stores its evidence chain |
| Deterministic policy LLM judgment | LLM proposes; typed services decide |
| Authoritative DB derived index LLM memory | Search, vector and graph indexes are rebuildable projections |
| Provenance is mandatory | Claims carry source, date, geography, confidence, version |
| Irreversible actions require approval | No agent executes high-impact steps unattended |
The core value loop, identical in every layer of the architecture:
```
USER/ORG → CONTEXT → GOAL → TASK/WORKFLOW → DIAGNOSIS → OPTIONS (AI / NON_AI / HUMAN) → IMPLEMENTATION → VERIFICATION → MEASURED OUTCOME → FEEDBACK → UPDATED RECOMMENDATION
```
The central unit of value is the WorkRecipe — a reusable, evidence-backed
recipe that connects a person's real task to a practical intervention and a
measured result.
### What is in this repository
This is the specification and execution system, not yet the application.
The application is deliberately deferred until a pilot is chosen and the
contracts are frozen.
| Component | Count | Purpose |
| --- | --- | --- |
| Master specification archive | 109 files | Read-only source of truth. Domain contracts, evidence hierarchy, policy, gates, security, legal, data, roadmap |
| Stage cards | 23 | STAGE-00…STAGE-19: trigger, inputs, steps, outputs, Definition of Done, hard stop, rollback |
| Machine-readable assertions | 24 | Declarative, per-stage checks that a validator executes |
| Agent skills | 24 | One skill per stage so an IDE loads the right card automatically |
| Python tooling | 5 tools | Local check runner, validator, task selector, spec-index generator, skill installer |
| Tests | 83 | Behaviour-level tests at the CLI and check seams |
| Architecture documents | 5 | Architecture map, dependency map, P0 scope, risk register, glossary |
| ADRs | 1 | ADR-0001 — the operating model and its nine decisions |

## Quickstart
```bash
git clone https://github.com/homgorn/career-intelligence-platform.git
cd career-intelligence-platform
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can career-intelligence-platform be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to career-intelligence-platform?** Owned open-source project: installation, customization, and transfer available.
- **What runtime stack and dependencies does career-intelligence-platform use?** Primary language: Python. Taxonomy: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / Reusable Agent Skills & Prompt Packs. Verified code footprint: 445 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for career-intelligence-platform?** Deployed on your VPS/Cloudflare/Docker environment upon request. Insights depend on configured data sources and periodic refresh cadence.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
