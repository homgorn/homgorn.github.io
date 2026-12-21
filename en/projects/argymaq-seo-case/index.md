# argymaq-seo-case

> Static technical SEO audit report for argymaq.kg (horseback tours in Karakol): measured findings, phased roadmap, and reproducible checks.

- Canonical URL: https://homgorn.github.io/en/projects/argymaq-seo-case/
- Repository: https://github.com/homgorn/argymaq-seo-case
- Language: Python
- License: MIT
- Footprint: 661 KB
- Updated: 2026-11-28
- Category: SEO, AEO, GEO & Growth / Technical SEO & Competitor Audits / Reproducible SEO Audit Reports
- Category Hub: https://homgorn.github.io/en/category/seo-aeo-geo/
- Live Demo: https://homgorn.github.io/argymaq-seo-case/
- Tags: Analytics and reporting, CMS and site generators, Python, MIT, Marketing and promotion, Web frameworks

## How It Helps
Demonstrates verifiable SEO audit methodology and acts as a structured reporting template for tourism and local businesses.

## Commercial Model
MIT-licensed reference case; generates client engagements for full technical SEO/AEO/GEO audits and implementation.

## Offer & Turnaround
Owned open-source project: installation, customization, and transfer available.

## Scope & Limitations
Measurements reflect a point-in-time snapshot of one domain and must be re-run for new client sites.

## Documentation Highlights
Static audit report for the argymaq.kg website — a horseback tour operator in Karakol, Kyrgyzstan.
The case is presented as a standalone client-facing report, not as a portfolio piece:
what was found, what each issue means for revenue, and in what order to fix.
Live report: https://homgorn.github.io/argymaq-seo-case/
### What this repository is
- A reproducible SEO audit of argymaq.kg (measured 14–15 November 2026).
- A static website presenting the audit: findings in plain language, a phased plan, and the measurements behind every claim.
- The scripts and data required to re-run the audit.
The site does not advertise any agency or sell anything. It documents one website, one audit.
### The numbers that started it
| Metric | Found | Source |
| --- | --- | --- |
| Image weight on one tour page | 150.4 MB | measured, HEAD requests on 54 files |
| Median server response time | 4.33 s | measured, 5 runs |
| Meta descriptions | 0 of 14 pages | measured |
| schema.org markup blocks | 0 across 15 URLs | measured |
| Analytics installed | none | measured |
| Contact forms | 0 | measured |
Deep-audit findings (infrastructure): the site exposes the administrator login (ARGYMAQKG via the REST API and /?author=1), the exact WordPress version (7.1.4) in the generator meta tag and RSS feed, and the login form at /wp-login.php without rate limiting. xmlrpc.php is correctly blocked.
### What is inside
```
argymaq.kg-audit/ This case only. Developer portfolio lives in homgorn/homgorn.github.io ├── site/ Static report site (Astro 5 + Tailwind 4) ← built to docs/, served by Pages ├── docs/ │ ├── reports/ Audit reports (RU, EN) │ ├── research/ Competitor benchmark, GEO, local maps, market prices │ ├── wiki/ LLM-readable wiki of the audit findings │ └── STATUS.md Project status ├── scripts/ 11 Python scripts reproducing the audit ├── research/ Raw competitor data └── data/ SQLite knowledge base + JSONL export
```
### Reading the report
| Section | Route | What it answers |
| --- | --- | --- |
| Contents | / | What was measured and how this report is built |
| Audit | /audit/ | What was found, severity by severity |
| Plan | /plan/ | What to fix first, in four priority bands |
| Work | /work/ | What has been done so far |
| Results | /result/ | The before-figures, measured |
### Source marks in the docs
| Mark | Meaning |
| --- | --- |
| [measured] | verified by direct request; reproducible |
| [reported] | taken from an external source with URL and date |
| [inferred] | logical conclusion, not a direct measurement |
| [panel] | requires panel access the audit did not have |
No figure is invented. Where data was unavailable, the gap is stated, not filled.
### Re-run the audit

## Quickstart
```bash
git clone https://github.com/homgorn/argymaq-seo-case.git
cd argymaq-seo-case
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can argymaq-seo-case be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to argymaq-seo-case?** Owned open-source project: installation, customization, and transfer available.
- **What runtime stack and dependencies does argymaq-seo-case use?** Primary language: Python. Taxonomy: SEO, AEO, GEO & Growth / Technical SEO & Competitor Audits / Reproducible SEO Audit Reports. Verified code footprint: 661 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for argymaq-seo-case?** Live public deployment: https://homgorn.github.io/argymaq-seo-case/. Measurements reflect a point-in-time snapshot of one domain and must be re-run for new client sites.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
