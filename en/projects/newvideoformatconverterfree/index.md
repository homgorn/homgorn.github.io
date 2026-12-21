# NewVideoFormatConverterfree

> A local Python application with two tools: the converter re-frames clips into square, landscape and vertical formats with dynamic adjustment for any source aspect ratio, and AdLocalizer transcribes speech with Whisper, translates with GPT-4, generates a voiceover with ElevenLabs and mixes the new audio back into the video, covering 17+ languages. It starts with one command on your own port and processes in the background with progress; the repository also holds three tools marked work in progress.

- Canonical URL: https://homgorn.github.io/en/projects/newvideoformatconverterfree/
- Repository: https://github.com/homgorn/NewVideoFormatConverterfree
- Language: Python
- License: MIT
- Footprint: 4.20 MB
- Updated: 2026-12-10
- Category: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/en/category/media-video-3d/
- Tags: Python, MIT

## How It Helps
It is for a marketer running the same creative in several markets: nobody has to re-cut the vertical version or pay a translator for the voiceover. Everything is computed locally, so the source files and campaign statistics never leave the machine.

## Commercial Model
I deploy it on the client's server, wrap it in Docker, add their template and watermark and wire up their OpenAI and ElevenLabs accounts — usually 2–3 days at $15/hour.

## Offer & Turnaround
I get it running in Docker within 2–3 days with your keys and your ad template, then $15/hour for changes.

## Scope & Limitations
It needs OpenAI and ElevenLabs keys plus ffmpeg, extra languages are paid for through the APIs, and three tools in the README — the static generator, hook remixer and montage maker — are explicitly unfinished. No licence is declared and the README title does not match the repository name, so this is a local tool I install and configure, not a product to resell.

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
- **How can NewVideoFormatConverterfree be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to NewVideoFormatConverterfree?** I get it running in Docker within 2–3 days with your keys and your ad template, then $15/hour for changes.
- **What runtime stack and dependencies does NewVideoFormatConverterfree use?** Primary language: Python. Taxonomy: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Verified code footprint: 4.20 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for NewVideoFormatConverterfree?** Deployed on your VPS/Cloudflare/Docker environment upon request. It needs OpenAI and ElevenLabs keys plus ffmpeg, extra languages are paid for through the APIs, and three tools in the README — the static generator, hook remixer and montage maker — are explicitly unfinished. No licence is declared and the README title does not match the repository name, so this is a local tool I install and configure, not a product to resell.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
