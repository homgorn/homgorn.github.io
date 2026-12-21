# blender-mcp-ai-wiki

> Статическая база знаний и набор рабочих рецептов по автоматизации 3D-сцен в Blender через Python-скрипты и MCP-серверы.

- Canonical URL: https://homgorn.github.io/ru/projects/blender-mcp-ai-wiki/
- Repository: https://github.com/homgorn/blender-mcp-ai-wiki
- Language: Python
- License: MIT
- Footprint: 7.55 MB
- Updated: 2026-11-12
- Category: Медиа, видео, аудио и 3D / Blender MCP, WebGL & 3D Graphics / Blender 3D Automation & MCP Wikis
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Live Demo: https://blender-mcp-wiki.refertur.net
- Tags: 3D и пространственные данные, Автоматизация процессов, CMS и генераторы сайтов, Python, MIT, Обслуживание LLM и локальный инференс, Маркетинг и продвижение, MCP и подключение агентов, RAG и поиск по документам, Веб-фреймворки

## How It Helps
Экономит время 3D-художникам и разработчикам при подключении ИИ-агентов к Blender и сборке повторяемых сцен.

## Commercial Model
MIT-база знаний; услуги включают настройку Blender MCP-пайплайнов и генеративных 3D-воркфлоу под студию.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Совместимость рецептов зависит от версии Blender и используемого MCP-сервера.

## Documentation Highlights
A reference corpus for driving Blender from scripts and MCP servers — prompts, setups, workflows and worked cases, published as a static site and as machine-readable JSON.
Live site · MIT License · Changelog
English · Русский
Other translations are not written yet. A README link to a file that does not
exist is the same defect as a 404 in an article, so the list stops here rather
than promising five locales.
### What this is
182 articles on automating Blender: how to call the Python API without guessing,
how to wire third-party tools into a pipeline, and what actually goes wrong when
you do. Every code example is checked against a real Blender install before it is
published — see Verification for what that means.
The same corpus is published four ways, because four kinds of reader need it
differently:
| Surface | For | Where |
| --- | --- | --- |
| Static site | humans | blender-mcp-wiki.r00m.ru |
| .md twin per article | anyone scripting against it | same URL + .md |
| llms.txt / llms-full.txt | assistants and indexes | /llms.txt |
| wikidatabase.json | your own tooling | WIKI/db/, rebuilt from source |
### Languages — the honest number
The corpus is complete in Russian and English. Spanish, German and Chinese
carry seven articles each.
That sentence is deliberate. An earlier version of this project published 790
"translations" that were the original text with a language header, and advertised
five languages. It was false, and the site now computes the number from the
published set instead of counting what it declared. Untranslated mirrors are kept
in the repository as a translation backlog; they have no page, because serving a
reader the original text under a language they chose is worse than serving them
### Repository layout
```
WIKI/ the corpus — Markdown is the source of truth prompts/ 50 task-shaped API recipes setups/ 60 third-party integrations, one tool each workflows/ 28 multi-stage pipelines cases/ 16 worked problems with numbers and post-mortems references/ 19 API and tool reference scripts/ the pipeline: build, validate, export, render db/ generated JSON, gitignored, rebuilt by the pipeline web/ the Astro 7 site → Cloudflare Pages src/lib/publish.mjs the publication rule, in one importable place scripts/ SEO and consistency gates SDD/ spec, architecture, API contract, ADRs
```
### Quick start
```
# Everything: repair, build the database, build the site, run every gate $env:PUBLIC_SITE_URL="https://blender-mcp-wiki.r00m.ru" python WIKI/scripts/run_all.py
```
```
cd web npm ci npm run all # build, test, verify, preflight npm run dev # local site
```

## Quickstart
```bash
git clone https://github.com/homgorn/blender-mcp-ai-wiki.git
cd blender-mcp-ai-wiki
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать blender-mcp-ai-wiki в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по blender-mcp-ai-wiki?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для blender-mcp-ai-wiki?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / Blender MCP, WebGL & 3D Graphics / Blender 3D Automation & MCP Wikis. Размер кодовой базы: 7.55 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для blender-mcp-ai-wiki?** Публичное живое демо доступно по адресу: https://blender-mcp-wiki.refertur.net. Совместимость рецептов зависит от версии Blender и используемого MCP-сервера.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
