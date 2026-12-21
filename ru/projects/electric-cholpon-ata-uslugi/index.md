# electric-cholpon-ata-uslugi

> Статический сайт на Astro, который генерирует страницы из JSON-данных: 85 видов работ в 36 населённых пунктах Иссык-Кульской области, плюс блог и каталог мастеров. Каждая страница отдаёт прямой ответ в первых ста символах, размечает FAQPage, Service и Electrician в JSON-LD, отдаёт Markdown-версию по пути /md/*.md и сводные llms.txt, а robots.txt оставлен открытым для GPTBot, ClaudeBot, PerplexityBot и Google-Extended.

- Canonical URL: https://homgorn.github.io/ru/projects/electric-cholpon-ata-uslugi/
- Repository: https://github.com/homgorn/electric-cholpon-ata-uslugi
- Language: Astro
- License: MIT
- Footprint: 2.54 MB
- Updated: 2026-12-10
- Category: SEO, AEO, GEO и рост трафика / Programmatic Local & Multilingual SEO / Local Service Programmatic SEO Sites
- Category Hub: https://homgorn.github.io/ru/category/seo-aeo-geo/
- Live Demo: https://uslugi-electrica-cholpon-ata-issyk-kol.pages.dev
- Tags: MIT

## How It Helps
Мелкому бизнесу с выездными работами, которого сейчас нет ни в поиске, ни в ответах ИИ-ассистентов: страницы закрывают всю связку «услуга плюс населённый пункт» без ручного написания сотен страниц, а та же база выгружается в CSV и JSON для рекламы и CRM.

## Commercial Model
Основной заработок — развернуть такой же сайт под другой город или нишу: собрать цены и услуги, сгенерировать, опубликовать, а дальше вести правки по $15/час.

## Offer & Turnaround
Делаю такой же сайт под ваш город и услуги за 5–10 дней, t.me/notview.

## Scope & Limitations
Сайт-витрина без приёма заявок: формы, CRM и рекламная статистика не подключены. Это портфолио-инстанс на 383 страницы под одного клиента в одном регионе, и лицензия репозитория не подтверждена — права на переиспользование кода надо уточнять отдельно.

## Documentation Highlights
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

## Backed Client Services
- Пайплайн программной генерации страниц из данных ($1 225–$2 100)
- Аудит цитирования бренда в ответах ИИ ($100–$240)
- Пакет оптимизации под AEO/GEO ($875–$1 750)
- Авторские страницы и сущности бренда (E-E-A-T) ($40–$100)
- Лендинги под филиалы и города ($200–$440)
- Шаблон для программатик-SEO ($420–$980)

## Quickstart
```bash
git clone https://github.com/homgorn/electric-cholpon-ata-uslugi.git
cd electric-cholpon-ata-uslugi
npm install && npm run build
```

## FAQ
- **Как легально использовать electric-cholpon-ata-uslugi в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по electric-cholpon-ata-uslugi?** Делаю такой же сайт под ваш город и услуги за 5–10 дней, t.me/notview.
- **Какой технологический стек и окружение нужны для electric-cholpon-ata-uslugi?** Основной стек: Astro. Направление: SEO, AEO, GEO и рост трафика / Programmatic Local & Multilingual SEO / Local Service Programmatic SEO Sites. Размер кодовой базы: 2.54 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для electric-cholpon-ata-uslugi?** Публичное живое демо доступно по адресу: https://uslugi-electrica-cholpon-ata-issyk-kol.pages.dev. Сайт-витрина без приёма заявок: формы, CRM и рекламная статистика не подключены. Это портфолио-инстанс на 383 страницы под одного клиента в одном регионе, и лицензия репозитория не подтверждена — права на переиспользование кода надо уточнять отдельно.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
