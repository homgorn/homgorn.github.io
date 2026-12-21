# old-soviet-video

> Python scripts that pull a channel's full video list with yt-dlp, backfill the metadata with resume and retries, and generate a static site: a front page with the most-watched clips, a searchable catalog, video pages with an iframe player and VideoObject structured data, categories, sitemap and RSS. A ready blueprint for a new channel sits in the bootstrap folder.

- Canonical URL: https://homgorn.github.io/en/projects/old-soviet-video/
- Repository: https://github.com/homgorn/old-soviet-video
- Language: Python
- License: MIT
- Footprint: 50 KB
- Updated: 2026-12-10
- Category: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/en/category/media-video-3d/
- Tags: Python, MIT, Video and editing

## How It Helps
For a channel owner or archive sitting on thousands of videos that nobody can find through search, the catalog gets old uploads indexed and sorted into categories across roughly 6,900 entries.

## Commercial Model
It ships as a static site on Cloudflare Pages: a one-off build, then $15/hour for template and category changes. The catalog then runs itself and the domain plus CDN costs next to nothing.

## Offer & Turnaround
I stand up a catalog for your channel in 2-4 days, refertur.net@gmail.com.

## Scope & Limitations
No video is stored here, the player points at youtube-nocookie, so the catalog depends on the channel and will not work if the videos are unlisted or removed. The build needs yt-dlp and a patient pass over about 6,900 IDs, and the repository licence is unverified.

## Documentation Highlights
- sitemap.xml, feed.xml, robots.txt

## Backed Client Services
- Long-to-Shorts Batch Repurposing ($80–$180)

## Quickstart
```bash
git clone https://github.com/homgorn/old-soviet-video.git
cd old-soviet-video
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can old-soviet-video be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to old-soviet-video?** I stand up a catalog for your channel in 2-4 days, refertur.net@gmail.com.
- **What runtime stack and dependencies does old-soviet-video use?** Primary language: Python. Taxonomy: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Verified code footprint: 50 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for old-soviet-video?** Deployed on your VPS/Cloudflare/Docker environment upon request. No video is stored here, the player points at youtube-nocookie, so the catalog depends on the channel and will not work if the videos are unlisted or removed. The build needs yt-dlp and a patient pass over about 6,900 IDs, and the repository licence is unverified.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
