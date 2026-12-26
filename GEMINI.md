# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/audit-engine` · `REPO-040`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`

## 0. Autonomous Preflight Bootloader (Self-Discovering Governance Context)
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/audit-engine` (`REPO-040`), autonomous AI agents (Antigravity / Gemini CLI) MUST extract live governance laws, contract boundaries, active `TH-04` leases, forensic dossiers, and registered algorithms directly from the repositories:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos audit-engine`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["audit-engine"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/audit-engine` (`REPO-040` / operational alias `REPO-040`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity` (`devsecops-automation`)
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional`
- **Signals & Alert Channel:** Plane A (`10` structural layers per active repository resolved dynamically from `task-hub/schema/repo-registry.json`) + Plane B (`8` live operational flow probes) · Bale Group `6129972728`.
- **Atomic-Lock Peers:** `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub`.
- **Forensic Master Playbook:** [`FORENSIC_MASTER_PLAYBOOK.md`](./FORENSIC_MASTER_PLAYBOOK.md) — canonical procedure for the 5-Vault architecture (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`), full-depth 7-language `README.md` parity, staged rollout across all active registry repositories, and incremental `pr-delta` updates.

## 2. Ground-Truth Module Boundaries & Forensic Remediation Ledger
- **`.github/workflows/cloud-gemini-7lang-readme-sync.yml` (`workflow`):** `Cloud Gemini REST + MCP Staged Deep Forensic & 7-Lang Pipeline`
- **`.github/workflows/cyclic-audit-loop.yml` (`workflow`):** `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop`
- **`.github/workflows/metarang-core.yml` (`workflow`):** `MetaRang Unified Governance & CI`
- **`.github/workflows/stage-k6-auth-audit.yml` (`workflow`):** `Stage k6 Auth & Session Audit (AUD-05)`
- **`engine/ten_layer_auditor.py` (`python`, `ALG-AI-03`):** Dynamic 10-layer structural & 8-flow operational auditor
- **`engine/governance_metrics.py` (`python`, `ALG-AI-04`):** Dynamic-`N` 7 governance metrics evaluator (`GPI`, `CDR`, `AOR`, `TTFG`, `BRI`, `CCR`, `DCR`)
- **`engine/dossier_url_index.py` (`python`, `ALG-AI-05`):** Canonical forensic dossier URL index builder & SHA-256 verifier
- **`engine/modular_anti_hardcode_auditor.py` (`python`):** `AE-MOD-01..04` LOC ceiling & anti-hardcode verifier
- **`engine/operational_flow_probes.py` (`python`):** Hardened TLS 1.2+, schema-validated & `X-Audit-Key`-capable operational probes
- **`engine/llm_output_guard.py` (`python`):** Confined output path guard (`confine_path`, `guarded_write_text`, `confined_write_json`)
- **`mcp/polyrepo-stdio-server.mjs` (`javascript`):** JSON-RPC 2.0 STDIO Polyrepo MCP server

### Remediated Forensic Findings (`AUDIT-v2026.12.19-R3` -> `REMEDIATED`)
- **`SEC-AE-01` (REMEDIATED via PR `#33`)** — `.github/workflows/cloud-gemini-7lang-readme-sync.yml`: Eliminated unpinned global `@google/gemini-cli`, aligned 40-char Action SHAs, enforced `permissions: {}`, and replaced `--force` with `--force-with-lease`.
- **`SEC-AE-02` (REMEDIATED via PR `#33`)** — `.gitignore`: Excluded `__pycache__/` and `*.py[cod]` and purged tracked `.pyc` artifacts.
- **`SEC-AE-03` (REMEDIATED via PR `#33`)** — `engine/operational_flow_probes.py`: Enforced verified `https://` TLS context (`CERT_REQUIRED`), response schema checks, and `X-Audit-Key` / Bearer audit headers.
- **`SEC-AE-04` (REMEDIATED via PR `#33`)** — `engine/cloud_gemini_7lang_worker.py` & `engine/llm_output_guard.py`: Enforced strict path confinement and token isolation.
- **`SEC-AE-05` (REMEDIATED via PR `#33`)** — `engine/badge_generator.py`: Replaced hardcoded `95%` badge score with dynamic `resolve_repo_stability_pct()`.
- **`DEBT-AE-01` (REMEDIATED via `MR-AUDIT-REM-09` Stage-2)** — `registry/repos-40.json` & `registry/repos-registry.json`: Normalized `"name": "audit-engine"` on entry `[39]` and reconciled `security-http3-api` `raw_tech_summary` & `ci_profile`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and plain `Refs` or `Closes WORLD-OF-METARANG/...#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python3 -m engine.ten_layer_auditor --validate-only
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce LF line endings, workflow-root `permissions: {}`, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/audit-engine.symbols.json` and call `get_repo_evidence_pack("audit-engine")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.9.0`)
- **Preflight CLI:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos audit-engine --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["audit-engine"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.9.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `ci-actions`, `task-hub` · **Downstream `LOCKSTEP` Consumers:** `multiverse-foundation`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-AI-03`, `ALG-AI-04`, `ALG-AI-05` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
