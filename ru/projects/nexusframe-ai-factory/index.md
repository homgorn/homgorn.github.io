# nexusframe-ai-factory

> Локальный сервис на Python, который делает рекламные ролики для объявлений о недвижимости: берёт ссылку на карточку на Cian и гоняет её через ComfyUI с FLUX.1, 3D Gaussian Splatting для виртуального обхода квартиры, Manim для графики и Remotion для покадровой сборки. Интерфейс и сценарий работы повторяют Sora, но оркестрация внутри своя, на нескольких движках, а не на одном внешнем API.

- Canonical URL: https://homgorn.github.io/ru/projects/nexusframe-ai-factory/
- Repository: https://github.com/homgorn/nexusframe-ai-factory
- Language: Python
- License: MIT
- Footprint: 96 KB
- Updated: 2026-12-10
- Category: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Live Demo: https://homgorn.github.io/nexusframe-ai-factory/
- Tags: ИИ-агенты и оркестрация, Автоматизация процессов, Генерация изображений, Python, MIT, Обслуживание LLM и локальный инференс, Маркетинг и продвижение, Видео и монтаж

## How It Helps
Агентствам и риелторам, которым из объявления нужно за минуты получить вертикальный ролик: снимается ручная работа с монтажом, а отбор кадров по оценке 8.5 из 10 отсекает слабые ещё до рендера.

## Commercial Model
Монетизируется как установка такого конвейера агентству или отделу продаж — $15/час на настройку, обучение команды и перенос на их объявления, дальше можно брать деньги за сами ролики.

## Offer & Turnaround
Разворачиваю и настраиваю под ваши объявления, t.me/notview.

## Scope & Limitations
Нужны macOS, Docker, Node, FFmpeg и ключи OpenAI или Claude, ComfyUI и Arweave — это локальный стенд, а не готовая услуга из коробки. Качество картинки держится на ваших GPU и моделях, и лицензия репозитория не подтверждена.

## Documentation Highlights
NexusFrame is an autonomous AI-driven factory for creating high-end real estate video advertisements. It serves as a drop-in replacement for OpenAI Sora, orchestrating multiple SOTA engines for aesthetic supremacy.
### 🚀 Quick Start
### 1. Prerequisites
```
brew install docker python3 node ffmpeg
```
### 2. Set up API Keys
Edit your .env file and add your keys:
- OpenAI/Claude: For Aura Intelligence brain.
- ComfyUI API: For photorealistic generations.
- Arweave Key: For permanent storage.
### 3. Launch the Symphony
```
# Make scripts executable chmod +x scripts/*.sh # Start the factory ./scripts/start.sh
```
### 4. Access the Control Center
- Quantum Dashboard: http://localhost:3000
- API Docs: http://localhost:8000/docs
- Landing Page: https://homgorn.github.io/nexusframe-ai-factory/
### ✨ Features
### 🧠 Aura Intelligence
- Autonomous Research: Scans Hugging Face for new LoRAs and styles.
- Aesthetic Scoring: Rejects videos with scores below 8.5/10.
### 🎹 Multi-Engine Orchestration
- ComfyUI (FLUX.1): Cinematic photorealism.
- Gaussian Splatting (3DGS): Virtual DOP 3D property tours.
- Manim (v0.20): Interactive property data & charts.
- Remotion (v4.0): Frame-perfect React orchestration.
### 📖 Usage (API)
### Create a Production Run:
```
curl -X POST http://localhost:8000/api/parse-listing \ -H "Content-Type: application/json" \ -d '{ "url": "https://www.cian.ru/sale/flat/123456/", "config": { "duration": 30, "quality": "1080p", "engine": "symphony-auto" } }'
```
### 📁 Project Structure
```
nexusframe/ ├── adapters/ # Engine adapters (Comfy, Manim, Remotion) ├── backend/ # FastAPI Quantum Orchestrator ├── frontend/ # Ultra-Premium Dashboard (Next.js) ├── scripts/ # Utility scripts (start, stop, logs) ├── index.html # SEO Landing Page └── README.md # This file
```
### ⚖️ License
Licensed under the Apache License, Version 2.0.
Made with ❤️ for the Post-Sora Era.

## Backed Client Services
- Замена фото товара и генерация фонов для каталога ($30–$100)
- Генерация жизненных сцен и съёмка на модели ($80–$200)
- Генерация коротких рекламных видео по текстовому описанию ($120–$240)
- Товарное видео из каталожной фотографии ($40–$80)
- Подпись контента по стандарту C2PA (Content Credentials) ($100–$280)
- ИИ-озвучка для видеорекламы ($20–$50)

## Quickstart
```bash
git clone https://github.com/homgorn/nexusframe-ai-factory.git
cd nexusframe-ai-factory
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать nexusframe-ai-factory в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по nexusframe-ai-factory?** Разворачиваю и настраиваю под ваши объявления, t.me/notview.
- **Какой технологический стек и окружение нужны для nexusframe-ai-factory?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Размер кодовой базы: 96 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для nexusframe-ai-factory?** Публичное живое демо доступно по адресу: https://homgorn.github.io/nexusframe-ai-factory/. Нужны macOS, Docker, Node, FFmpeg и ключи OpenAI или Claude, ComfyUI и Arweave — это локальный стенд, а не готовая услуга из коробки. Качество картинки держится на ваших GPU и моделях, и лицензия репозитория не подтверждена.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
