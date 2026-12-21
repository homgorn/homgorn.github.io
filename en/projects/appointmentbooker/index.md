# appointmentbooker

> A Python voice agent that answers on a Twilio number, uses a dedicated classifier to work out the caller's intent, handles simple requests in code and hands complex ones to an LLM, writes the appointment into Google Calendar and confirms it by SMS. Anything outside the script goes to a human.

- Canonical URL: https://homgorn.github.io/en/projects/appointmentbooker/
- Repository: https://github.com/homgorn/appointmentbooker
- Language: Python
- License: MIT
- Footprint: 94 KB
- Updated: 2026-12-10
- Category: Telegram Bots, Voice & Messaging / Realtime Voice & Phone Booking Agents / Inbound Phone & Appointment Booking Agents
- Category Hub: https://homgorn.github.io/en/category/bots-messaging-voice/
- Live Demo: https://appointmentbooker.ai
- Tags: AI agents and orchestration, APIs and integrations, Python, MIT, Messengers and chatbots, Speech: recognition and synthesis, Voice agents and telephony

## How It Helps
HVAC companies, plumbers and electricians get calls at 9pm and at weekends; booking runs around the clock so staff time goes to actual jobs, and the SMS confirmation cuts no-shows.

## Commercial Model
It runs as a monthly subscription for a service company: setup at $15/hour, then a retainer for support and new scenarios. The payback is measured in bookings recovered rather than in operator hours.

## Offer & Turnaround
I set it up in 5-7 days, wired to your calendar and number, refertur.net@gmail.com.

## Scope & Limitations
It works inside the stack you already run — Google Calendar plus a number with Twilio support — and outbound calls and multi-step scenarios are not shown in the description. The README carries an MIT badge, but there is no machine-readable licence file in the repository, so reuse rights are unconfirmed.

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
- AI Receptionist (24/7 inbound call answering) ($700–$1 050)
- AI Appointment Booking by Phone ($560–$840)
- Inbound Lead Qualification ($240–$360)
- After-Hours & Weekend Answering ($200–$320)
- Outbound Reminder & No-Show Calls ($490–$840)
- Outbound Qualification Call Campaign ($1 000–$1 500)

## Quickstart
```bash
git clone https://github.com/homgorn/appointmentbooker.git
cd appointmentbooker
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can appointmentbooker be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to appointmentbooker?** I set it up in 5-7 days, wired to your calendar and number, refertur.net@gmail.com.
- **What runtime stack and dependencies does appointmentbooker use?** Primary language: Python. Taxonomy: Telegram Bots, Voice & Messaging / Realtime Voice & Phone Booking Agents / Inbound Phone & Appointment Booking Agents. Verified code footprint: 94 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for appointmentbooker?** Live public deployment: https://appointmentbooker.ai. It works inside the stack you already run — Google Calendar plus a number with Twilio support — and outbound calls and multi-step scenarios are not shown in the description. The README carries an MIT badge, but there is no machine-readable licence file in the repository, so reuse rights are unconfirmed.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
