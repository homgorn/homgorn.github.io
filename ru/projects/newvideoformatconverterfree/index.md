# NewVideoFormatConverterfree

> Локальное Python-приложение с двумя инструментами: конвертер переводит ролики в квадратный, альбомный и вертикальный формат с подгонкой под любую исходную пропорцию, а AdLocalizer распознаёт речь через Whisper, переводит через GPT-4, озвучивает через ElevenLabs и сводит новую дорожку с видео, заявляя 17+ языков. Запускается одной командой на своём порту, обработка идёт в фоне с прогрессом; в репозитории есть ещё три инструмента в статусе work in progress.

- Canonical URL: https://homgorn.github.io/ru/projects/newvideoformatconverterfree/
- Repository: https://github.com/homgorn/NewVideoFormatConverterfree
- Language: Python
- License: MIT
- Footprint: 4.20 MB
- Updated: 2026-12-10
- Category: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Tags: Python, MIT

## How It Helps
Маркетологу, который запускает один и тот же креатив на нескольких рынках: не нужно перерисовывать вертикальный ролик и платить переводчику озвучки. Всё считается локально, так что исходники и статистика по кампаниям никуда не уходят.

## Commercial Model
Ставлю на сервер клиента, заворачиваю в Docker, добавляю его шаблон и водяной знак, подключаю его аккаунты OpenAI и ElevenLabs — обычно 2–3 дня, ставка $15/час.

## Offer & Turnaround
Разворачиваю в Docker за 2–3 дня, подключаю ваши ключи и шаблон роликов, дальше доработки по $15/час.

## Scope & Limitations
Нужны ключи OpenAI и ElevenLabs и ffmpeg, дополнительные языки оплачиваются по API, а три инструмента из README — генератор статики, ремикс хуков и монтаж — прямо помечены как незавершённые. Лицензия не указана, README и название репозитория расходятся, поэтому это локальный инструмент, который я ставлю и настраиваю, а не продукт для перепродажи.

## Documentation Highlights
A comprehensive video processing toolkit with multiple tools for video conversion, localization, and more.
### 🚀 Features
### Video Converter
- Convert videos to different formats (square, landscape, vertical)
- Smart dynamic adjustment for any input aspect ratio
- High-quality output with optimized settings
- Progressive results display
- Background processing with real-time progress
### AdLocalizer (AI-Powered Video Localization)
- Fixed: Drag and drop video upload functionality
- AI-powered transcription using OpenAI Whisper
- Multi-language translation with OpenAI GPT-4
- Voice generation with ElevenLabs
- Audio mixing with video
- Support for 17+ languages
### Additional Tools (Work in Progress)
- Static Generator
- Hook Remixer
- Montage Maker
### 📁 New File Structure
The application has been restructured for better organization:
```
NewVideoFormatConverter/ ├── app.py # Main application entry point ├── video_converter_app.py # Video converter functionality ├── adlocalizer_app.py # AdLocalizer functionality ├── video_converter.py # Video processing functions ├── tools_config.py # Tool configuration ├── templates/ │ ├── index.html # Video converter interface │ ├── adlocalizer.html # AdLocalizer interface │ └── wip_tool.html # Work-in-progress tool template ├── requirements.txt # Python dependencies └── README.md # This file
```
### 🔧 Recent Fixes
### 1. Fixed Drag and Drop in AdLocalizer
- Issue: Drag and drop wasn't working properly in AdLocalizer
- Fix: Enhanced JavaScript event handling with proper event propagation control
- Changes: Added dragenter events, improved dragleave logic, and manual event triggering
### 2. Proper File Naming and Structure
- Issue: Monolithic app.py was confusing and hard to maintain
- Fix: Split into separate modules:
- app.py - Main entry point and routing
- videoconverterapp.py - Video conversion functionality
- adlocalizerapp.py - AdLocalizer functionality
- videoconverter.py - Core video processing functions
### 3. Fixed 500 Internal Server Error
- Issue: Various import and routing issues causing server errors
- Fix: Proper module separation, error handling, and route registration
- Changes: Clean imports, better error handling, and modular structure
### 🛠️ Installation
1. Clone the repository:
```
git clone <repository-url> cd NewVideoFormatConverter
```
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Set up environment variables (create .env file):
```
OPENAI_API_KEY=your_openai_api_key ELEVENLABS_API_KEY=your_elevenlabs_api_key SECRET_KEY=your_secret_key
```
4. Run the application:

## Quickstart
```bash
git clone https://github.com/homgorn/NewVideoFormatConverterfree.git
cd NewVideoFormatConverterfree
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать NewVideoFormatConverterfree в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по NewVideoFormatConverterfree?** Разворачиваю в Docker за 2–3 дня, подключаю ваши ключи и шаблон роликов, дальше доработки по $15/час.
- **Какой технологический стек и окружение нужны для NewVideoFormatConverterfree?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Размер кодовой базы: 4.20 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для NewVideoFormatConverterfree?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Нужны ключи OpenAI и ElevenLabs и ffmpeg, дополнительные языки оплачиваются по API, а три инструмента из README — генератор статики, ремикс хуков и монтаж — прямо помечены как незавершённые. Лицензия не указана, README и название репозитория расходятся, поэтому это локальный инструмент, который я ставлю и настраиваю, а не продукт для перепродажи.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
