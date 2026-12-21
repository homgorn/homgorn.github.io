# real-voice-agent-free

> A Python platform where inbound call handling is split into adapters: speech recognition, the LLM, speech synthesis and the calendar each plug in behind their own interface, so a vendor can be swapped without rewriting the core. On top sit REST APIs, webhooks and an operator console for reviewing call transcripts, and every turn is logged — latency, provider metadata, tool calls and a summary.

- Canonical URL: https://homgorn.github.io/en/projects/real-voice-agent-free/
- Repository: https://github.com/homgorn/real-voice-agent-free
- Language: Python
- License: MIT
- Footprint: 272 KB
- Updated: 2026-12-10
- Category: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://homgorn.github.io/real-voice-agent-free/landing.html
- Tags: AI agents and orchestration, APIs and integrations, Process automation, Python, MIT, Messengers and chatbots, Speech: recognition and synthesis, Voice agents and telephony

## How It Helps
For teams locked into one voice vendor who want the phone inside their own CRM, availability lookup, slot suggestions and double-booking protection live in the backend rather than in one provider's script.

## Commercial Model
Deployed as their own installation at $15/hour of work and then kept alive by a retainer for support, new scenarios and integrations. The buyer measures it by shifts that no longer go unanswered.

## Offer & Turnaround
I give access to a running instance for 14 days, including setup and training, t.me/notview.

## Scope & Limitations
Without concrete recognition and synthesis providers this is a skeleton, and call quality is capped by the plan and limits of whichever service you pick. The repository licence is unverified, so I would not hand the source to third parties by default.

## Documentation Highlights
VoiceAgent is an open-source AI phone agent platform for SMB service businesses. It helps teams automate inbound calls, appointment scheduling, lead capture, FAQ handling, and operator follow-up through an API-first backend and a lightweight control plane.
### What VoiceAgent Is
VoiceAgent is designed for companies that need an AI receptionist or AI voice agent without hard vendor lock-in.
- Automates inbound call handling for clinics, salons, auto services, consultants, and local service businesses
- Supports appointment booking workflows with availability lookup and booking conflict protection
- Runs a voice runtime pipeline with STT - LLM - TTS
- Exposes the full product through REST APIs, webhook events, and an operator control plane
- Keeps provider boundaries explicit through adapter interfaces for STT, TTS, LLM, and calendar systems
### Core Use Cases
- AI receptionist for answering common questions and routing calls
- Appointment scheduling software for service businesses that book over the phone
- Call automation platform for inbound support and lead qualification
- Voice AI backend for teams building custom telephony or CRM workflows
- Operator control plane for reviewing calls, bookings, integrations, and launch blockers
### Why It Matters
- Open-source voice agent stack — backend logic is inspectable and extensible
- API-first architecture — the UI sits on top of the same APIs exposed to integrators
- Scheduling logic — availability lookup, slot suggestions, and double-booking prevention are built into the backend
- Observability — every call turn stores latency, provider metadata, tool execution, and summaries
- Operational workflows — the control plane handles publishing agents, simulating calls, reviewing transcripts, and managing bookings
### Product Snapshot
| Area | Current capability |
| --- | --- |
| Agents | Draft, publish, rollback, template-based creation |
| Calls | Create, respond, inspect transcript, complete, summarize |
| Scheduling | Availability lookup, slot suggestions, booking conflict checks |
| Integrations | Calendar integration records and health checks |
| Security | Scoped API keys, idempotency, security headers, CORS, trusted hosts |
| Platform | FastAPI, SQLAlchemy, Alembic, worker, metrics, CI/CD |
| Frontend | Operator control plane for launch setup and daily operations |
### Architecture
```
Cloudflare / Edge -> Nginx / ingress -> FastAPI API -> routers -> store.py business logic -> runtime orchestrator -> webhook worker -> PostgreSQL or SQLite -> Valkey / rate limit / cache layer -> Provider adapters (STT, LLM, TTS, Calendar)
```

## Backed Client Services
- AI Receptionist (24/7 inbound call answering) ($700–$1 050)
- AI Appointment Booking by Phone ($560–$840)
- Missed-Call Recovery & Instant Callback ($160–$240)
- Inbound Lead Qualification ($240–$360)
- Smart IVR Replacement ($420–$700)
- Tier-1 AI Support Agent for Helpdesk ($560–$910)

## Quickstart
```bash
git clone https://github.com/homgorn/real-voice-agent-free.git
cd real-voice-agent-free
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can real-voice-agent-free be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to real-voice-agent-free?** I give access to a running instance for 14 days, including setup and training, t.me/notview.
- **What runtime stack and dependencies does real-voice-agent-free use?** Primary language: Python. Taxonomy: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Verified code footprint: 272 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for real-voice-agent-free?** Live public deployment: https://homgorn.github.io/real-voice-agent-free/landing.html. Without concrete recognition and synthesis providers this is a skeleton, and call quality is capped by the plan and limits of whichever service you pick. The repository licence is unverified, so I would not hand the source to third parties by default.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
