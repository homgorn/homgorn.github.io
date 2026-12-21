# cifra

> Боевой проект: полный аудит сайта типографии «Цифра» из Ижевска с выгрузкой данных из Вебмастера и Метрики, разбором конкурентов и техникой, ошибками по GEO. В репозитории лежат спецификации, валидаторы и воркер, а отчётный сайт на 22 страницы с 40 графиками собирается и публикуется на GitHub Pages автоматически каждую неделю.

- Canonical URL: https://homgorn.github.io/ru/projects/cifra/
- Repository: https://github.com/homgorn/cifra
- Language: Python
- License: MIT
- Footprint: 237.77 MB
- Updated: 2026-12-04
- Category: E-Commerce, SaaS и FinTech / FinTech, Valuation & Market Analytics / Online Business Valuation & FinTech Hubs
- Category Hub: https://homgorn.github.io/ru/category/commerce-saas-fintech/
- Live Demo: https://homgorn.github.io/cifra/
- Tags: Python, MIT

## How It Helps
Владельцу локального бизнеса, который не понимает, откуда приходят его 300 посещений и что чинить первым. Он получает не список советов, а отчёт, где по каждому каналу видно, где потеряно, с планом работ и понятным итогом.

## Commercial Model
Это ровно тот аудит, который я делаю как услуга: за неделю собираю отчёт по вашему городу и нише, с графиками, разбором конкурентов и списком задач по приоритету. Дальше ведение по метрикам идёт отдельным ежемесячным отчётом.

## Offer & Turnaround
Делаю такой же аудит для вашей ниши за неделю: данные, графики, разбор конкурентов, план работ. $15/час, refertur.net@gmail.com.

## Scope & Limitations
Репозиторий заточен под одного реального клиента и его доступы в API Яндекса — это кейс, а не готовый инструмент, который можно запустить на любом сайте. Выгрузка требует секрет YANDEX_OAUTH_TOKEN в настройках репозитория и ротации примерно раз в полгода, а цель «x3–5 органики за 6–12 месяцев» пока цель, а не достигнутый результат.

## Documentation Highlights
Аудит типографии «Цифра» (Ижевск, цифра18.рф): техника, контент, конкуренты,
Вебмастер, Метрика, GEO. Цель: x3–5 органики за 6–12 месяцев.
### Быстрый старт
```
rem Отчётный сайт локально (22 страницы, офлайн-графики) cd reports\cifra18-audit python -m http.server 8000 rem → http://localhost:8000/
```
```
# Проверки (всё должно быть зелёным) python scripts/export/validate_report.py # сайт: 40 графиков, 28 URL python scripts/export/validate_worker.py # воркер Cloudflare node scripts/export/smoke_wm_js.js # smoke графиков и таблиц
```
### Структура
| Папка | Что внутри |
| --- | --- |
| reports/cifra18-audit/ | Отчётный сайт (22 html, Chart.js локально, данные из js/-data.js) |
| brain/wiki/ | Вики: webmasteranalytics/, metrikaanalytics/, сессии, база знаний |
| scripts/export/ | Конвейеры: парсинг, сборки данных, валидации, деплой |
| specs/ | SDD-спеки (spec → plan → tasks), см. specs/README.md |
| webmaster/, metrika/ | Сырые выгрузки из кабинетов (не трогать руками) |
| topvisor/ | Позиции и ключи (API, scripts/tv.py) |
| CLIENTREPORT.md | Отчёт для клиента |
### Секреты
Только в локальном .env (см. .env.example), в git не попадает.
Для API нужен YANDEXOAUTHTOKEN — получение: yandexsetup.bat
(без аргументов печатает ссылку авторизации).
### Деплой сайта
Деплоит GitHub Actions из ветки main (Settings → Pages → Source: GitHub Actions).
Локально достаточно запустить:
```
deploy_github_pages.bat REM push в origin main deploy_github_pages.bat --login REM вход браузером, без токена deploy_github_pages.bat <repo-url> REM сменить remote
```
Дальше Actions сам валидирует сайт и публикует его на
Settings → Secrets → Actions нужен еженедельной выгрузке (ротация раз в ~180 дней).
### SDD
Никакой код без спеки (specs/), никакой деплой без зелёной валидации.

## Quickstart
```bash
git clone https://github.com/homgorn/cifra.git
cd cifra
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать cifra в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по cifra?** Делаю такой же аудит для вашей ниши за неделю: данные, графики, разбор конкурентов, план работ. $15/час, refertur.net@gmail.com.
- **Какой технологический стек и окружение нужны для cifra?** Основной стек: Python. Направление: E-Commerce, SaaS и FinTech / FinTech, Valuation & Market Analytics / Online Business Valuation & FinTech Hubs. Размер кодовой базы: 237.77 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для cifra?** Публичное живое демо доступно по адресу: https://homgorn.github.io/cifra/. Репозиторий заточен под одного реального клиента и его доступы в API Яндекса — это кейс, а не готовый инструмент, который можно запустить на любом сайте. Выгрузка требует секрет YANDEX_OAUTH_TOKEN в настройках репозитория и ротации примерно раз в полгода, а цель «x3–5 органики за 6–12 месяцев» пока цель, а не достигнутый результат.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
