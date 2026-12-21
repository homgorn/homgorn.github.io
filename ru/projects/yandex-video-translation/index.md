# yandex-video-translation

> Открытый Python-репозиторий (MIT) для автоматизации сценариев перевода и озвучивания видеопотоков.

- Canonical URL: https://homgorn.github.io/ru/projects/yandex-video-translation/
- Repository: https://github.com/homgorn/yandex-video-translation
- Language: Python
- License: MIT
- Footprint: 180 KB
- Updated: 2026-11-28
- Category: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Tags: Python, MIT, Видео и монтаж

## How It Helps
Подходит как инженерная заготовка для интеграции перевода видео в локальные медиа-пайплайны и контент-конвейеры.

## Scope & Limitations
MIT-лицензия (собственный репозиторий): требуется настройка окружения Python и параметров внешних сервисов перевода.

## Documentation Highlights
Онлайн-сервис перевода видео с озвучкой через Yandex VOT API (yavot-py). Работает без авторизации: отправляешь URL видео, Яндекс переводит речь и возвращает mp3 озвучки. Поддерживает YouTube, Vimeo, TikTok, VK и прямые ссылки.
Статус: Локальный сервис работает. Тест любого видео пройден успешно (testvideo.py). Деплой на домен и Телеграм-бот — в процессе.
### Быстрый тест (подтверждено)
```
# Очистка прокси (ОБЯЗАТЕЛЬНО) env -u HTTPS_PROXY -u HTTP_PROXY -u ALL_PROXY python test_video.py \ "https://www.youtube.com/watch?v=jNQXAC9IVRw"
```
Результат (подтверждено):
- URL видео: jNQXAC9IVRw (Me at the zoo, 18 сек)
- Service: youtube, Video ID получен
- Status: 1 (FINISHED), translated=True
- MP3 скачан: /tmp/testvoiceover.mp3 (305990 байт)
- Качество: связный текст в середине (проверено STT)
### Структура проекта (проф. разработчик)
```
yandex-video-translation/ ├── specs/ # Спецификации (SDD / BMAD) │ ├── requirements/project-spec.md │ └── decomposition/decomposition.md ├── docs/ # Документация │ ├── wiki/index.md # Индекс знаний │ └── api/openapi.md # REST API (OpenAPI 3.0) ├── src/ │ ├── backend/app.py # FastAPI сервис │ ├── bot/bot.py # Telegram bot │ └── web/index.html # Локальный сайт (деплой → Cloudflare) ├── vot/ # Копия yavot-py (из /tmp/yavot-py/src) ├── logs/app.log # Структурированные логи ├── test_video.py # Тест любого видео (подтверждён) ├── Dockerfile ├── docker-compose.yml ├── .github/workflows/deploy.yml ├── .cursor/rules/project-rules.md └── README.md (этот файл)
```
### Установка и запуск
### 1. Требования
- Python 3.10+
- ffmpeg (для сборки финального видео)
- curl (для скачивания аудио)
### 2. Установка зависимостей
```
pip install fastapi uvicorn httpx protobuf pydantic python-telegram-bot
```
Или через Docker:
```
docker-compose up --build
```
### 3. Тест любого видео
```
python test_video.py "https://www.youtube.com/watch?v=ID" [duration_sec]
```
- durationsec — обязательно для видео 10 минут (иначе только ~10 мин переведётся).
- Всегда очищать прокси: env -u HTTPSPROXY ... (PowerShell: env: не работает — используй python напрямую с очисткой в скрипте).
### 4. Запуск сервиса
```
python -m uvicorn src.backend.app:app --host 0.0.0.0 --port 8000
```
API доступен на http://localhost:8000.
### 5. Запуск бота
```
export TELEGRAM_BOT_TOKEN="your_token_here" python src/bot/bot.py
```
### Критические правила (из скилла)
1. Прокси ломает API. Всегда очищать HTTPSPROXY, HTTPPROXY, ALLPROXY перед запуском.
2. getvideodata() возвращает duration=None для YouTube. Для длинных видео — подставлять duration вручную.

## Quickstart
```bash
git clone https://github.com/homgorn/yandex-video-translation.git
cd yandex-video-translation
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать yandex-video-translation в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по yandex-video-translation?** Развёртывание под вашу инфраструктуру, настройка интеграций, проверка на реальных данных и передача документации команде.
- **Какой технологический стек и окружение нужны для yandex-video-translation?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Размер кодовой базы: 180 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для yandex-video-translation?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. MIT-лицензия (собственный репозиторий): требуется настройка окружения Python и параметров внешних сервисов перевода.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
