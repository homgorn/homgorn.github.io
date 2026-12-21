# nexusframe-ai-factory

> A local Python service that turns a property listing into an ad video: it takes a Cian listing URL and runs the job through ComfyUI with FLUX.1 for frames, 3D Gaussian Splatting for a walkthrough, Manim for charts and Remotion for frame-accurate assembly. It mirrors Sora's interface and workflow, but the orchestration underneath is its own, spread across several engines rather than one vendor API.

- Canonical URL: https://homgorn.github.io/en/projects/nexusframe-ai-factory/
- Repository: https://github.com/homgorn/nexusframe-ai-factory
- Language: Python
- License: MIT
- Footprint: 96 KB
- Updated: 2026-12-10
- Category: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/en/category/media-video-3d/
- Live Demo: https://homgorn.github.io/nexusframe-ai-factory/
- Tags: AI agents and orchestration, Process automation, Image generation, Python, MIT, LLM serving and local inference, Marketing and promotion, Video and editing

## How It Helps
For agencies and agents who need a vertical clip out of a listing in minutes, it removes the hand-editing step, and the 8.5 out of 10 aesthetic gate throws out weak shots before they are rendered.

## Commercial Model
Sold as a pipeline installation for an agency or sales team — $15/hour for setup, training the team and moving it onto their listings — with per-video billing available on top.

## Offer & Turnaround
I install and tune it against your listings, t.me/notview.

## Scope & Limitations
It requires macOS, Docker, Node, FFmpeg plus OpenAI or Claude, ComfyUI and Arweave keys, so it is a local bench rather than a ready-made service. Image quality depends on your own GPU and models, and the repository licence is unverified.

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
- AI Product Photo Replacement & Catalogue Backgrounds ($30–$100)
- Lifestyle & On-Model Product Scenes ($80–$200)
- AI Short-Form Ad Video Generation (text-to-video) ($120–$240)
- Product Video from Catalogue Photo (image-to-video) ($40–$80)
- C2PA Content Credentials Signing Pipeline ($100–$280)
- AI Voiceover for Video Ads ($20–$50)

## Quickstart
```bash
git clone https://github.com/homgorn/nexusframe-ai-factory.git
cd nexusframe-ai-factory
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can nexusframe-ai-factory be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to nexusframe-ai-factory?** I install and tune it against your listings, t.me/notview.
- **What runtime stack and dependencies does nexusframe-ai-factory use?** Primary language: Python. Taxonomy: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Verified code footprint: 96 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for nexusframe-ai-factory?** Live public deployment: https://homgorn.github.io/nexusframe-ai-factory/. It requires macOS, Docker, Node, FFmpeg plus OpenAI or Claude, ComfyUI and Arweave keys, so it is a local bench rather than a ready-made service. Image quality depends on your own GPU and models, and the repository licence is unverified.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
