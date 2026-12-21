# real-web-scraping-revolution-webinar

> Набор из шести Python-скриптов с вебинара: обычный Playwright, который ловится на harrods.com, тот же браузер через прокси с утечкой WebRTC, а затем создание виртуального профиля Kameleo и управление им из Playwright, настройка отпечатка и подмена canvas. Показывал это на вебинаре Pierluigi Vinciguerra из The Web Scraping Club.

- Canonical URL: https://homgorn.github.io/ru/projects/real-web-scraping-revolution-webinar/
- Repository: https://github.com/homgorn/real-web-scraping-revolution-webinar
- Language: Python
- License: MIT
- Footprint: 9 KB
- Updated: 2026-12-10
- Category: Данные, скрапинг и графы знаний / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers
- Category Hub: https://homgorn.github.io/ru/category/data-scraping-kg/
- Tags: Python, MIT, Скрапинг и сбор данных

## How It Helps
Тем, кому нужно снимать данные с сайтов с защитой от роботов, видно руками, где ломается обычный браузер и что именно добавляет виртуальный профиль, ещё до оплаты сборщика.

## Commercial Model
Это основа для услуги регулярного сбора: мониторинг цен конкурентов, остатков, цен на аукционах — разовый запуск по $15/час плюс поддержка парсера, пока он не сломался.

## Offer & Turnaround
Собираю мониторинг цен или каталога под вашу задачу, refertur.net@gmail.com.

## Scope & Limitations
Каждому примеру нужен установленный Kameleo CLI — отдельная коммерческая программа со своим тарифом, без неё они не запустятся. Скрипты 2024 года и показывают обход чужой защиты, поэтому законность такого сбора зависит от того, кому принадлежат данные, а лицензия репозитория не подтверждена.

## Documentation Highlights
On 2024-03-20 we created a webinar with Pierluigi Vinciguerra from The Web Scraping Club. During the webinar our CEO showcased Kameleo. Here we share the code that was used during the demo.
To run the following code examples, you need to run Kameleo.CLI.exe on your machine.
### 0playwrightagainstcloudflare
We use regular playwright to start chrome and visit harrods.com website, that has advanced bot-detection. After clicking on a menu item the browser gets detected.
### 0playwrightwithproxy
We set up a proxy for the browser that is started by playwright. We showcase a WebRTC Leak on Browserleaks.com
### 1createthefirstprofile
We showcase how you can create a Kameleo virtual browser profile. For more info, check out our Getting Started guide.
### 2useplaywrighttocontolthebrowser
Now we control Chroma (browser started by Kameleo) with Playwright. On harrods.com we can scrape data without any issue, despite they are using an advanced bot detection system.
### 3customizeprofilessetupproxies
A couple of examples on how you can customize the browser fingerprint of a Kameleo browser profile. Also showcasing how to set up a proxy.
We recommend you to only changing the proxy settings and keep every config option on the recommended defaults.
### 4intelligentcanvas
Showcasing the Intelligent Canvas Spoofing in Kameleo. Thanks to this feature websites with canvas fingerprinting won't detect the host machine's OS. Please read the linked article for more insights.
### 5junglefox
We ship Kameleo with 2 separate, custom-built browsers: Chroma and Junglefox. If one of the browsers is not working, it worth trying the other. IN this example we visit harrods.com with a firefox profile, that is emulated in Junglefox.
### 6mobileprofiles
Sometimes you need to emulate mobile profiles for your tasks. This is also possible with Kameleo, emulate any Android or iOS profiles.
### 7reuseprofiles
Ever needed to run profiles with persistent context? Needed to scrape data behind a login wall? With Kameleo you can simply import a previously exported profile. In this example we are loading a profile that is already logged in to Gmail and YouTube.
The imported .kameleo profile is not part of the repository for data privacy reasons

## Quickstart
```bash
git clone https://github.com/homgorn/real-web-scraping-revolution-webinar.git
cd real-web-scraping-revolution-webinar
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать real-web-scraping-revolution-webinar в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по real-web-scraping-revolution-webinar?** Собираю мониторинг цен или каталога под вашу задачу, refertur.net@gmail.com.
- **Какой технологический стек и окружение нужны для real-web-scraping-revolution-webinar?** Основной стек: Python. Направление: Данные, скрапинг и графы знаний / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers. Размер кодовой базы: 9 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для real-web-scraping-revolution-webinar?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Каждому примеру нужен установленный Kameleo CLI — отдельная коммерческая программа со своим тарифом, без неё они не запустятся. Скрипты 2024 года и показывают обход чужой защиты, поэтому законность такого сбора зависит от того, кому принадлежат данные, а лицензия репозитория не подтверждена.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
