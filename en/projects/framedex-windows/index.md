# framedex-windows

> A fork of framedex with native Windows 10/11 support: it installs through winget, launches from bat files, and adds an Explorer context-menu entry. It walks a folder of video and photos and writes a plain-text .description.md next to every file: where it was shot, who is speaking, what happens on screen, keep or cull. Originals are never touched and indexing can be interrupted and resumed.

- Canonical URL: https://homgorn.github.io/en/projects/framedex-windows/
- Repository: https://github.com/homgorn/framedex-windows
- Language: Python
- License: MIT
- Footprint: 594 KB
- Updated: 2026-08-05
- Category: Mobile, macOS, iOS & Desktop Apps / Cross-Platform Desktop, iOS & macOS Utilities / Windows PowerShell & Local Workspace Tools
- Category Hub: https://homgorn.github.io/en/category/mobile-desktop-os/
- Tags: Python, MIT

## How It Helps
For anyone with three disks of family and work footage accumulated over ten years, where the only way to find a clip is to watch them all. You get search: "the video where my dad talks about the boat, in Izhevsk, in June".

## Commercial Model
I install and tune it for a specific archive: a trial run on five files, then full indexing configured for your languages and folder layout. Billed hourly, $15/hour.

## Offer & Turnaround
I install it on your machine and tune it to your archive; the trial run on five files is part of the job. $15/hour, t.me/notview

## Scope & Limitations
This is a fork of someone else's project (upstream by SimbaStack), so I cannot sell the source as mine — I offer installation and setup instead. Speaker diarization needs a Hugging Face token and accepted pyannote terms, the Apple Photos library remains macOS-only, and the first full pass downloads models and takes real time.

## Documentation Highlights
A queryable knowledge base for your video and photo archive.
Windows edition — this fork adds native Windows 10/11 support (winget
installer, .bat launchers, Explorer context menu, PowerShell instructions).
The upstream is homgorn/framedex-open-video-archive
(by SimbaStack). Full Windows guide: docs/windows.md (RU).
```
folders / SSDs of clips + photos an Apple Photos library (macOS only) | fdx | fdx-photos +----------------+------------------+ | v per-file pipeline (local, resumable) metadata, GPS -> place, faces, AI scene + keep/review/cull transcript + speakers + English translation (video) | v a plain-text .description.md sidecar per file (originals never modified; Photos -> mirror tree) | +------------------------+------------------------+ | | | v v v
```
Turn a scattered media archive, spread across multiple SSDs and years, into a portable, plain-text knowledge base. Each video clip gets a .description.md sidecar with GPS location + place name, a speaker-diarized multilingual transcript, an English translation (if needed), face detection, and an AI vision scene description with a keep/review/cull rating. Each still photo gets the same treatment minus the audio, plus a camera/lens/exposure block read from EXIF.
Sidecars live next to the originals. Originals are never modified. Local-first, non-destructive, resumable.
framedex is a Claude Code skill. It installs the fdx command-line tool.
### Guides
The README covers the core workflow. Deeper or edge-case topics live in docs/:
- Windows user guide (RU): full step-by-step manual — install, first index, context menu, scheduled indexing, photos, search, LM Studio, FAQ.
- Windows 10/11: install via winget, .bat launchers, Explorer context menu, PowerShell env vars, Windows troubleshooting.
- Apple Photos library: index a .photoslibrary directly with fdx-photos, including the iCloud "Optimize Storage" edge case. macOS only.
- Tuning and advanced config: folder-context priors, proper-noun biasing, languages, speaker-diarization setup.
- Troubleshooting: common errors and their fixes.
### Install (Windows 10/11)
```
# One command: winget installs uv + FFmpeg + ExifTool, creates .venv # (Python 3.12, system Python untouched), installs deps, pre-downloads models. powershell -ExecutionPolicy Bypass -File scripts\install_windows.ps1 # Then just use the launchers (no PATH setup needed): .\fdx.bat D:\Videos --dry-run
```
Optional extras: -Extras video (WhisperX/torch only), -Extras images (photos

## Quickstart
```bash
git clone https://github.com/homgorn/framedex-windows.git
cd framedex-windows
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can framedex-windows be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to framedex-windows?** I install it on your machine and tune it to your archive; the trial run on five files is part of the job. $15/hour, t.me/notview
- **What runtime stack and dependencies does framedex-windows use?** Primary language: Python. Taxonomy: Mobile, macOS, iOS & Desktop Apps / Cross-Platform Desktop, iOS & macOS Utilities / Windows PowerShell & Local Workspace Tools. Verified code footprint: 594 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for framedex-windows?** Deployed on your VPS/Cloudflare/Docker environment upon request. This is a fork of someone else's project (upstream by SimbaStack), so I cannot sell the source as mine — I offer installation and setup instead. Speaker diarization needs a Hugging Face token and accepted pyannote terms, the Apple Photos library remains macOS-only, and the first full pass downloads models and takes real time.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
