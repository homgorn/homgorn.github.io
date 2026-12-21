# nomad-hyper

> Офлайн-сервер знаний и локальных нейросетей на TypeScript (Apache-2.0): работа без интернета (air-gapped), локальные LLM, Kiwix, LoRa, IoT и Unsloth LoRA.

- Canonical URL: https://homgorn.github.io/ru/projects/nomad-hyper/
- Repository: https://github.com/homgorn/nomad-hyper
- Language: TypeScript
- License: Apache-2.0
- Footprint: 8.74 MB
- Updated: 2026-11-27
- Category: ИИ-агенты и автоматизация / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/ru/category/ai-agents/
- Live Demo: https://nomad-hyper.r00m.ru
- Tags: ИИ-агенты и оркестрация, Дообучение и файнтюнинг, Генерация изображений, TypeScript, Apache 2.0, Обслуживание LLM и локальный инференс, RAG и поиск по документам

## How It Helps
Подходит для автономных локаций, полевых команд и защищённых контуров, где нужен локальный ИИ и база знаний без облака.

## Commercial Model
Лицензия Apache-2.0; коммерческая ценность — в сборке аппаратно-программного узла, настройке локальных моделей и интеграции.

## Offer & Turnaround
Собственный открытый проект: возможны установка, доработка и передача.

## Scope & Limitations
Требует подходящего локального оборудования под выбранные LLM и офлайн-архивы Kiwix.

## Documentation Highlights
### Knowledge That Never Goes Offline
Project NOMAD is a self-contained, offline-first knowledge and education server packed with critical tools, knowledge, and AI to keep you informed and empowered — anytime, anywhere.
### NOMAD Hyper Extensions
This fork (NOMAD Hyper) extends Project NOMAD with:
- AI Agents — Claude Agent SDK orchestrator + 10 sub-agents + 10 BMAD skills
- Qwen3.5 models + Unsloth LoRA training (local 4GB GPU + cloud parallel)
- IoT & Power — ESP32 sensors, MQTT, Home Assistant, solar/LiFePO4 monitoring
- Communications — LoRa/Meshtastic, SDR (RTL-SDR), satellite (Starlink, Garmin)
- Voice — Whisper (STT) + Piper (TTS) offline voice stack
- New modules — Vaultwarden, Audiobookshelf, Calibre-Web, Docmost, Syncthing, Restic, ArchiveBox, Homepage, and more
- Docker v2 — full extended compose stack
- SDD — OpenSpec spec-driven development workflow
- LLM Wiki — brain/ knowledge base with indexes and semantic graph
See docs/hyper/ for the Hyper Specification v2.0 and deep research.
Project NOMAD can be installed on any Debian-based operating system (we recommend Ubuntu 26.04 LTS; 24.04 LTS and Debian 12 are also supported). Installation is completely terminal-based, and all tools and resources are designed to be accessed through the browser, so there's no need for a desktop environment if you'd rather setup NOMAD as a "server" and access it through other clients.
Before you start: NOMAD itself needs about 5 GB of disk and under 1 GB of RAM. The offline content you add afterwards is what actually fills a drive, and the AI Assistant is what drives the memory requirement up. See Device Requirements for both, and the FAQ for individual content sizes.
Note: sudo/root privileges are required to run the install script
Note — this is the Hyper fork: the upstream install script below installs Project NOMAD, not the Hyper extensions. For the Hyper stack, copy docker-compose.v2.yml and .env.example to .env, then docker compose -f docker-compose.v2.yml up -d (see docs/hyper/README.md). The upstream script remains for the base Command Center only.
### Quick Install (Debian-based OS Only)
```
sudo apt-get update && \ sudo apt-get install -y curl && \ curl -fsSL https://raw.githubusercontent.com/Crosstalk-Solutions/project-nomad/refs/heads/main/install/install_nomad.sh \ -o install_nomad.sh && \ sudo bash install_nomad.sh
```
Project NOMAD is now installed on your device! Open a browser and navigate to http://localhost:8080 (or http://DEVICEIP:8080) to start exploring!

## Quickstart
```bash
git clone https://github.com/homgorn/nomad-hyper.git
cd nomad-hyper
npm install && npm run build
```

## FAQ
- **Как легально использовать nomad-hyper в коммерческом проекте?** Пермиссивная лицензия Apache-2.0: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по nomad-hyper?** Собственный открытый проект: возможны установка, доработка и передача.
- **Какой технологический стек и окружение нужны для nomad-hyper?** Основной стек: TypeScript. Направление: ИИ-агенты и автоматизация / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Размер кодовой базы: 8.74 MB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для nomad-hyper?** Публичное живое демо доступно по адресу: https://nomad-hyper.r00m.ru. Требует подходящего локального оборудования под выбранные LLM и офлайн-архивы Kiwix.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
