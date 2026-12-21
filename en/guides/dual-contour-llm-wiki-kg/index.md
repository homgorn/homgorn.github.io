# Dual-Contour LLM Wiki & SQLite FTS5 Knowledge Graphs for Code Portfolios

> Compiling 1,200+ repositories into structured 4-level Knowledge Graphs, FTS5 full-text indexes, and isolated public vs private wikis with zero broken links.

- Canonical: https://homgorn.github.io/en/guides/dual-contour-llm-wiki-kg/
- Author: Leinid D
- Date: 2026-11-22

## 1. SQLite as the Single Source of Truth (SSOT)

Maintaining sprawling spreadsheets alongside out-of-sync documentation files inevitably causes stale pricing, missing demos, and broken links. Using a normalized SQLite catalog (`db/catalog.db`) paired with FTS5 full-text search indexes ensures static site generators, MCP servers, local web dashboards, and CSV exports all read the exact same verified inventory.

## 2. Strictly Isolated Dual-Contour Wiki Compilation

Following the compiled LLM Wiki workflow, every database update regenerates two completely separated Markdown trees:

**Public Contour (`wiki-public/`):** Houses bilingual summaries, taxonomy hub notes, public live sites, and public deep-research documents—verified automatically for zero broken `[[wikilinks]]`.

**Private Contour (`wiki-private/`):** Stays strictly gitignored for confidential client engagements and internal triage.

## 3. Four-Level Taxonomy & Typed Knowledge Graph Triplets

Repositories organize into an acyclic 4-tier tree (`10` Macro-Domains -> `25` Functional Categories -> `45` Subcategories -> `50` Micro-Clusters) reinforced by typed triplets (`USES_STACK`, `IMPLEMENTS`, `SUPPORTS_SERVICE`, `DEPLOYS_TO`, `FORKED_FROM`, `ALTERNATIVE_TO`). Private relationships inherit `visibility_scope = 'private'` automatically so public exports and static websites stay clean across every release.
