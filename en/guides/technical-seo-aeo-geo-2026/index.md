# Technical SEO, AEO & GEO Blueprint (2026): Schema.org, llms.txt & Selective Indexing

> Practical implementation standards uniting classical Google crawl hygiene with LLM citation surfaces: robots.txt crawler split, Answer-First HTML, and index.md twins.

- Canonical: https://homgorn.github.io/en/guides/technical-seo-aeo-geo-2026/
- Author: Leinid D
- Date: 2026-12-10

## 1. Uniting SEO, Answer Engines (AEO) and Generative Search (GEO)

Traffic and qualified leads increasingly arrive through AI Overviews, Perplexity citations, and ChatGPT Search browse tools rather than traditional 10-blue-links clicks alone. Yet ranking in generative engines starts with rock-solid technical SEO: clean canonical URLs, accurate bilingual `hreflang` symmetry, real `lastmod` timestamps, zero broken internal links, and fast static HTML.

Instead of bloating client-rendered SPAs, static pre-rendered architectures ship complete semantic markup in initial HTML responses—zero hydration delay for bots and <1s mobile Largest Contentful Paint.

## 2. Separate Search vs Training Policies in `robots.txt`

Modern `robots.txt` policies distinguish interactive retrieval bots (`OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`, `Googlebot`, `Bingbot`) from foundation-model training crawlers (`GPTBot`, `Google-Extended`, `Applebot-Extended`). Permitting retrieval agents cleanly while advertising your HTTPS `Sitemap:` directive ensures AI assistants cite current documentation and live pricing accurately.

## 3. Answer-First Content Architecture & Markdown Twins (`index.md`)

Both human decision-makers and RAG search bots scan the first screen immediately. Every project, service, category, and case dossier page opens with a structured `` summary paired with key-value `` metadata and comparative HTML tables (`OSS vs SaaS`, `SPDX Matrix`, `Pricing Benchmarks`).

Every major canonical URL also publishes a pure CommonMark sibling at `/index.md` plus root `/llms.txt`, `/llms-full.txt`, `/llms-projects.txt`, and `/llms-services.txt`—stripping navigation chrome and zero raw HTML tags so LLM agents ingest clean token-efficient ground truth.

## 4. Schema.org Accuracy & Selective `noindex,follow` Hygiene

Schema graphs match page intent cleanly (`SoftwareSourceCode`, `Service` with explicit `AggregateOffer` USD pricing, `CollectionPage` + `ItemList` on category hubs, `TechArticle` on case studies and guides, and `BreadcrumbList` everywhere). Unverified `AggregateRating` markup without genuine customer reviews is strictly forbidden and blocked automatically in CI (`site/verify.py`).

Stub pages without substantial README documentation remain browseable via links but emit `` and stay excluded from `sitemap.xml` so search crawl budget stays focused on substantive long-tail pages.
