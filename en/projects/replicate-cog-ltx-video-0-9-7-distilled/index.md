# replicate-cog-ltx-video-0.9.7-distilled

> The upstream replicate/cog-ltx-video-0.9.7-distilled is a Cog wrapper that generates video through the LTX Video 0.9.7-distilled architecture from Lightricks. It claims three modes: text-to-video, image-to-video and video-to-video, several aspect ratios (16:9, 1:1, 9:16 or matching the input image), 480p and 720p output, and a fast mode that is 20–40% quicker. It runs through cog predict with prompt, resolution, aspect_ratio, num_frames from 9 to 257, fps and go_fast, returning an MP4.

- Canonical URL: https://homgorn.github.io/en/projects/replicate-cog-ltx-video-0-9-7-distilled/
- Repository: https://github.com/homgorn/replicate-cog-ltx-video-0.9.7-distilled
- Language: Python
- License: MIT
- Footprint: 891 KB
- Updated: 2026-12-10
- Category: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/en/category/media-video-3d/
- Live Demo: https://replicate.com/lightricks/ltx-video-0.9.7-distilled
- Tags: Python, MIT, Video and editing

## How It Helps
It removes the need to assemble an inference pipeline: the same set of commands produces clips from text, animates a still frame and reworks an existing video from a new description. A fixed parameter set plus a fast mode suits cases where you need repeatable, predictable results rather than manual curation.

## Commercial Model
The copy cannot be sold: no machine-readable licence is detected for the wrapper code, and the LTX Video weights come with their own terms. Income comes from working with the upstream tool for a client: local runs on a GPU, tuning prompts and parameters to their task, extending the batch generation scenarios.

## Offer & Turnaround
The card points at the original replicate/cog-ltx-video-0.9.7-distilled; what is sold is setting up local rendering and choosing parameters for a client's task, not a copy of the wrapper or the weights.

## Scope & Limitations
This is an untouched fork with no local changes; the description follows the upstream README (replicate/cog-ltx-video-0.9.7-distilled). The code licence cannot be read programmatically and no rights are granted. The weights and images coming out of Lightricks' LTX Video 0.9.7-distilled model are covered by separate terms, and the commercial-use conditions in particular must be read before any paid work. The upstream is not archived and the fork does not track it. Rendering needs a GPU and disk, and the result stays low-resolution synthetic video, which is worth being upfront about with a client.

## Documentation Highlights
A high-quality video generation model that creates videos from text prompts, images, or existing videos using the LTX Video 0.9.7-distilled architecture.
### Features
- Text-to-Video: Generate videos from text descriptions
- Image-to-Video: Animate static images into videos
- Video-to-Video: Transform existing videos with new prompts
- Multiple aspect ratios: 16:9, 1:1, 9:16, or match input image
- Flexible resolution: 480p or 720p output
- Fast mode: 20-40% faster generation with optimized settings
### Usage
### Text-to-Video
```
cog predict -i prompt="A cat playing with a ball of yarn"
```
### Image-to-Video
```
cog predict -i prompt="A cute little penguin takes out a book and starts reading it" -i image=@peng.png
```
### Video-to-Video
```
cog predict -i prompt="The video depicts a winding mountain road covered in snow, with a single vehicle traveling along it. The road is flanked by steep, rocky cliffs and sparse vegetation. The landscape is characterized by rugged terrain and a river visible in the distance. The scene captures the solitude and beauty of a winter drive through a mountainous region" -i video=@cosmos.mp4
```
### Key Parameters
- prompt: Text description of the desired video
- resolution: Output height in pixels (480 or 720)
- aspectratio: Video dimensions (16:9, 1:1, 9:16, or matchinputimage)
- numframes: Number of frames to generate (9-257, default: 121)
- fps: Frames per second for output video (default: 24)
- gofast: Enable fast mode for quicker generation (default: true)
### Output
Returns an MP4 video file with the generated content at the specified resolution and frame rate.
### Model Info
- Based on LTX Video 0.9.7-distilled by Lightricks
- Includes spatial upsampler for enhanced quality
- Optimized for memory efficiency and fast inference
- Support for various conditioning modes

## Quickstart
```bash
git clone https://github.com/homgorn/replicate-cog-ltx-video-0.9.7-distilled.git
cd replicate-cog-ltx-video-0.9.7-distilled
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can replicate-cog-ltx-video-0.9.7-distilled be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to replicate-cog-ltx-video-0.9.7-distilled?** The card points at the original replicate/cog-ltx-video-0.9.7-distilled; what is sold is setting up local rendering and choosing parameters for a client's task, not a copy of the wrapper or the weights.
- **What runtime stack and dependencies does replicate-cog-ltx-video-0.9.7-distilled use?** Primary language: Python. Taxonomy: Media, Video, Audio & 3D Generation / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Verified code footprint: 891 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for replicate-cog-ltx-video-0.9.7-distilled?** Live public deployment: https://replicate.com/lightricks/ltx-video-0.9.7-distilled. This is an untouched fork with no local changes; the description follows the upstream README (replicate/cog-ltx-video-0.9.7-distilled). The code licence cannot be read programmatically and no rights are granted. The weights and images coming out of Lightricks' LTX Video 0.9.7-distilled model are covered by separate terms, and the commercial-use conditions in particular must be read before any paid work. The upstream is not archived and the fork does not track it. Rendering needs a GPU and disk, and the result stays low-resolution synthetic video, which is worth being upfront about with a client.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
