# career-intelligence-platform

> Spec-driven платформа на Python для доказательной аналитики профессий, навыков и карьерных траекторий в эпоху ИИ.

- Canonical URL: https://homgorn.github.io/ru/projects/career-intelligence-platform/
- Repository: https://github.com/homgorn/career-intelligence-platform
- Language: Python
- License: MIT
- Footprint: 445 KB
- Updated: 2026-11-22
- Category: ИИ-агенты и автоматизация / Agent Skills, Prompts & Blueprints / Reusable Agent Skills & Prompt Packs
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Tags: ИИ-агенты и оркестрация, Автоматизация процессов, Python, MIT, Обслуживание LLM и локальный инференс, MCP и подключение агентов, Промпты и работа с моделями, RAG и поиск по документам

## How It Helps
Помогает структурировать данные о спросе на навыки, ролях и требованиях рынка на основе проверяемых источников.

## Commercial Model
MIT-платформа; подходит для кастомизации под HR-аналитику, EdTech и корпоративные базы компетенций.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Аналитические выводы зависят от подключённых источников вакансий и регулярности обновления данных.

## Documentation Highlights
Spec-driven execution platform where every claim carries provenance,
every decision has a version, and no stage advances without passing a gate.
English · Русский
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
- **Как легально использовать career-intelligence-platform в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по career-intelligence-platform?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для career-intelligence-platform?** Основной стек: Python. Направление: ИИ-агенты и автоматизация / Agent Skills, Prompts & Blueprints / Reusable Agent Skills & Prompt Packs. Размер кодовой базы: 445 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для career-intelligence-platform?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Аналитические выводы зависят от подключённых источников вакансий и регулярности обновления данных.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
