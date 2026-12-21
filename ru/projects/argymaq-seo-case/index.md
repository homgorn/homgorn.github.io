# argymaq-seo-case

> Статический отчёт технического SEO-аудита для туристического проекта argymaq.kg (конные туры, Каракол): замеры, поэтапный план и проверяемые метрики.

- Canonical URL: https://homgorn.github.io/ru/projects/argymaq-seo-case/
- Repository: https://github.com/homgorn/argymaq-seo-case
- Language: Python
- License: MIT
- Footprint: 661 KB
- Updated: 2026-11-28
- Category: SEO, AEO, GEO и рост трафика / Technical SEO & Competitor Audits / Reproducible SEO Audit Reports
- Category Hub: https://homgorn.github.io/ru/category/seo-aeo-geo/
- Live Demo: https://homgorn.github.io/argymaq-seo-case/
- Tags: Аналитика и отчётность, CMS и генераторы сайтов, Python, MIT, Маркетинг и продвижение, Веб-фреймворки

## How It Helps
Показывает методологию доказуемого SEO-аудита и служит шаблоном отчётности для туристических и сервисных сайтов.

## Commercial Model
MIT-кейс; привлекает клиентов на аналогичный технический SEO/AEO/GEO-аудит и внедрение исправлений.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Кейс отражает состояние конкретного сайта на момент замеров и требует свежих прогонов для других доменов.

## Documentation Highlights
Static audit report for the argymaq.kg website — a horseback tour operator in Karakol, Kyrgyzstan.
The case is presented as a standalone client-facing report, not as a portfolio piece:
what was found, what each issue means for revenue, and in what order to fix.
Live report: https://homgorn.github.io/argymaq-seo-case/
### What this repository is
- A reproducible SEO audit of argymaq.kg (measured 14–15 November 2026).
- A static website presenting the audit: findings in plain language, a phased plan, and the measurements behind every claim.
- The scripts and data required to re-run the audit.
The site does not advertise any agency or sell anything. It documents one website, one audit.
### The numbers that started it
| Metric | Found | Source |
| --- | --- | --- |
| Image weight on one tour page | 150.4 MB | measured, HEAD requests on 54 files |
| Median server response time | 4.33 s | measured, 5 runs |
| Meta descriptions | 0 of 14 pages | measured |
| schema.org markup blocks | 0 across 15 URLs | measured |
| Analytics installed | none | measured |
| Contact forms | 0 | measured |
Deep-audit findings (infrastructure): the site exposes the administrator login (ARGYMAQKG via the REST API and /?author=1), the exact WordPress version (7.1.4) in the generator meta tag and RSS feed, and the login form at /wp-login.php without rate limiting. xmlrpc.php is correctly blocked.
### What is inside
```
argymaq.kg-audit/ This case only. Developer portfolio lives in homgorn/homgorn.github.io ├── site/ Static report site (Astro 5 + Tailwind 4) ← built to docs/, served by Pages ├── docs/ │ ├── reports/ Audit reports (RU, EN) │ ├── research/ Competitor benchmark, GEO, local maps, market prices │ ├── wiki/ LLM-readable wiki of the audit findings │ └── STATUS.md Project status ├── scripts/ 11 Python scripts reproducing the audit ├── research/ Raw competitor data └── data/ SQLite knowledge base + JSONL export
```
### Reading the report
| Section | Route | What it answers |
| --- | --- | --- |
| Contents | / | What was measured and how this report is built |
| Audit | /audit/ | What was found, severity by severity |
| Plan | /plan/ | What to fix first, in four priority bands |
| Work | /work/ | What has been done so far |
| Results | /result/ | The before-figures, measured |
### Source marks in the docs
| Mark | Meaning |
| --- | --- |
| [measured] | verified by direct request; reproducible |
| [reported] | taken from an external source with URL and date |
| [inferred] | logical conclusion, not a direct measurement |
| [panel] | requires panel access the audit did not have |
No figure is invented. Where data was unavailable, the gap is stated, not filled.
### Re-run the audit

## Quickstart
```bash
git clone https://github.com/homgorn/argymaq-seo-case.git
cd argymaq-seo-case
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать argymaq-seo-case в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по argymaq-seo-case?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для argymaq-seo-case?** Основной стек: Python. Направление: SEO, AEO, GEO и рост трафика / Technical SEO & Competitor Audits / Reproducible SEO Audit Reports. Размер кодовой базы: 661 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для argymaq-seo-case?** Публичное живое демо доступно по адресу: https://homgorn.github.io/argymaq-seo-case/. Кейс отражает состояние конкретного сайта на момент замеров и требует свежих прогонов для других доменов.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
