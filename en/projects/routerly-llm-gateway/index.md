# Routerly-LLM-gateway

> Routerly is a self-hosted gateway that takes model requests and routes them across providers such as OpenAI, Anthropic, Gemini, Mistral and Ollama. It speaks the native OpenAI and Anthropic formats, so only the base URL changes in a client, and it applies several configurable selection policies in parallel: cheapest, fastest, healthiest, most capable, plus an LLM-native policy where a model picks the model. Configuration lives in a JSON file with no database or Redis, and it adds spend tracking, budget limits, alerting and per-project isolation.

- Canonical URL: https://homgorn.github.io/en/projects/routerly-llm-gateway/
- Repository: https://github.com/homgorn/Routerly-LLM-gateway
- Language: TypeScript
- License: AGPL-3.0
- Footprint: 6.50 MB
- Updated: 2026-08-04
- Category: AI & Autonomous Agents / LLM Gateways, Routers & RAG / OpenAI-Compatible LLM Routers & Proxies
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://www.routerly.ai/
- Tags: TypeScript, AGPL-3.0 copyleft, LLM serving and local inference

## How It Helps
It suits a team spending money across several AI providers that wants to see where the budget goes and to keep working when one provider goes down. It also gives applications and their teams a single entry point.

## Commercial Model
The real work is deploying this gateway inside a company network: connecting keys, setting routing policies, budgets, alerts and access separation. Under AGPL-3.0 a modified gateway cannot be sold, since modifications must be published with their sources.

## Offer & Turnaround
The fee covers deploying and configuring the gateway inside a client's infrastructure; the gateway itself stays upstream Routerly under AGPL and is not sold as a product.

## Scope & Limitations
The description comes from the upstream README, not the fork. The project is far smaller than the well-known gateways, so test it against your own scenarios before production use; AGPL-3.0 also requires derivatives to be released under AGPL with full source.

## Quickstart
```bash
git clone https://github.com/homgorn/Routerly-LLM-gateway.git
cd Routerly-LLM-gateway
npm install && npm run build
```

## FAQ
- **How can Routerly-LLM-gateway be used legally in commercial work?** License AGPL-3.0: source modifications must preserve copyleft terms. Commercial offering covers setup, DevOps hardening, and custom integrations.
- **What deliverables and timeline apply to Routerly-LLM-gateway?** The fee covers deploying and configuring the gateway inside a client's infrastructure; the gateway itself stays upstream Routerly under AGPL and is not sold as a product.
- **What runtime stack and dependencies does Routerly-LLM-gateway use?** Primary language: TypeScript. Taxonomy: AI & Autonomous Agents / LLM Gateways, Routers & RAG / OpenAI-Compatible LLM Routers & Proxies. Verified code footprint: 6.50 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for Routerly-LLM-gateway?** Live public deployment: https://www.routerly.ai/. The description comes from the upstream README, not the fork. The project is far smaller than the well-known gateways, so test it against your own scenarios before production use; AGPL-3.0 also requires derivatives to be released under AGPL with full source.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
