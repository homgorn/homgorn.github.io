# old-soviet-video

> Скрипты на Python, которые выкачивают список всех роликов канала через yt-dlp, добирают метаданные с докачкой и повторами, а затем генерируют статический сайт: главная с топом по просмотрам, каталог с поиском, страницы роликов с iframe-плеером и JSON-LD VideoObject, рубрики, sitemap и RSS. Отдельный блюпринт под новый канал лежит в папке bootstrap.

- Canonical URL: https://homgorn.github.io/ru/projects/old-soviet-video/
- Repository: https://github.com/homgorn/old-soviet-video
- Language: Python
- License: MIT
- Footprint: 50 KB
- Updated: 2026-12-10
- Category: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Tags: Python, MIT, Видео и монтаж

## How It Helps
Владельцу канала или архиву, где лежат тысячи роликов, которых нет ни в поиске, ни на самом сайте: каталог возвращает старые видео в выдачу и раскладывает их по рубрикам.

## Commercial Model
Собирается как статический сайт на Cloudflare Pages: разовый запуск и дальше $15/час на правку шаблонов и разделов. Каталог живёт сам, а домен и CDN обходятся в копейки.

## Offer & Turnaround
Разворачиваю каталог под ваш канал за 2–4 дня, refertur.net@gmail.com.

## Scope & Limitations
Видео здесь не хранится, плеер ссылается на youtube-nocookie, поэтому каталог зависит от канала и не сработает, если ролики закрыты. Сборка требует yt-dlp и спокойного обхода примерно 6900 идентификаторов, а лицензия репозитория не подтверждена.

## Documentation Highlights
SEO-каталог ретро-музыки (советская эстрада, песни из фильмов) с iframe-плеером.
Все страницы генерируются из метаданных YouTube-канала @gtrfmusic.
Для нового канала: используй bootstrap/ — готовый блюпринт (README, PLAYBOOK,
AGENTS.md для ИИ-агентов, ARCHITECTURE, CLOUDFLARE API-гайд, CHECKLIST, скрипты, CI).
### Как собрать
```
# 1. Получить полный список ID канала python3 -m yt_dlp --flat-playlist --dump-json \ --extractor-args "youtube:player_client=tv" \ "https://www.youtube.com/@gtrfmusic/videos" > data/playlist-all.jsonl # 2. Массовый фетч метаданных (resume-логика, ретраи) python3 scripts/fetch_all.py --workers 4 # первый прогон python3 scripts/fetch_all.py --ids data/failed-ids.txt --client android # ретрай FAIL # 3. Генерация site/ python3 scripts/build.py
```
### Структура site/
- / — главная (топ-120 по просмотрам + категории/теги)
- /catalog/ — полный каталог с поиском
- /video/{slug}/ — страница видео: click-to-play iframe (youtube-nocookie), JSON-LD VideoObject
- /category/{slug}/, /tag/{slug}/ — рубрики (только размером ≥3 записи)
- sitemap.xml, feed.xml, robots.txt
### Перед деплоем
Заменить SITEURL в scripts/build.py на реальный домен (Cloudflare Pages: env SITEURL).
### Данные
- data/playlist-all.jsonl — все ID канала (~6900)
- data/videos-bulk.jsonl — метаданные (append, resumable)
- data/bulk-done.log — журнал OK/FAIL
- data/failed-ids.txt — список для ретрая
Не включает: медиафайлы, превью (YouTube отдаёт сам).

## Backed Client Services
- Нарезка длинного видео в короткие форматы ($80–$180)

## Quickstart
```bash
git clone https://github.com/homgorn/old-soviet-video.git
cd old-soviet-video
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать old-soviet-video в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по old-soviet-video?** Разворачиваю каталог под ваш канал за 2–4 дня, refertur.net@gmail.com.
- **Какой технологический стек и окружение нужны для old-soviet-video?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Размер кодовой базы: 50 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для old-soviet-video?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Видео здесь не хранится, плеер ссылается на youtube-nocookie, поэтому каталог зависит от канала и не сработает, если ролики закрыты. Сборка требует yt-dlp и спокойного обхода примерно 6900 идентификаторов, а лицензия репозитория не подтверждена.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
