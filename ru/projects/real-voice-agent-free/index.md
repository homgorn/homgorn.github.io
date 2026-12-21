# real-voice-agent-free

> Платформа на Python, где приём входящих звонков разложен на адаптеры: распознавание речи, LLM, синтез речи и календарь подключаются отдельными интерфейсами, поэтому вендора можно поменять, не переписывая ядро. Сверху идут REST API, вебхуки и панель оператора с просмотром транскриптов, а каждый шаг разговора логируется: задержка, данные провайдера, вызовы инструментов и сводка.

- Canonical URL: https://homgorn.github.io/ru/projects/real-voice-agent-free/
- Repository: https://github.com/homgorn/real-voice-agent-free
- Language: Python
- License: MIT
- Footprint: 272 KB
- Updated: 2026-12-10
- Category: ИИ-агенты и автоматизация / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Live Demo: https://homgorn.github.io/real-voice-agent-free/landing.html
- Tags: ИИ-агенты и оркестрация, API и интеграции, Автоматизация процессов, Python, MIT, Мессенджеры и чат-боты, Речь: распознавание и синтез, Голосовые агенты и телефония

## How It Helps
Тем, кто устал от фиксированного голосового поставщика и хочет управлять телефоном из своей CRM: проверка занятости, подбор слотов и защита от двойной записи лежат в бэкенде, а не в скрипте конкретного провайдера.

## Commercial Model
Разворачивается как своя инсталляция за $15/час работы и дальше живёт на абонентке: поддержка, новые сценарии, интеграции. Выгода клиента считается по сменам, на которые раньше просто никто не ответил.

## Offer & Turnaround
Даю доступ к развёрнутому инстансу на 14 дней, включая запуск и обучение, t.me/notview.

## Scope & Limitations
Без конкретных провайдеров распознавания и синтеза это каркас, а качество разговора упирается в тариф и лимиты выбранного сервиса. Лицензия в репозитории не подтверждена, поэтому исходники третьим лицам по умолчанию я бы не передавал.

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
- ИИ-рецепционист на входящие звонки 24/7 ($700–$1 050)
- Запись клиентов на приём голосовым ботом ($560–$840)
- Возврат пропущенных звонков и мгновенный перезвон ($160–$240)
- Квалификация лидов по входящим звонкам ($240–$360)
- Умный IVR вместо голосового меню ($420–$700)
- AI-агент первой линии в хелпдеске ($560–$910)

## Quickstart
```bash
git clone https://github.com/homgorn/real-voice-agent-free.git
cd real-voice-agent-free
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать real-voice-agent-free в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по real-voice-agent-free?** Даю доступ к развёрнутому инстансу на 14 дней, включая запуск и обучение, t.me/notview.
- **Какой технологический стек и окружение нужны для real-voice-agent-free?** Основной стек: Python. Направление: ИИ-агенты и автоматизация / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Размер кодовой базы: 272 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для real-voice-agent-free?** Публичное живое демо доступно по адресу: https://homgorn.github.io/real-voice-agent-free/landing.html. Без конкретных провайдеров распознавания и синтеза это каркас, а качество разговора упирается в тариф и лимиты выбранного сервиса. Лицензия в репозитории не подтверждена, поэтому исходники третьим лицам по умолчанию я бы не передавал.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
