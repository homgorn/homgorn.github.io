# PDFMathTranslate-real

> A tool for translating scientific PDFs while preserving layout. Per the README it keeps formulas, charts, a table of contents and annotations, supports multiple languages and multiple translation services, and ships in three forms: a command line tool, an interactive UI and Docker. The fork description lists Google, DeepL, Ollama and OpenAI; the upstream changelog also shows MiniMax, added in March 2026.

- Canonical URL: https://homgorn.github.io/en/projects/pdfmathtranslate-real/
- Repository: https://github.com/homgorn/PDFMathTranslate-real
- Language: Python
- License: AGPL-3.0
- Footprint: 52.54 MB
- Updated: 2026-12-09
- Category: Education, Research & Scientific Computing / EdTech Platforms, Astronomical & Research Engines / Astronomical Solar Timetable & Science Verifiers
- Category Hub: https://homgorn.github.io/en/category/science-edu-research/
- Live Demo: https://pdf2zh.com
- Tags: Python, AGPL-3.0 copyleft

## How It Helps
It closes a task that cannot be done by hand: a normal translator breaks formulas and tables apart and you end up re-typesetting the document. Here the page structure survives, so the translated PDF stays readable and proofreadable. There is also a command-line mode, so batches of documents can go through a pipeline.

## Commercial Model
A direct service on someone else's tool: a client with a set of English-language scientific PDFs gets them translated on upstream PDFMathTranslate and handed back ready files. Translation and proofreading are what you sell; the tool stays with its authors.

## Offer & Turnaround
See the original. The copy is for reference; paid work is translating client PDFs on upstream PDFMathTranslate.

## Scope & Limitations
The fork is an unmodified copy and the description comes from the upstream README. The licence is AGPL-3.0: network use counts as distribution and any derivative must be published under AGPL with source included, so you cannot build your own and sell it. The fork adds nothing. The authors note that version 2.0 moved to a separate repository, so some capabilities may not be in this copy. Status from the README by date: 8 September 2026 experimental OCR with paragraph regrouping and adaptive typesetting; 23 March 2026 experimental v2.0 translation kernel in an isolated environment behind --mode precise; 22 March 2026 MiniMax support plus OpenAI and HTTP fixes; 9 May 2025 the pdf2zh 2.0 preview with a Windows ZIP and Docker image. The authors call the OCR and the v2.0 kernel experimental, so output quality on them is not guaranteed.

## Quickstart
```bash
git clone https://github.com/homgorn/PDFMathTranslate-real.git
cd PDFMathTranslate-real
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can PDFMathTranslate-real be used legally in commercial work?** License AGPL-3.0: source modifications must preserve copyleft terms. Commercial offering covers setup, DevOps hardening, and custom integrations.
- **What deliverables and timeline apply to PDFMathTranslate-real?** See the original. The copy is for reference; paid work is translating client PDFs on upstream PDFMathTranslate.
- **What runtime stack and dependencies does PDFMathTranslate-real use?** Primary language: Python. Taxonomy: Education, Research & Scientific Computing / EdTech Platforms, Astronomical & Research Engines / Astronomical Solar Timetable & Science Verifiers. Verified code footprint: 52.54 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for PDFMathTranslate-real?** Live public deployment: https://pdf2zh.com. The fork is an unmodified copy and the description comes from the upstream README. The licence is AGPL-3.0: network use counts as distribution and any derivative must be published under AGPL with source included, so you cannot build your own and sell it. The fork adds nothing. The authors note that version 2.0 moved to a separate repository, so some capabilities may not be in this copy. Status from the README by date: 8 September 2026 experimental OCR with paragraph regrouping and adaptive typesetting; 23 March 2026 experimental v2.0 translation kernel in an isolated environment behind --mode precise; 22 March 2026 MiniMax support plus OpenAI and HTTP fixes; 9 May 2025 the pdf2zh 2.0 preview with a Windows ZIP and Docker image. The authors call the OCR and the v2.0 kernel experimental, so output quality on them is not guaranteed.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
