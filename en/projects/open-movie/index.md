# open-movie

> Public MIT-licensed Python repository for video and media workflow automation.

- Canonical URL: https://homgorn.github.io/en/projects/open-movie/
- Repository: https://github.com/homgorn/open-movie
- Language: Python
- License: MIT
- Footprint: 72 KB
- Updated: 2026-11-01
- Category: Data Engineering, Scraping & Knowledge Graphs / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters
- Category Hub: https://homgorn.github.io/en/category/data-scraping-kg/
- Tags: Python, MIT

## How It Helps
Useful as a lightweight Python scaffolding base for custom media pipelines and video catalog scripts.

## Scope & Limitations
MIT-licensed own repository: requires custom data sources and runtime setup for production use.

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
- **How can open-movie be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to open-movie?** Turnkey setup, environment configuration, smoke tests, and documentation handover for your team.
- **What runtime stack and dependencies does open-movie use?** Primary language: Python. Taxonomy: Data Engineering, Scraping & Knowledge Graphs / SQLite, FTS5 & Catalog Pipelines / SQLite FTS5 Search & CSV Exporters. Verified code footprint: 72 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for open-movie?** Deployed on your VPS/Cloudflare/Docker environment upon request. MIT-licensed own repository: requires custom data sources and runtime setup for production use.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
