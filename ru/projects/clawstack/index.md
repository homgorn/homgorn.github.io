# clawstack

> Набор стартовых конфигураций и шаблонов рабочего пространства для OpenClaw: бюджетный и полностью бесплатный конфиги, правила распределения задач по моделям, рекомендации по безопасности для локальной машины и VPS, четыре стартовых скилла и скрипты установки. Внутри же честное описание границы между открытой частью и платными слоями — хостинг, миграция, поддержка.

- Canonical URL: https://homgorn.github.io/ru/projects/clawstack/
- Repository: https://github.com/homgorn/clawstack
- Language: HTML
- License: MIT
- Footprint: 175 KB
- Updated: 2026-03-16
- Category: ИИ-агенты и автоматизация / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Live Demo: https://homgorn.github.io/clawstack/
- Tags: MIT

## How It Helps
Тому, кто уже запустил OpenClaw, но счета выше ожидаемого, а конфигурация живёт на одной машине и не воспроизводится на второй. Смысл — предсказуемый счёт и настройки, которые можно передать коллеге.

## Commercial Model
Ставлю и настраиваю под ваш аккаунт: подбор моделей под бюджет, перенос конфигов, настройка ограничений и мониторинга. Отдаю уже работающий инстанс плюс документацию по вашему железу.

## Offer & Turnaround
Собираю и отдаю работающий инстанс под ваш аккаунт с бюджетными конфигами и мониторингом, от $15/час. t.me/notview

## Scope & Limitations
Сам README прямо говорит: это стартовый набор, а не готовый хостинговый продукт, и цифра «минус 80% расходов» — заявление описания, не измеренный результат. Платные слои (хостинг, мониторинг, премиум-скиллы) существуют пока как план, папка old — архив, а не актуальная документация.

## Documentation Highlights
OpenClaw deployment toolkit focused on three things: lower running cost, safer defaults, and a clean path from self-hosted use to an optional paid service layer.
Quick Start · Context Map · Open-Core Model · Docs Index · Roadmap · Research Spec
### Why this repo exists
Most OpenClaw setups fail in one of four places:
- they are too expensive for day-to-day usage;
- they ship with unsafe defaults or weak operational hygiene;
- they are hard to reproduce across machines and teams;
- they jump from "DIY notes" straight to "pay us" without a usable open-source core.
ClawStack is intended to solve that with a docs-first, config-first public repo:
- starter configs for budget and free setups;
- workspace templates for model discipline and task routing;
- security guidance for local and VPS deployments;
- starter skills and operational patterns;
- an optional paid layer for setup, hosting, support, and premium integrations.
### Product split
The safest model here is open-core, but with strict boundaries.
| Layer | What users get | How it should be sold |
| --- | --- | --- |
| Open source | Configs, docs, workspace templates, starter skills, self-hosting path | Free, fully usable, no lock-in |
| Service layer | Done-for-you setup, migration, support, hardening, custom integrations | One-time and recurring services |
| Hosted product | Dashboard, managed updates, billing, team controls, alerts | Optional SaaS later, not required for core value |
What should stay open:
- all baseline configs needed to self-host;
- all security guidance and safe default patterns;
- starter skills and workspace templates;
- migration path in and out of the paid layer.
What can be paid without damaging trust:
- setup and migration work;
- managed hosting and monitoring;
- premium skill packs and vertical integrations;
- team dashboards, billing, analytics, and SLA-backed support.
More detail: docs/open-core-model.md
### Current public scope
This repository is intentionally honest about its current state.
- It is a real public starter kit now.
- It is not yet a full hosted product.
- The source research is in the root markdown files.
- The old/ folder is archive material, not canonical product truth.
Public assets available now:
- configs/openclaw-budget.json
- configs/openclaw-free.json
- workspace/SOUL.md
- workspace/AGENTS.md
- workspace/COSTRULES.md
- workspace/HEARTBEAT.md
- skills/weekly-intel/SKILL.md
- skills/config-audit/SKILL.md
- skills/provider-watch/SKILL.md
- skills/incident-brief/SKILL.md
### Quick start
1. Read docs/quick-start.md.
2. Pick a config from configs/README.md.

## Backed Client Services
- Аудит и снижение расходов на LLM ($500–$900)
- Семантический кэш и компрессия промптов ($400–$700)
- Ежемесячный ретейнер по LLM-оптимизации ($200–$400)
- Аудит и оптимизация расходов на ИИ-модели ($60–$160)
- Настройка хостинга, CDN и кэша страниц ($80–$200)

## Quickstart
```bash
git clone https://github.com/homgorn/clawstack.git
cd clawstack
ls -la && cat README.md
```

## FAQ
- **Как легально использовать clawstack в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по clawstack?** Собираю и отдаю работающий инстанс под ваш аккаунт с бюджетными конфигами и мониторингом, от $15/час. t.me/notview
- **Какой технологический стек и окружение нужны для clawstack?** Основной стек: HTML. Направление: ИИ-агенты и автоматизация / Agent Skills, Prompts & Blueprints / LLM Cost & Quality Benchmarks. Размер кодовой базы: 175 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для clawstack?** Публичное живое демо доступно по адресу: https://homgorn.github.io/clawstack/. Сам README прямо говорит: это стартовый набор, а не готовый хостинговый продукт, и цифра «минус 80% расходов» — заявление описания, не измеренный результат. Платные слои (хостинг, мониторинг, премиум-скиллы) существуют пока как план, папка old — архив, а не актуальная документация.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
