# nomad-hyper

> Offline-first self-hosted knowledge and local AI server (Apache-2.0): air-gapped local LLMs, Kiwix archives, LoRa, IoT, and Unsloth LoRA workflows.

- Canonical URL: https://homgorn.github.io/en/projects/nomad-hyper/
- Repository: https://github.com/homgorn/nomad-hyper
- Language: TypeScript
- License: Apache-2.0
- Footprint: 8.74 MB
- Updated: 2026-11-27
- Category: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Live Demo: https://nomad-hyper.r00m.ru
- Tags: AI agents and orchestration, Fine-tuning, Image generation, TypeScript, Apache 2.0, LLM serving and local inference, RAG and document search

## How It Helps
Built for remote environments, field teams, and air-gapped infrastructures requiring local AI and reference knowledge without cloud access.

## Commercial Model
Apache-2.0 open source; services cover turnkey hardware provisioning, local model tuning, and offline knowledge packaging.

## Offer & Turnaround
Owned open-source project: installation, customization, and transfer available.

## Scope & Limitations
Requires local compute sized for the chosen LLM weights and offline Kiwix archives.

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
- **How can nomad-hyper be used legally in commercial work?** Permissive Apache-2.0 license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to nomad-hyper?** Owned open-source project: installation, customization, and transfer available.
- **What runtime stack and dependencies does nomad-hyper use?** Primary language: TypeScript. Taxonomy: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Verified code footprint: 8.74 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for nomad-hyper?** Live public deployment: https://nomad-hyper.r00m.ru. Requires local compute sized for the chosen LLM weights and offline Kiwix archives.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
