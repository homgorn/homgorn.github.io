# Commercializing Open-Source Code & Forks Without Legal Risk (SPDX Matrix)

> How permissive (MIT/Apache-2.0), copyleft (GPL/AGPL), and unlicensed public repositories map cleanly to legal engineering services.

- Canonical: https://homgorn.github.io/en/guides/oss-spdx-commercialization/
- Author: Leinid D
- Date: 2026-11-22

## 1. Why License Hygiene Is the Primary Precondition for Monetization

Across large developer portfolios spanning original public code, private client work, and upstream open-source forks, failing to distinguish copyright ownership creates severe compliance liabilities. You cannot legally sell white-label ownership of third-party upstream repositories or bundle NDA code into public templates.

A deterministic catalog splits every repository at the SQLite boundary using verified SPDX license attributes and git ownership checks (`has_own_commits`, `is_fork`, `is_private = 0`, `publishable = 1`) before any service page is generated.

## 2. Practical SPDX Engagement Matrix

**Permissive Licenses (`MIT`, `Apache-2.0`, `BSD-3-Clause`, `ISC`):** Allow private commercial deployment, custom feature development, and integration provided upstream copyright and license notices remain preserved. Ideal for turnkey automation servers, API gateways, and static showcases.

**Network & Strong Copyleft (`GPL-3.0`, `AGPL-3.0`):** Require downstream source disclosure when software is distributed or exposed over network (`AGPL`). Paid engagements strictly charge for server provisioning, plugin wiring, operational hardening, and ongoing SLA—never reselling proprietary exclusivity.

**Reference-Only & Missing Licenses (`NOASSERTION` / Unspecified):** Treated as non-transferable public reference material. Clients needing proprietary deliverables commission a clean-room custom build written from specification or request an upstream relicensing review.

## 3. Three Distinct Repository Service Roles (Honest Attribution)

**Delivery (`Own Verified Code`):** Original repository written and maintained by the engineer; eligible for turnkey setup, deep customization, and white-label handover under its permissive license.

**Proof (`Modified Fork Proof`):** Fork carrying verified original commits (`has_own_commits = 1`) proving domain adaptation; billed purely for installation, configuration, and custom glue scripts around upstream features.

**Enabler (`Tool Reference`):** Third-party utility CLI or framework operated as infrastructure while performing an audit, extraction, or migration workflow.

## 4. Rate-Limit-Safe Portfolio Governance

Portfolio-wide license remediation and topic normalization enforce dry-run-first queues (`mutation_queue`), chunked REST updates with `Retry-After` handling, explicit opt-in `--apply` flags, and protected archival guardrails (`DUPLICATES` triplets pointing canonical showcases cleanly while locking legacy portals from accidental deletion).
