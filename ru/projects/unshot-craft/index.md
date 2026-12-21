# unshot-craft

> Поисковый индекс, LLM-вики и многоязычный статический сайт-спутник для motion-design и видео-воркфлоу video-shotcraft.

- Canonical URL: https://homgorn.github.io/ru/projects/unshot-craft/
- Repository: https://github.com/homgorn/unshot-craft
- Language: Python
- License: Apache-2.0
- Footprint: 82.18 MB
- Updated: 2026-11-11
- Category: Данные, скрапинг и графы знаний / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters
- Category Hub: https://homgorn.github.io/ru/category/data-scraping-kg/
- Tags: ИИ-агенты и оркестрация, Базы данных и хранилища, Дизайн и интерфейсы, Python, Apache 2.0, Обслуживание LLM и локальный инференс, Локализация и переводы, Видео и монтаж

## How It Helps
Делает рецепты, стили и сценарии видеопроизводства удобными для поиска людьми и ИИ-агентами.

## Commercial Model
MIT-проект; шаблон для запуска нишевых вики-порталов и баз знаний с i18n и поддержкой нейропоиска.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Контентная ценность привязана к экосистеме video-shotcraft и требует актуализации при выходе новых версий.

## Documentation Highlights
An index, a wiki and a site for video-shotcraft — an open-source Apache-2.0
agent skill (10.1k stars) that turns Claude Code or Codex into a motion-design
studio: 157 shot recipe cards, 218 tuned Remotion demos, 154 sound effects and a
validated 36.2-second promo template.
We build beside that project, under our own brand, with upstream pinned and
credited.
### What is here
| platform/ingest/ | upstream tree → SQLite. 24 tables, 4 FTS5 indexes, zero dependencies |
| --- | --- |
| platform/db/shotcraft.db | the single source of truth: cards, styles, media, parameters, pitfalls, motion grammar, methodology, licences, research |
| platform/wiki/buildwiki.py | DB → wiki/. Deterministic; hand-editing is a bug |
| wiki/ | generated LLM wiki: llms.txt, llms-full.txt, 157 card pages, 10 domain docs, OpenAPI contract |
| platform/query.py | agent CLI — cards, search in any language, params, pitfalls, rules, licences |
| platform/mirrorsite.py | mirrors the live site including the mp4 previews that are not in git |
| site/ | our i18n rebuild of the gallery (9 locales) — see ADR-0004 |
| docs/ | architecture, 6 ADRs, monetization research |
| specs/ | SDD: vision, feature-list.json (the work ledger) |
| upstream/video-shotcraft/ | read-only clone, git-ignored, never edited |
### Quick start
```
scripts\init.ps1 # clone upstream if needed, ingest, build the wiki
```
```
$env:PYTHONIOENCODING = "utf-8" python platform/query.py stats python platform/query.py cards --energy high --max-frames 60 python platform/query.py card crash-zoom-punch python platform/query.py search 弹簧 # works in zh, en and slugs python platform/query.py rules python platform/query.py licenses
```
### What we extract that upstream never exposes
| data | count |
| --- | --- |
| tuned parameters from 参数表 | 1,057 |
| pitfalls from 已知坑 (3 marked 命门) | 792 |
| easing/spring/timing extracted from demos//.tsx | 1,897 across 13 kinds |
| aesthetic rules parsed from references/aesthetic-rules.md | 27 |
The motion grammar exists only as literals inside the TSX. Nothing upstream
indexes it. That data is the most reusable thing in this repo.
### Read these first
1. docs/architecture/README.md — how it all fits
2. specs/vision.md — what we are building and what we are not
3. wiki/index.md — the generated knowledge base
4. docs/monetization/brainstorm.md — how this makes money
5. AGENTS.md — conventions and hard rules
### Three constraints that shape everything
- The Apache-2.0 core is free to fork and resell. Anything we sell must be an
outcome, a service, or support.
- video-talkcraft is PolyForm Noncommercial. A hard boundary, because it binds
whoever ships the code: we do not deliver it commercially.

## Quickstart
```bash
git clone https://github.com/homgorn/unshot-craft.git
cd unshot-craft
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать unshot-craft в коммерческом проекте?** Пермиссивная лицензия Apache-2.0: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по unshot-craft?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для unshot-craft?** Основной стек: Python. Направление: Данные, скрапинг и графы знаний / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters. Размер кодовой базы: 82.18 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для unshot-craft?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Контентная ценность привязана к экосистеме video-shotcraft и требует актуализации при выходе новых версий.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
