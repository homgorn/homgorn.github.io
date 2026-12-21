# Открытый голосовой ИИ-агент для звонков

> Открытая альтернатива проприетарным голосовым SaaS-платформам с модульной связкой STT/LLM/TTS.

- Canonical: https://homgorn.github.io/ru/cases/real-voice-agent-free/
- Project Dossier: https://homgorn.github.io/ru/projects/real-voice-agent-free/
- GitHub: https://github.com/homgorn/real-voice-agent-free
- Live HTTP 200: https://homgorn.github.io/real-voice-agent-free/landing.html
- Stack & License: Python · MIT

## Architecture Breakdown
- 1. Исходная задача: Открытая альтернатива проприетарным голосовым SaaS-платформам с модульной связкой STT/LLM/TTS.
- 2. Открытая архитектура (Python, MIT): Реализована в публичном репозитории homgorn/real-voice-agent-free (python) — без проприетарного вендор-лока и скрытой ежемесячной подписки.
- 3. Верификация и контроль качества: Подтверждена открытой кодовой базой, проверками структуры и живым деплоем HTTP 200 (https://homgorn.github.io/real-voice-agent-free/landing.html) — без придуманных цифр ROI или утечек приватных данных.
- 4. Модель коммерческой адаптации: Разворачивается как своя инсталляция за $15/час работы и дальше живёт на абонентке: поддержка, новые сценарии, интеграции. Выгода клиента считается по сменам, на которые раньше просто никто не ответил.

## README Highlights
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
### Control Plane and Runtime
VoiceAgent now includes both the execution layer and the operator layer.
- Runtime handles the call turn pipeline and provider adapters
- Scheduling core calculates available slots from agent business hours and existing bookings
- Control plane lets operators create agents, connect integrations, simulate calls, inspect call transcripts, and create bookings from suggested slots

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
