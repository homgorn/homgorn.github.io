# alibaba-ali-temu-affiliate-platform

> Платформа на TypeScript для загрузки фидов AliExpress/Temu, честной истории цен и расчёта полной стоимости доставки со статическим HTML и LLM-двойниками (.md).

- Canonical URL: https://homgorn.github.io/ru/projects/alibaba-ali-temu-affiliate-platform/
- Repository: https://github.com/homgorn/alibaba-ali-temu-affiliate-platform
- Language: TypeScript
- License: MIT
- Footprint: 794 KB
- Updated: 2026-11-12
- Category: SEO, AEO, GEO и рост трафика / AEO, GEO, JSON-LD & llms.txt / llms.txt & AI Discovery Compilers
- Category Hub: https://homgorn.github.io/ru/category/seo-aeo-geo/
- Tags: TypeScript, MIT, Обслуживание LLM и локальный инференс, Маркетинг и продвижение

## How It Helps
Позволяет запускать витрины сравнения товаров с прозрачной историей цен и готовой структурой под поисковики и ИИ-поиск.

## Commercial Model
MIT-код; заработок на разворачивании нишевых партнёрских витрин и подключении товарных фидов.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Зависит от партнёрских API-ключей и регулярного обновления прайс-фидов.

## Documentation Highlights
Give people an answer they cannot get from a search engine — and earn from
their decision.
A static-first, LLM-discoverable affiliate platform: product ingestion from
affiliate APIs, honest price history, and true landed-cost computation.
Status: Phase 0–2 complete. Phase 3 (engine) complete + site prototype: 24 tables, 152
tests, 16 features independently verified (F002-F004, F007-F014, F016-F020 — incl. F018 static pages, F019 llms.txt/robots.txt/sitemap, F020 L7 guard). Live API still needs credentials. North star: first real commission received.
### What makes this different
Most affiliate content is a link with a sentence around it. This project is built
the other way round:
| Principle | What it means concretely |
| --- | --- |
| Landed cost, honestly | Item + shipping + duty + VAT + delivery time — and an explicit statement of what could not be determined. An unknown is shown as unknown, never as zero. |
| Fake-discount detection | Distinguishing a real 40% cut from a price inflated for 30 days and "discounted" back to normal. |
| Invisible to nobody | Every page ships complete HTML on the server. .md twins, llms.txt, and Link: headers so AI answer engines can read us cheaply. |
| Some things are excluded | Safety-critical categories (batteries, chargers, PPE, baby goods) are excluded entirely, not warned about. A safety failure injures someone. |
| Never fabricate | Unverified facts are marked UNVERIFIED with what was attempted. An honest gap beats a confident guess. |
### Why "static-first" is not a preference
LLM crawlers cannot be relied upon to execute JavaScript. If content only exists
after hydration, it may never be seen. Designing for "no JS" is safe under every
hypothesis about crawler behaviour; designing for "JS is rendered" is safe under
none. Verified against OpenAI's crawler documentation and the llms.txt v2 spec —
see docs/wiki/50-strategy-traffic/LLM-DISCOVERABILITY.md.
### Current state
### What the research found
| Finding | Confidence |
| --- | --- |
| AliExpress Affiliate API is real and fully documented — 11 endpoints, TOP protocol, hmac/md5 signing, gateway gw.api.taobao.com/router/rest | 8/10 |
| shiptocountry returns destination-country pricing under that country's tax policy — this makes landed cost a lookup, not a customs simulation | 8/10 |
| hotproduct.download is a bulk feed that includes promotionlink — ready-made affiliate links | 8/10 |
| Temu has no public API — both partner pages are JavaScript shells. No module will be built | 7/10 |
| Amazon's PA-API 5 is deprecated and now returns AccessDenied. Any pre-2025 Amazon tutorial is dead on arrival | 9/10 |
| Alibaba.com B2B affiliate exists (up to 15%) but requires TradeCompleted and blocks all MMP attribution | 9/10 |
| Cookie window is 3 days and commission is 0–9% nominal (up to 90% on Hot Products) — the binding constraint on all traffic strategy | 7/10 |

## Quickstart
```bash
git clone https://github.com/homgorn/alibaba-ali-temu-affiliate-platform.git
cd alibaba-ali-temu-affiliate-platform
npm install && npm run build
```

## FAQ
- **Как легально использовать alibaba-ali-temu-affiliate-platform в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по alibaba-ali-temu-affiliate-platform?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для alibaba-ali-temu-affiliate-platform?** Основной стек: TypeScript. Направление: SEO, AEO, GEO и рост трафика / AEO, GEO, JSON-LD & llms.txt / llms.txt & AI Discovery Compilers. Размер кодовой базы: 794 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для alibaba-ali-temu-affiliate-platform?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Зависит от партнёрских API-ключей и регулярного обновления прайс-фидов.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
