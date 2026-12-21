# prodsynth-monorepo

> A platform that takes a repository or a bare idea and runs it through a chain of agents: code analysis, architecture, licence checks, code generation, tests and deployment. The monorepo holds a FastAPI backend, a Next.js frontend, a Node CLI package, Stripe billing, SSO and per-workspace isolation on PostgreSQL.

- Canonical URL: https://homgorn.github.io/en/projects/prodsynth-monorepo/
- Repository: https://github.com/homgorn/prodsynth-monorepo
- Language: Python
- License: MIT
- Footprint: 152 KB
- Updated: 2026-04-26
- Category: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Tags: Python, MIT

## How It Helps
For a team that needs a deployed service with payments and roles rather than another prototype, and would rather not start from a blank page — the skeleton with plans, RBAC and SSO is already assembled.

## Commercial Model
A run costs roughly $0.50 on the cascading model scheme; the paid layers sit above that, in hosting, support and integrations. I also build that enterprise shell on commission.

## Offer & Turnaround
I build this kind of generator for your stack, payments and roles included, scoping starts at a day. refertur.net@gmail.com

## Scope & Limitations
The "idea to deploy in 5 minutes" line is marketing, not a measured result: the marketplace is five mock templates, and billing, SSO and multi-tenancy read as scaffolding rather than finished work. The CLI install commands in the repo do not match any published package yet, so everything gets checked by hand before you rely on it.

## Documentation Highlights
### 📐 Phase 3: Marketplace & Enterprise
### Marketplace (/marketplace)
- Template grid with search, category tabs (SaaS, API, Dashboard, Favorites)
- 5 mock templates: SaaS Starter, API Service, Dashboard & Analytics, E-commerce, Data Pipeline
- Preview, download, ratings, favorites
### Billing (/api/v1/billing)
- Plans: Free ($0), Pro ($49/mo, $470/yr), Enterprise ($999/mo, $9990/yr)
- Subscription lifecycle: create, update, cancel
- Stripe webhooks for payment events
- Usage tracking: tokens, graph storage, API calls
### RBAC & SSO (/api/v1/auth)
- Roles: owner, admin, editor, viewer, billingadmin
- SSO Providers: Google Workspace, GitHub OAuth2, Okta SAML, Azure AD OIDC
- Team management: invite, role change, remove
- Audit log with full action taxonomy
### Multi-tenancy (/api/v1/workspaces)
- Workspace isolation: PostgreSQL RLS + workspaceid on all tables
- TenantMiddleware: X-Workspace-ID header enforcement
- Plan-based limits: projects, team members, storage, token budget
- Workspace settings: SSO enforcement, email domains, audit retention
### Enterprise Extras
- WebhookNotifier: Slack, Telegram, custom URLs
- AuditEvent model: auth, project, billing, team, sso, workspace actions
- SAML metadata endpoint, SSO callback with JWT
### 1. Install CLI
```
npm install -g @prodsynth/cli # or pip install prodsynth-cli
```
### 2. Login
```
prodsynth login
```
### 3. Generate Product
```
# From existing repo prodsynth generate --from github.com/user/repo --template saas # From idea prodsynth generate --idea "AI-powered task manager" --target docker
```
### 4. Watch Progress
```
[Research Agent] Analyzing repo... ✅ [Architect Agent] Designing C4 model... ✅ [Code Agent] Generating Python/FastAPI code... ✅ [Test Agent] Running pytest + playwright... ✅ [Deploy Agent] Deploying to Render... ✅ ✨ Product ready at: https://my-product.onrender.com
```
### 📂 Project Structure
```
prodsynth-monorepo/ ├── apps/ │ ├── backend/ # FastAPI + gRPC (Python) │ ├── frontend/ # Next.js Landing + Dashboard │ └── cli/ # Node.js CLI package ├── packages/ │ ├── core/ # Synthesis engine (Python) │ ├── agents/ # Research, Architect, Code, Test, Deploy │ ├── graph/ # Graphiti adapter (Neo4j/Kuzu) │ └── ui/ # Shared shadcn/ui components ├── docs/ # Architecture, API, Agents, Security docs ├── specs/ # OpenAPI 3.1, Protobuf specs ├── infra/ # Docker, K8s, Terraform └── .github/ # CI/CD workflows
```
### 📚 Documentation
| Document | Description |
| --- | --- |
| Architecture | Full BMAD v2.0, self-critique, improved plan |
| Context Map | Visual connections between all components |
| TODO List | Phase-by-phase task list (12 weeks) |
| API Spec | OpenAPI 3.1 specification |
| Agents | All 12+ agents and their roles (placeholder — see CHATARCHITECTURE.md for full agent list) |

## Backed Client Services
- Production hybrid RAG with reranking ($1 925–$3 150)
- Multi-agent system with orchestration ($6 000–$11 000)

## Quickstart
```bash
git clone https://github.com/homgorn/prodsynth-monorepo.git
cd prodsynth-monorepo
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can prodsynth-monorepo be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to prodsynth-monorepo?** I build this kind of generator for your stack, payments and roles included, scoping starts at a day. refertur.net@gmail.com
- **What runtime stack and dependencies does prodsynth-monorepo use?** Primary language: Python. Taxonomy: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Verified code footprint: 152 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for prodsynth-monorepo?** Deployed on your VPS/Cloudflare/Docker environment upon request. The "idea to deploy in 5 minutes" line is marketing, not a measured result: the marketplace is five mock templates, and billing, SSO and multi-tenancy read as scaffolding rather than finished work. The CLI install commands in the repo do not match any published package yet, so everything gets checked by hand before you rely on it.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
