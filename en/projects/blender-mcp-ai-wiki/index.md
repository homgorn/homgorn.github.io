# blender-mcp-ai-wiki

> Static knowledge base of prompts, setups, workflows, and worked cases for driving Blender via Python scripts and MCP servers.

- Canonical URL: https://homgorn.github.io/en/projects/blender-mcp-ai-wiki/
- Repository: https://github.com/homgorn/blender-mcp-ai-wiki
- Language: Python
- License: MIT
- Footprint: 7.55 MB
- Updated: 2026-11-12
- Category: Media, Video, Audio & 3D Generation / Blender MCP, WebGL & 3D Graphics / Blender 3D Automation & MCP Wikis
- Category Hub: https://homgorn.github.io/en/category/media-video-3d/
- Live Demo: https://blender-mcp-wiki.refertur.net
- Tags: 3D and spatial data, Process automation, CMS and site generators, Python, MIT, LLM serving and local inference, Marketing and promotion, MCP and agent integration, RAG and document search, Web frameworks

## How It Helps
Helps 3D artists and engineers connect AI agents to Blender and automate repeatable 3D production workflows.

## Commercial Model
MIT-licensed knowledge base; engineering services cover custom Blender MCP pipelines and studio automation.

## Offer & Turnaround
Owned open-source project: installation, customization, and transfer available.

## Scope & Limitations
Workflow compatibility depends on Blender version and the active MCP server release.

## Documentation Highlights
A reference corpus for driving Blender from scripts and MCP servers — prompts, setups, workflows and worked cases, published as a static site and as machine-readable JSON.
Live site · MIT License · Changelog
Other translations are not written yet. A README link to a file that does not
exist is the same defect as a 404 in an article, so the list stops here rather
than promising five locales.
### What this is
182 articles on automating Blender: how to call the Python API without guessing,
how to wire third-party tools into a pipeline, and what actually goes wrong when
you do. Every code example is checked against a real Blender install before it is
published — see Verification for what that means.
The same corpus is published four ways, because four kinds of reader need it
differently:
| Surface | For | Where |
| --- | --- | --- |
| Static site | humans | blender-mcp-wiki.r00m.ru |
| .md twin per article | anyone scripting against it | same URL + .md |
| llms.txt / llms-full.txt | assistants and indexes | /llms.txt |
| wikidatabase.json | your own tooling | WIKI/db/, rebuilt from source |
### Languages — the honest number
The corpus is complete in Russian and English. Spanish, German and Chinese
carry seven articles each.
That sentence is deliberate. An earlier version of this project published 790
"translations" that were the original text with a language header, and advertised
five languages. It was false, and the site now computes the number from the
published set instead of counting what it declared. Untranslated mirrors are kept
in the repository as a translation backlog; they have no page, because serving a
reader the original text under a language they chose is worse than serving them
### Repository layout
```
WIKI/ the corpus — Markdown is the source of truth prompts/ 50 task-shaped API recipes setups/ 60 third-party integrations, one tool each workflows/ 28 multi-stage pipelines cases/ 16 worked problems with numbers and post-mortems references/ 19 API and tool reference scripts/ the pipeline: build, validate, export, render db/ generated JSON, gitignored, rebuilt by the pipeline web/ the Astro 7 site → Cloudflare Pages src/lib/publish.mjs the publication rule, in one importable place scripts/ SEO and consistency gates SDD/ spec, architecture, API contract, ADRs
```
### Quick start
```
# Everything: repair, build the database, build the site, run every gate $env:PUBLIC_SITE_URL="https://blender-mcp-wiki.r00m.ru" python WIKI/scripts/run_all.py
```
```
cd web npm ci npm run all # build, test, verify, preflight npm run dev # local site
```

## Quickstart
```bash
git clone https://github.com/homgorn/blender-mcp-ai-wiki.git
cd blender-mcp-ai-wiki
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can blender-mcp-ai-wiki be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to blender-mcp-ai-wiki?** Owned open-source project: installation, customization, and transfer available.
- **What runtime stack and dependencies does blender-mcp-ai-wiki use?** Primary language: Python. Taxonomy: Media, Video, Audio & 3D Generation / Blender MCP, WebGL & 3D Graphics / Blender 3D Automation & MCP Wikis. Verified code footprint: 7.55 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for blender-mcp-ai-wiki?** Live public deployment: https://blender-mcp-wiki.refertur.net. Workflow compatibility depends on Blender version and the active MCP server release.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
