# Локальный сайт услуг в Чолпон-Ате

> Локальное SEO под регион Иссык-Куль, мгновенные кнопки связи в WhatsApp и минимальный вес страницы.

- Canonical: https://homgorn.github.io/ru/cases/electric-cholpon-ata-uslugi/
- Project Dossier: https://homgorn.github.io/ru/projects/electric-cholpon-ata-uslugi/
- GitHub: https://github.com/homgorn/electric-cholpon-ata-uslugi
- Live HTTP 200: https://uslugi-electrica-cholpon-ata-issyk-kol.pages.dev
- Stack & License: Astro · MIT

## Architecture Breakdown
- 1. Исходная задача: Локальное SEO под регион Иссык-Куль, мгновенные кнопки связи в WhatsApp и минимальный вес страницы.
- 2. Открытая архитектура (Astro, MIT): Реализована в публичном репозитории homgorn/electric-cholpon-ata-uslugi (astro) — без проприетарного вендор-лока и скрытой ежемесячной подписки.
- 3. Верификация и контроль качества: Подтверждена открытой кодовой базой, проверками структуры и живым деплоем HTTP 200 (https://uslugi-electrica-cholpon-ata-issyk-kol.pages.dev) — без придуманных цифр ROI или утечек приватных данных.
- 4. Модель коммерческой адаптации: Основной заработок — развернуть такой же сайт под другой город или нишу: собрать цены и услуги, сгенерировать, опубликовать, а дальше вести правки по $15/час.

## README Highlights
Programmatic SEO/AEO/GEO сайт: 85 услуг × 36 населённых пунктов Иссык-Кульской области (Чолпон-Ата, Бостери, Тамчы, Корумду, Ананьево, Григорьевка, Балыкчы, Каракол и др.), блог, каталог мастеров.
Live: https://uslugi-electrica-cholpon-ata-issyk-kol.pages.dev
### Что внутри
| Раздел | URL | Страниц |
| --- | --- | --- |
| Услуги-ядро | /uslugi/[категория]/[услуга]/ | 85 |
| Гео-лендинги | /[услуга]-v-[село]/ | 210 |
| Локации-хабы | /lokacii/[локация]/ | 36 |
| Категории | /uslugi/[категория]/ | 10 |
| Теги | /tagi/[тег]/ | 18 |
| Блог | /blog/[статья]/ | 10+ |
| Прайс, мастера, FAQ | /ceny/, /mastera/, /faq/ | 6 |
### Оптимизация под нейронки (AEO/GEO)
- Прямой ответ на запрос в первых 100 символах каждой страницы
- FAQPage + Service + Electrician + BreadcrumbList JSON-LD везде
- Markdown-версия каждой страницы: /md/[путь].md, агрегаты /llms.txt, /llms-full.txt
- robots.txt открыт для GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot
- Цитаты трастовых источников (ПУЭ, Нацстат КР, локальные прайсы) со ссылками
### Стек
Astro 5 (static) → Cloudflare Pages. Данные: data/.json → SQLite (data/db.sqlite) → экспорт CSV/JSON.
```
npm install npm run build # генерация контента + сборка + QA-валидация npm run deploy # wrangler pages deploy
```
### Документация
- docs/brief.md, docs/prd.md, docs/architecture.md — BMAD-артефакты
- docs/specs/ — конституция качества (Spec Kit): контент, SEO/AEO/GEO, данные
- docs/research/ — ресёрч цен, услуг, локаций, конкурентов с источниками
- docs/roadmap.md — TODO: Telegram-бот, домен, каталог мастеров, пайплайн блога
### Контакты
Telegram refertur.net@gmail.com · WhatsApp +7996555707267

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
