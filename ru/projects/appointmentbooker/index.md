# appointmentbooker

> Голосовой агент на Python: принимает входящий звонок через Twilio, отдельным классификатором разбирает намерение, простые случаи решает кодом, сложные отдаёт LLM, ставит запись в Google Calendar и подтверждает её SMS. Всё, что выходит за рамки сценария, перехватывает человек.

- Canonical URL: https://homgorn.github.io/ru/projects/appointmentbooker/
- Repository: https://github.com/homgorn/appointmentbooker
- Language: Python
- License: MIT
- Footprint: 94 KB
- Updated: 2026-12-10
- Category: Telegram-боты, голос и мессенджеры / Realtime Voice & Phone Booking Agents / Inbound Phone & Appointment Booking Agents
- Category Hub: https://homgorn.github.io/ru/category/bots-messaging-voice/
- Live Demo: https://appointmentbooker.ai
- Tags: ИИ-агенты и оркестрация, API и интеграции, Python, MIT, Мессенджеры и чат-боты, Речь: распознавание и синтез, Голосовые агенты и телефония

## How It Helps
Кондиционерным, сантехникам и электрикам, у которых половина звонков приходит вечером или в выходные: запись идёт круглосуточно, время оператора тратится на реальные выезды, а SMS-подтверждение режет неявки.

## Commercial Model
Ставится как ежемесячная подписка для сервисной компании: настройка по $15/час, дальше поддержка и новые сценарии. Окупаемость считается по сохранённым заявкам, а не по времени оператора.

## Offer & Turnaround
Поднимаю за 5–7 дней и подключаю к вашему календарю и номеру, refertur.net@gmail.com.

## Scope & Limitations
Работает внутри системы, которую вы уже используете — Google Calendar и номер с поддержкой на Twilio, а исходящие звонки и многошаговые сценарии в описании не показаны. Бейдж MIT в README есть, но машинно-читаемой лицензии в репозитории нет, права на переиспользование кода не подтверждены.

## Documentation Highlights
AI-powered phone agent that books appointments for home service businesses. Never miss another call. Your AI booking agent works 24/7.
### Features
| Feature | Description |
| --- | --- |
| 🤖 AI Voice Agent | Natural conversation, understands customer intent |
| 📅 Smart Scheduling | Real-time Google Calendar integration |
| 📱 SMS Confirmations | Automatic booking confirmations |
| 🧠 TRACER ML | 90% cost reduction with local ML classification |
| 📊 Dashboard | View calls, bookings, and analytics |
| 🔌 API First | Full REST API for integrations |
### Quick Start
```
# Clone the repo git clone https://github.com/homgorn/appointmentbooker.git cd appointmentbooker/backend # Install dependencies uv sync # Run locally uvicorn appointmentbooker:app --reload
```
Visit http://localhost:8000/docs for API documentation.
### Architecture
```
Twilio → VoiceAgent Runtime → TRACER Intent Classifier ↓ ┌─────────────┴─────────────┐ ↓ ↓ ML (simple intents) LLM (complex) ↓ ↓ Google Calendar GPT-4o mini ↓ ↓ SMS Confirmation Human fallback
```
See ARCHITECTURE.md for detailed tech architecture.
### Pricing
| Tier | Setup | Monthly | Calls | Target |
| --- | --- | --- | --- | --- |
| Solo | $497 | $67/mo | 75 | 1-tech business |
| Team | $797 | $147/mo | 200 | 2-5 tech business |
| Agency | $1,497 | $297/mo | Unlimited | 5+ business |
See FINANCIAL.md for cost breakdown.
### Use Cases
### For HVAC Companies
- Answer calls 24/7, even after hours
- Book service appointments automatically
- Send SMS reminders to customers
- Never miss a lead again
### For Plumbers
- AI handles "Can you come Tuesday?" questions
- Checks real-time calendar availability
- Confirms appointments instantly
- Reduces no-shows with SMS
### For Electricians
- Qualify incoming calls automatically
- Book emergency appointments
- Send confirmation emails
- Free up staff time
### Documentation
### Getting Started
- README.md — This file
- QUICKSTART.md — 5-minute setup guide
- SETUP.md — Detailed installation
### Business
- PLAYBOOK.md — Complete business playbook
- MARKETING.md — Marketing strategy
- FINANCIAL.md — Revenue and costs
### Technical
- ARCHITECTURE.md — Technical architecture
- API.md — Complete API reference
- SPEC.md — Product specification
### Legal
- terms/TOS.md — Terms of Service
- terms/PRIVACY.md — Privacy Policy
- terms/TCPA.md — TCPA Compliance
### Research
- CRITICALREVIEWV2.md — Self-critique + expert advice
- GAPANALYSIS.md — Market research gaps
- MARKETING.md — Competitor analysis
### Tech Stack
| Component | Technology |
| --- | --- |
| Framework | FastAPI |
| Database | PostgreSQL / SQLite |
| Voice AI | OpenRouter (GPT-4o) |
| ML | TRACER (sklearn) |
| Phone | Twilio |
| Calendar | Google Calendar |
| Hosting | Railway / Docker |
### Contact
- Email: refertur@gmail.com
- Telegram: t.me/realhikaz
- GitHub: github.com/homgorn

## Backed Client Services
- ИИ-рецепционист на входящие звонки 24/7 ($700–$1 050)
- Запись клиентов на приём голосовым ботом ($560–$840)
- Квалификация лидов по входящим звонкам ($240–$360)
- Приём звонков в нерабочее время и выходные ($200–$320)
- Исходящие звонки: подтверждение записи и возвращение no-show ($490–$840)
- Исходящий обзвон лидов с квалификацией ($1 000–$1 500)

## Quickstart
```bash
git clone https://github.com/homgorn/appointmentbooker.git
cd appointmentbooker
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать appointmentbooker в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по appointmentbooker?** Поднимаю за 5–7 дней и подключаю к вашему календарю и номеру, refertur.net@gmail.com.
- **Какой технологический стек и окружение нужны для appointmentbooker?** Основной стек: Python. Направление: Telegram-боты, голос и мессенджеры / Realtime Voice & Phone Booking Agents / Inbound Phone & Appointment Booking Agents. Размер кодовой базы: 94 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для appointmentbooker?** Публичное живое демо доступно по адресу: https://appointmentbooker.ai. Работает внутри системы, которую вы уже используете — Google Calendar и номер с поддержкой на Twilio, а исходящие звонки и многошаговые сценарии в описании не показаны. Бейдж MIT в README есть, но машинно-читаемой лицензии в репозитории нет, права на переиспользование кода не подтверждены.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
