# estate-ing

> Одностраничный сайт проектной организации на статике: адаптивная вёрстка и форма заявки, которая отправляется либо через PHP mail() на обычном хостинге, либо через Cloudflare Pages Functions и Resend API. В репозитории рядом лежат инструкции по деплою на Cloudflare Pages и Timeweb, конфиг wrangler, план WordPress-версии и скриншоты трёх разрешений.

- Canonical URL: https://homgorn.github.io/ru/projects/estate-ing/
- Repository: https://github.com/homgorn/estate-ing
- Language: HTML
- License: MIT
- Footprint: 22.89 MB
- Updated: 2026-12-10
- Category: SEO, AEO, GEO и рост трафика / Programmatic Local & Multilingual SEO / Multilingual Hospitality & Tourism Portals
- Category Hub: https://homgorn.github.io/ru/category/seo-aeo-geo/
- Live Demo: https://homgorn.github.io/estate-ing/
- Tags: MIT

## How It Helps
Проектной или строительной компании, которой нужен сайт с формой на почту и который должен открываться на телефоне у прорабов и заказчиков: статика не требует ни админки, ни хостинга с PHP, и страница не ломается, когда кто-то лезет править тексты.

## Commercial Model
Такой сайт делается фиксированным объёмом по $15/час: собрать по исходникам, настроить приём заявок и передать тексты, чтобы дальше клиент правил сайт сам.

## Offer & Turnaround
Собираю такой сайт с рабочей формой заявки за 3–5 дней, t.me/notview.

## Scope & Limitations
Весь контент зашит в код — новость или новый раздел добавляются правкой HTML, а не через админку. Дизайн взят как есть с эталона, под другую айдентику его придётся переделывать, и лицензия репозитория не подтверждена.

## Documentation Highlights
Одностраничный корпоративный сайт «Эстейт инжиниринг» (проектирование промышленных и гражданских объектов).
- Клиент: ООО «Эстейт инжиниринг»
- Телефон: +7 950 810 48 52
- Email: Estate.pro@mail.ru
- Рабочий сайт: https://lkproekt.ru / https://estate-ing.ru
### 📂 Структура репозитория (GitHub = файловый хаб)
```
estate-ing/ │ ├── docs/ ← РАБОЧАЯ адаптивная HTML версия (статика) │ ├── index.html ← Главная (SEO, попапы, формы) │ ├── sended.html ← Страница благодарности после отправки формы │ ├── css/ ← main/components/responsive/slick/prettyPhoto │ ├── js/ ← main.js + библиотеки │ ├── img/ ← 67 изображений │ ├── fonts/ ← IntroRegular, PTSans* │ ├── php/mail.php ← Обработчик форм (PHP mail()) — для PHP-хостинга │ ├── _headers ← Заголовки кэша (Cloudflare Pages) │ ├── _redirects ← Редиректы (Cloudflare Pages) │ ├── favicon.ico, sitemap.xml, robots.txt │ └── ... │ ├── functions/ ← Cloudflare Pages Functions (аналог mail.php для CF) │ └── api/contact.js ← Приём заявок → отправка через Resend API │ ├── wp/ ← WordPress-версия (ПЛАН, см. wp/README.md)
```
### ⚙️ Как запустить статику локально (без PHP)
```
cd docs python -m http.server 8099 # → http://localhost:8099
```
Формы требуют PHP-сервер (XAMPP / хостинг) — mail.php использует mail().
Или Cloudflare Pages (функция functions/api/contact.js + Resend) — см. DEPLOYCLOUDFLARE.md.
### 🚀 Деплой
- GitHub Pages: демо-версия https://homgorn.github.io/estate-ing/ (публикуется из docs/; форм нет — только звонок)
- Cloudflare Pages (бесплатно, без PHP): Git-интеграция → docs/, формы через Pages Function. Пошаговая инструкция: DEPLOYCLOUDFLARE.md.
- Timeweb (PHP-хостинг): формы через docs/php/mail.php. Инструкция: DEPLOYTIMEWEB.md.
### 🛠️ Основные команды git
```
git add . && git commit -m "..." && git push git remote -v # проверить origin
```
### 📌 Статус (кратко)
- Статика (docs/): адаптивная версия готова, debug+SEO сделаны, попапы синхронизированы с эталоном (12 шт.), деплой на Cloudflare Pages подготовлен (функции, sended.html, headers/redirects), демо на GitHub Pages работает. Проверка адаптива — DEV (см. STATUS.md).
- WordPress (wp/): план утверждён (CF7+Flamingo, Gutenberg-блоки кодом). Подробности — wp/README.md.
Подробности — в STATUS.md, AGENTCONTEXT.md, DEBUGREPORT.md, DEPLOYCLOUDFLARE.md.
Обновлено: 2026-08-04.

## Quickstart
```bash
git clone https://github.com/homgorn/estate-ing.git
cd estate-ing
ls -la && cat README.md
```

## FAQ
- **Как легально использовать estate-ing в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по estate-ing?** Собираю такой сайт с рабочей формой заявки за 3–5 дней, t.me/notview.
- **Какой технологический стек и окружение нужны для estate-ing?** Основной стек: HTML. Направление: SEO, AEO, GEO и рост трафика / Programmatic Local & Multilingual SEO / Multilingual Hospitality & Tourism Portals. Размер кодовой базы: 22.89 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для estate-ing?** Публичное живое демо доступно по адресу: https://homgorn.github.io/estate-ing/. Весь контент зашит в код — новость или новый раздел добавляются правкой HTML, а не через админку. Дизайн взят как есть с эталона, под другую айдентику его придётся переделывать, и лицензия репозитория не подтверждена.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
