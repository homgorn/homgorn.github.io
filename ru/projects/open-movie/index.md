# open-movie

> Открытый Python-репозиторий (MIT) для экспериментов и автоматизации сценариев вокруг видео-контента.

- Canonical URL: https://homgorn.github.io/ru/projects/open-movie/
- Repository: https://github.com/homgorn/open-movie
- Language: Python
- License: MIT
- Footprint: 72 KB
- Updated: 2026-11-01
- Category: Данные, скрапинг и графы знаний / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters
- Category Hub: https://homgorn.github.io/ru/category/data-scraping-kg/
- Tags: Python, MIT

## How It Helps
Может использоваться как стартовый каркас для собственных Python-скриптов обработки медиа и каталогов видео.

## Scope & Limitations
MIT-лицензия (собственный репозиторий): лёгкий репозиторий без преднастроенной продакшн-инфраструктуры.

## Documentation Highlights
Universal Video Generation Pipeline — One declarative brief, multiple rendering backends (ASCII, AI Video, Hybrid), production-ready SaaS architecture.
### Overview
OPEN MOVIE transforms a single YAML project brief into finished videos through three interchangeable backends:
| Backend | Style | Speed | Cost | Deterministic |
| --- | --- | --- | --- | --- |
| ASCII | Terminal/hacker aesthetic | ~8 fps | Free | ✅ Yes |
| AI Video | Photorealistic (Veo/Seedance/Kling) | ~0.5 fps | $0.50/s | ❌ No |
| Hybrid | Best of both worlds | ~4 fps | $0.10/s | Partial |
```
# One brief → any backend project: id: "om-001" title: "My Video" duration: 148 resolution: "1080x1920" fps: 30 scenes: - id: "intro" start: 0 end: 10 description: "Opening hook with bold typography" - id: "demo" start: 10 end: 60 description: "Live coding demonstration"
```
```
om render --brief project.yaml --backend hybrid --output video.mp4
```
### Quick Start
### Prerequisites
- Python 3.10+ with numpy, scipy, pyyaml, pillow
- FFmpeg (with libx264, aac)
- Node.js 18+ (for ASCII backend Puppeteer)
- Google Chrome (for ASCII backend)
- Hyper MCP API key (for AI Video backend) — get one
### Installation
```
git clone https://github.com/yourusername/open-movie.git cd open-movie # Python deps pip install -r requirements.txt # Verify environment om doctor
```
### First Render (ASCII — no API keys needed)
```
# Test with included sample project om render --brief project.yaml --backend ascii --output test.mp4 # Or generate your own project om init --type explainer --brief my_video.yaml # Edit my_video.yaml... om render --brief my_video.yaml --backend ascii --output my_video.mp4
```
### Full Quality (Hybrid — requires Hyper MCP)
```
export HYPER_API_KEY="your_key_here" om render --brief project.yaml --backend hybrid --output final.mp4
```
### Architecture
```
┌─────────────────────────────────────────────────────────────────┐ │ OPEN MOVIE CORE │ ├─────────────────────────────────────────────────────────────────┤ │ ProjectBrief (YAML) ──▶ Pipeline ──▶ Backend Registry │ │ │ │ │ ┌───────────────────┼───────────────────┐ │ │ ▼ ▼ ▼ │ │ ┌──────────┐ ┌────────────┐ ┌──────────┐ │ │ ASCII │ │ AI Video │ │ Hybrid │ │ │ Backend │ │ Backend │ │ Backend │ │ └──────────┘ └────────────┘ └──────────┘ └─────────────────────────────────────────────────────────────────┘
```
### Core Components
| Module | Purpose |
| --- | --- |
| brief.py | Declarative spec: ProjectBrief, Scene, CameraPath, AudioBrief |
| pipeline.py | Orchestration: backend selection, progress, checkpoints, audio+encode |
| backends/base.py | Abstract VideoBackend + @registerbackend decorator |
| backends/asciibackend.py | Three.js → WebGLRenderTarget → ASCII shader (5×SSAA, Bayer dither) |
| backends/aivideobackend.py | Hyper MCP (Veo 3.1, Seedance 4.5, Kling 3.0) + scene chaining |
| backends/hybridbackend.py | Planner (CODE/AI classification) + Compositor + Temporal Stabilizer |
| audio/generator.py | Procedural ambient (Am9/Fmaj7/Dm9/Em7, 60 BPM, -16 LUFS) |
| ffmpeg/encoder.py | Async FFmpeg wrapper with progress callbacks |
| cli.py | om command: init, validate, render, scene, audio, doctor, backends |

## Quickstart
```bash
git clone https://github.com/homgorn/open-movie.git
cd open-movie
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать open-movie в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по open-movie?** Развёртывание под вашу инфраструктуру, настройка интеграций, проверка на реальных данных и передача документации команде.
- **Какой технологический стек и окружение нужны для open-movie?** Основной стек: Python. Направление: Данные, скрапинг и графы знаний / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters. Размер кодовой базы: 72 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для open-movie?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. MIT-лицензия (собственный репозиторий): лёгкий репозиторий без преднастроенной продакшн-инфраструктуры.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
