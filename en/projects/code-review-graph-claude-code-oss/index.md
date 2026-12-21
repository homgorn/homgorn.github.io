# code-review-graph-Claude-code-oss

> code-review-graph is a local knowledge graph of a codebase: it parses files with Tree-sitter, updates incrementally and serves compact context to a coding agent over MCP. The premise is plain — AI tools tend to re-read large parts of a repository to review a small change, while here the assistant is given only the files the change touches. Setup is a few commands, and install detects which AI tools are present and wires up servers, hooks and rules for each.

- Canonical URL: https://homgorn.github.io/en/projects/code-review-graph-claude-code-oss/
- Repository: https://github.com/homgorn/code-review-graph-Claude-code-oss
- Language: Python
- License: MIT
- Footprint: 3.83 MB
- Updated: 2026-03-29
- Category: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses
- Category Hub: https://homgorn.github.io/en/category/ai-agents/
- Tags: Python, MIT

## How It Helps
Less context is spent per review, which means lower cost and less waiting. On a large monorepository that is the difference between walking everything and reading only the affected part, which is what makes review on a live codebase realistic.

## Commercial Model
The fork is an example of how a codebase graph is built, not a product to sell. Revenue sits alongside it: wiring such a layer into a client's project, tuning it and supporting it, since the original tool stays free and open.

## Offer & Turnaround
Shown as an example of building a codebase graph; everything described was built by the upstream author, while integration work is offered separately.

## Scope & Limitations
The description follows the upstream README (tirth8205/code-review-graph), not the fork, and nothing in the available data suggests the fork adds anything. The MIT licence is permissive, but the token savings come from the authors' benchmarks and depend on how the code is organised: on an irregular codebase the gain will be smaller than quoted.

## Quickstart
```bash
git clone https://github.com/homgorn/code-review-graph-Claude-code-oss.git
cd code-review-graph-Claude-code-oss
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can code-review-graph-Claude-code-oss be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to code-review-graph-Claude-code-oss?** Shown as an example of building a codebase graph; everything described was built by the upstream author, while integration work is offered separately.
- **What runtime stack and dependencies does code-review-graph-Claude-code-oss use?** Primary language: Python. Taxonomy: AI & Autonomous Agents / Multi-Agent Orchestration & Swarms / Autonomous Coding Harnesses. Verified code footprint: 3.83 MB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for code-review-graph-Claude-code-oss?** Deployed on your VPS/Cloudflare/Docker environment upon request. The description follows the upstream README (tirth8205/code-review-graph), not the fork, and nothing in the available data suggests the fork adds anything. The MIT licence is permissive, but the token savings come from the authors' benchmarks and depend on how the code is organised: on an irregular codebase the gain will be smaller than quoted.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
