# PostTube

> Плагин для WordPress, который после публикации поста прогоняет текст через Google Text-to-Speech, получает аудио и собирает из него видео с обложкой. Ставится как обычный плагин: загрузить zip, активировать, вписать ключ Google API, выбрать язык, голос и параметры видео.

- Canonical URL: https://homgorn.github.io/ru/projects/posttube/
- Repository: https://github.com/homgorn/PostTube
- Language: CSS
- License: MIT
- Footprint: 2.35 MB
- Updated: 2026-12-10
- Category: Веб, Astro, CMS и дизайн-системы / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents
- Category Hub: https://homgorn.github.io/ru/category/web-astro-cms/
- Tags: MIT

## How It Helps
Подойдёт блогеру или продавцу, у которого много текстовых постов и нет времени на монтаж: ролики появляются сами после публикации, то есть для соцсетей и площадок, где нужен видеоконтент, материал готов без съёмки.

## Commercial Model
Продаю не плагин, а его настройку и доработку: ставлю за 1–2 часа, меняю TTS на другого провайдера, добавляю шаблоны, субтитры и запуск по расписанию, всё по $15/час.

## Offer & Turnaround
Ставлю и настраиваю за 1–2 часа на вашем хостинге, дальше доработки под ваш шаблон по $15/час.

## Scope & Limitations
Один запрос к Google TTS ограничен 5000 символами, длинные посты придётся резать, а без ключа Google API плагин не работает вовсе. Заголовок плагина заявляет GPLv2+, но файла лицензии в репозитории нет, и текст под WP 5.5 с PHP 7.2 — это 2020 год, совместимость с современным PHP надо проверять.

## Documentation Highlights
=== PostTube Video Generator ===
Contributors: senols
Tags: video, audio
Requires at least: 5.1
Tested up to: 5.5
Requires PHP: 7.2
Stable tag: 4.3
License: GPLv2 or later
License URI: http://www.gnu.org/licenses/gpl-2.0.html
PostTube is a plugin that convert your WordPress post to video.
== Description ==
PostTube is a plugin that convert your WordPress post to video.
Once you publish a post, PostTube convert that post content into audio speech then convert it again into a video.
PostTube uses Google Text-to-Speech API. So you need to get API key from Google in order to use the plugin.
Total characters per request is 5000.
== Installation ==
1. Upload PostTube.zip to the /wp-content/plugins/ directory
2. Activate the plugin through the 'Plugins' menu in WordPress
3. Check system requirements and make sure all required extensions are installed.
4. Setup Google Text-to-Speech API.
5. Select language and voice.
6. Configure video settings and import a sample image for your videos.
== Frequently Asked Questions ==
= How it generates video from a post? =
PostTube converts your post content into a audio speech then a video.
== Changelog ==
= 1.0.0 =
- First release.

## Quickstart
```bash
git clone https://github.com/homgorn/PostTube.git
cd PostTube
ls -la && cat README.md
```

## FAQ
- **Как легально использовать PostTube в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по PostTube?** Ставлю и настраиваю за 1–2 часа на вашем хостинге, дальше доработки под ваш шаблон по $15/час.
- **Какой технологический стек и окружение нужны для PostTube?** Основной стек: CSS. Направление: Веб, Astro, CMS и дизайн-системы / WordPress & Headless CMS Automation / Self-Hosted WordPress AI Agents. Размер кодовой базы: 2.35 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для PostTube?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Один запрос к Google TTS ограничен 5000 символами, длинные посты придётся резать, а без ключа Google API плагин не работает вовсе. Заголовок плагина заявляет GPLv2+, но файла лицензии в репозитории нет, и текст под WP 5.5 с PHP 7.2 — это 2020 год, совместимость с современным PHP надо проверять.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
