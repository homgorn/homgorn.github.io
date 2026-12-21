# clawdbot-free-assistant

> An open-source AI assistant by openclaw that runs on your own computer and meets you in the channels you already use. Per the README that is Discord, iMessage, Slack, Teams, Telegram, WhatsApp and 20+ more, plus native apps for macOS, iOS, Android, Windows and Linux. One architectural detail matters: a single Gateway runs either as a personal assistant on a laptop or as a shared team deployment, and the only difference is configuration. The authors explain precisely what stays with you: state, memory and credentials live on your hardware, while models and agent harnesses, including Claude, Codex and local models, are plugins you can swap without changing anything else. Privacy is described concretely: your prompts go to the model provider and to the chat platforms you configure, plus any diagnostics export you enable yourself; by default OpenClaw itself phones home for nothing but a daily version check, anonymous feature statistics are opt-in, and update.checkOnStart: false disables both. OpenClaw is stewarded by the OpenClaw Foundation, described in the README as an independent 501(c)(3), and the authors state it has no paid tier, hosted service or token. The installer supports macOS, Linux and Windows and provisions a supported Node.js runtime when needed.

- Canonical URL: https://homgorn.github.io/en/projects/clawdbot-free-assistant/
- Repository: https://github.com/homgorn/clawdbot-free-assistant
- Language: TypeScript
- License: MIT
- Footprint: 143.77 MB
- Updated: 2026-12-07
- Category: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://clawd.bot
- Tags: AI agents and orchestration, TypeScript, MIT

## How It Helps
It closes a request that sounds simple and is expensive in practice: one assistant across several messaging channels instead of five separate bots and five subscriptions. It is especially useful where conversation already happens in a messenger, because then nothing about peoples habits has to change. Second is a single gateway for a team that needs a shared assistant, where the configuration differs from the personal case but the code does not. Third and most substantial is privacy: state, memory and credentials stay on your hardware rather than on someone elses service.

## Commercial Model
This is one of the few cases where the tool maps directly onto a paid service, with one condition: the work runs on upstream OpenClaw. For a client you deploy the assistant inside their perimeter, connect their channels and models, and configure permissions and memory. You sell implementation and configuration, not a copy. Separately, warn the client: privacy here does not mean data goes nowhere, because prompts go to the model provider, and with a cloud model that has to be said separately from the fact that storage is local.

## Offer & Turnaround
See the original. The fork name is outdated, upstream is OpenClaw. No licence is detected; prompts go to the model provider and the API still costs money.

## Scope & Limitations
The fork is an unmodified copy, and the fork name is outdated: the slug says clawdbot while the project is called OpenClaw and lives at openclaw/openclaw, so this card is named after the real name. The licence reads NOASSERTION, meaning no machine-readable LICENSE was found, so by default no rights are granted and reselling the copy is unconfirmed until a human reads the terms and confirms them. That matters more here than usual, because the README explicitly enumerates what is sent, and respecting that data becomes your responsibility as the integrator. The fork adds nothing. Substantive limits, some of them non-obvious. First, despite the no-paid-tier framing, prompts go to the model provider and cloud models cost money, so the API budget has to be calculated separately. Second, support for 20+ channels means each has its own rules and limits, and working with messengers is subject to their terms. Third, Telegram, WhatsApp and iMessage have their own automation limits, and bulk messaging runs into them. Fourth, the project is young and moves fast, and the GitHub claim of no paid tier holds as of reading, so it should be re-checked for a long-term deployment. Fifth, memory and credentials on your hardware is both the advantage and the responsibility: the client is answerable for what their staff put into the assistants memory.

## Quickstart
```bash
git clone https://github.com/homgorn/clawdbot-free-assistant.git
cd clawdbot-free-assistant
npm install && npm run build
```

## FAQ
- **How can clawdbot-free-assistant be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to clawdbot-free-assistant?** See the original. The fork name is outdated, upstream is OpenClaw. No licence is detected; prompts go to the model provider and the API still costs money.
- **What runtime stack and dependencies does clawdbot-free-assistant use?** Primary language: TypeScript. Taxonomy: AI & Autonomous Agents / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks. Verified code footprint: 143.77 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for clawdbot-free-assistant?** Live public deployment: https://clawd.bot. The fork is an unmodified copy, and the fork name is outdated: the slug says clawdbot while the project is called OpenClaw and lives at openclaw/openclaw, so this card is named after the real name. The licence reads NOASSERTION, meaning no machine-readable LICENSE was found, so by default no rights are granted and reselling the copy is unconfirmed until a human reads the terms and confirms them. That matters more here than usual, because the README explicitly enumerates what is sent, and respecting that data becomes your responsibility as the integrator. The fork adds nothing. Substantive limits, some of them non-obvious. First, despite the no-paid-tier framing, prompts go to the model provider and cloud models cost money, so the API budget has to be calculated separately. Second, support for 20+ channels means each has its own rules and limits, and working with messengers is subject to their terms. Third, Telegram, WhatsApp and iMessage have their own automation limits, and bulk messaging runs into them. Fourth, the project is young and moves fast, and the GitHub claim of no paid tier holds as of reading, so it should be re-checked for a long-term deployment. Fifth, memory and credentials on your hardware is both the advantage and the responsibility: the client is answerable for what their staff put into the assistants memory.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
