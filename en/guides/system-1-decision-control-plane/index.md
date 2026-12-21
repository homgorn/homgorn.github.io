# AI Engineering Control Plane: Layer-0 Verification & System-1 Decision Models

> Architectural pattern pairing deterministic Python invariants with fast discriminative System-1 classification (Jev, gemini-decision-1), fail-closed policy enforcement, and privacy gates.

- Canonical: https://homgorn.github.io/en/guides/system-1-decision-control-plane/
- Author: Leinid D
- Date: 2026-11-22

## 1. Why Autoregressive LLMs Should Not Grade Determinism or Execute Blind Routing

Asking large generative System-2 models to verify file existence, exit codes, or compliance gates mixes probabilistic prose generation with hard system invariants. Worse, monolithic prompt instructions waste thousands of context tokens on every turn before code generation even starts.

Separating control responsibilities into four explicit layers dramatically lowers latency, removes prompt bloat, and makes verification auditable.

## 2. Four-Layer Hybrid Control Plane Architecture

**Layer 0 (Deterministic Core):** Pure Python, SQLite constraints, regex privacy firewalls, `py_compile`, and pytest assertions verify formal invariants (`total == public + private`, exit code 0, zero PAT/surname leaks). Models never override L0 failures.

**Layer 1 (System-1 Decision Plane):** Discriminative models such as `TypeSafe Jev` and `gemini-decision-1` evaluate semantic routing questions (`noul`, `choice`, `score`) in fast ~150–250 ms passes with zero output tokens (`output_tokens = 0`), selecting execution mode, risk tier, and domain adapters dynamically.

**Layer 2 (Progressive Skill Loading):** Loads only the verified micro-skills and codebase adapters activated by Layer 1 instead of flooding agent context with unused playbooks.

**Layer 3 (Generative Execution & Independent Verification):** System-2 frontier models write code and documentation, followed by independent tests, browser QA snapshots, and human approval on `legal_or_destructive` risk gates.

## 3. Fail-Closed Guarantees & Calibration Discipline

Production control planes never confuse uncalibrated heuristic scores or model `confidence` with empirical domain `accuracy`. Missing answers, unknown choice labels, invalid probability distributions, or low confidence values trigger `ABSTAIN` / `REVIEW_REQUIRED` (`fail-closed`), refusing to advance autonomous mutations without explicit evidence.
