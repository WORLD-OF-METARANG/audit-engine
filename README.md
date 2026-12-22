<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`devops-cybersecurity` · `REPO-040`):** Autonomous Two-Plane Enterprise Audit Engine (408 signals = 400 structural + 8 live flows), Anti-Domino Self-Healing Orchestrator, Polyrepo MCP Server, and 7-Language Documentation Synchronizer for WORLD-OF-METARANG.
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `audit-engine` (`REPO-040`)

`WORLD-OF-METARANG/audit-engine` (`REPO-040`, `AGPL-3.0-only`) is the Tier-0 Constitutional polyrepo observatory and autonomous forensic engine governing all **40 active repositories** of **WORLD-OF-METARANG**. On every cyclic sweep, it evaluates **408 combined signals**—**Plane A** (`active repositories (41 via `repo-registry.json`) × 10 structural layers = 400` deterministic checks) and **Plane B** (`8` live operational flow probes)—enforces anti-loop and anti-domino circuit-breakers, renders flat SVG status badges, serves Ground-Truth Evidence Packs over JSON-RPC 2.0 STDIO MCP, and orchestrates staged Gemini CLI 7-language documentation tied to **Time-Tunnel SSO**, **Zero-Override CI Gates**, and the **XP Equity Ledger**.

---

## 1. Architectural Role & 4D Governance Taxonomy

All metrics below are verified directly against baseline commit `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`) and `code-graph/snapshots/repos/audit-engine.symbols.json`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **Dim 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dim 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dim 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dim 4 — Audit & Readiness** | `AUDIT-v2026.12.19-R3` · **`87%`** Audit Readiness Score | `audit-engine` baseline |
| **Baseline Commit SHA (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **Combined Signals** | **`408`** (`400` Plane A structural + `8` Plane B flows) | `engine/ten_layer_auditor.py` |
| **Bale Escalation Group** | **`6129972728`** (`github-bale-router` 3-bot failover) | `engine/operational_flow_probes.py` |
| **License & Ownership** | `AGPL-3.0-only` · CODEOWNER `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **`47`** files (`9` `.pyc`) · **`1,371`** source+workflow LOC (`1,417` total) | AST & git tree scan |
| **Symbols & Unit Tests** | **`71`** indexed symbols · **`2`** test files (`46` LOC, **`3`** unit tests) | `code-graph` & `unittest` |
| **Atomic-Lock Peers** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | Dependency mesh |

---

## 2. Cross-Repository Architecture & Execution Flows

`audit-engine` connects all 40 organization repositories, `github-bale-router` (`6129972728`), `i18n-engine` (7 locales), and the 5 Governance Vaults (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`) across 8 blast-radius edges.

### 2.1 Cross-Repository Topology & Blast-Radius Flowchart

```mermaid
flowchart LR
    subgraph Targets["40 WORLD-OF-METARANG Repositories"]
        R40["40 Org Repos\n(8 Science Branches)"]
        BALE["github-bale-router\n(Group 6129972728 · /audit/bale-receipts)"]
        I18N["i18n-engine\n(7 Official Locales)"]
    end

    subgraph Engine["audit-engine (Tier-0 · REPO-040)"]
        PA["ten_layer_auditor.py\n(400 Structural Signals)"]
        PB["operational_flow_probes.py\n(8 Operational Flows)"]
        SH["self_healing_orchestrator.py\n(Anti-Loop & Anti-Domino Gate)"]
        BG["badge_generator.py +\nreadme_7lang_synchronizer.py"]
        MCP["mcp/polyrepo-stdio-server.mjs\n(JSON-RPC 2.0 STDIO · 4 Tools)"]
        CW["cloud_gemini_7lang_worker.py\n(Staged Multi-Vault Worker)"]
    end

    subgraph Vaults["5 Governance Vaults & AI Agents"]
        V["audit-engine · code-graph · repo-topology\nexecutive-specs · metarang-media"]
        CLI["Gemini CLI / Autonomous Agents"]
    end

    R40 -->|"10-layer scan"| PA
    BALE -->|"live health & receipts"| PB
    I18N -->|"7-locale parity"| BG
    PA --> SH
    PB --> SH
    SH -->|"circuit-open escalations"| BALE
    PA --> BG
    MCP -->|"static evidence packs"| CLI
    CW -->|"dossiers, symbols & 7-lang PRs"| V
```

### 2.2 Cyclic Audit & Anti-Domino Self-Healing Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Cron as GitHub Actions (cyclic-audit-loop.yml)
    participant PA as ten_layer_auditor.py (Plane A)
    participant PB as operational_flow_probes.py (Plane B)
    participant SH as self_healing_orchestrator.py
    participant Bale as github-bale-router (Group 6129972728)
    participant Vault as 5 Governance Vaults

    Cron->>PA: Execute 400 structural checks across active repositories (41 via `repo-registry.json`)
    PA-->>Cron: Stability scores & SHA-256 catalog telemetry
    Cron->>PB: Probe 8 live operational flows
    PB->>Bale: Verify 3-bot health & delivery receipts
    PB-->>Cron: Operational flow health % (8/8)
    Cron->>SH: evaluate_repair_eligibility(SHA-256 fingerprint)
    alt >= 2 attempts in 24h or blast-radius regression
        SH-->>Bale: Escalate CIRCUIT_OPEN / ROLLED_BACK_DOMINO_PREVENTED
    else Pre-merge blast-radius green
        SH-->>Vault: Update audits/*.json, badges/*.svg & catalog dossiers
    end
```

---

## 3. Codebase Anatomy & Complete Exported Symbols

Every source module, workflow, and test file on `origin/main` (`93f32ec`) is indexed below (`1,371` source+workflow LOC + `46` test LOC = `1,417` total code LOC; `71` indexed symbols):

| File Path | LOC | Kind | Indexed Symbols & Core Role |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | Package namespace marker. |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — 400 structural checks, composite score (`0.60*struct + 0.40*flows`), snapshot persistence. |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — 8 live flow probes, EN/FA Title Gate, HTTP 423 lock check. |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H` (`2`), `SELF_HEAL_COMMIT_PREFIX` (`chore(self-heal):`), `compute_fault_fingerprint` (SHA-256), `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — anti-loop & anti-domino circuit-breaker. |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — writes `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg`. |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` (plus `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`) — `i18n-engine` locale loader & `Schema.org` header builder. |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — loads and validates `catalog/index-40-repos.json`. |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`. |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — JSON-RPC 2.0 STDIO MCP server (`v2.1.1`). |
| `perf_k6/__init__.py` & `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — trips at CPU >= 90% or RAM >= 90%. |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` (`workflow_dispatch`, 45m timeout). |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` (`cron: "30 3 * * *"`). |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` (v2.3.0 `ci-actions@v2` caller). |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate` (`2` unit tests: 408 signals, EN/FA title detector, anti-loop/anti-domino). |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog` (`1` unit test on `origin/main`: active repositories (41 via `repo-registry.json`) across 8 science branches). |

---

## 4. Contracts, MCP JSON-RPC 2.0 Tools & 408-Signal Verification Matrix

### 4.1 Two-Plane 408-Signal Matrix (`composite = 0.60 * struct + 0.40 * flows`)

| Plane A — 10 Structural Layers (`40 × 10 = 400`) | Wt | Plane B — 8 Operational Flows (`8` probes) | Wt |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance` (`ci-actions@v2`, `CODEOWNERS`) | 15 | `FLOW_01_task_hub_fanout_parity` (`SPLIT_PER_REPO`) | 18 |
| `L02_supply_chain_sha_sbom` (40-char Action SHAs) | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance` (`LICENSE` & DCO) | 8 | `FLOW_03_pr_merge_xp_settlement` (XP Ledger) | 14 |
| `L04_cross_repo_contract_drift` (Proto/OpenAPI/ABI) | 15 | `FLOW_04_ci_actions_40repo_drift` (`metarang-core.yml`) | 12 |
| `L05_build_test_parity` (manifest + test suite) | 15 | `FLOW_05_workers_rpc_3bot_health` (`/health` + 3-bot) | 12 |
| `L06_sast_secret_hygiene` (secrets + `.gitignore`) | 10 | `FLOW_06_contracts_abi_sdk_i18n` (SDK & locales) | 10 |
| `L07_code_health_complexity` (health baseline) | 5 | `FLOW_07_topology_codegraph_mcp` (`metarang.dna.json`) | 8 |
| `L08_readme_7lang_seo` (7 locales + `Schema.org`) | 8 | `FLOW_08_sheet_lock_and_http423` (HTTP 423 lock) | 8 |
| `L09_ai_native_readiness` (`GEMINI.md` + `docs/tasks`) | 6 | **Plane B Total** | **100** |
| `L10_operational_sla_hygiene` (SLA baseline) | 6 | **Plane A Total (per repo)** | **100** |

### 4.2 MCP JSON-RPC 2.0 STDIO Tools (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

Serves static catalog files only and rejects `..`, `.env*`, `.pem`, and `.key` paths with `FORBIDDEN_PATH`:

| Tool Name | Arguments | Ground-Truth Payload |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | 4D taxonomy, AST metrics, entrypoints, scripts, contracts, env keys, readiness score. |
| `list_org_40_taxonomy` | *(none)* | Inventory of all active repositories (41 via `task-hub/schema/repo-registry.json`) across 8 science branches and 4 dimensions. |
| `get_i18n_glossary` | *(none)* | Active 7+N official locales and canonical multilingual glossary mappings. |
| `read_repo_source_file` | `repo_slug`, `relative_path` | Catalog-indexed entrypoints, build/test scripts, contracts, and README headings. |

**Contract Drift Note:** `registry/repos-40.json` uses `name` on entries 1–39 vs `repo_slug` on entry 40 (`DEBT-AE-01`), and `badge_generator.py` hardcodes `95%` on `audit-engine.svg` vs `87%` computed readiness (`SEC-AE-05`).

### 4.3 Real Usage Snippets (Auditor & MCP STDIO)

```bash
# 1. Offline 408-signal snapshot validation
python3 engine/ten_layer_auditor.py --validate-only

# 2. Full Two-Plane audit sweep across a local 41-repo workspace
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# 3. Direct JSON-RPC 2.0 STDIO invocation of mcp/polyrepo-stdio-server.mjs
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## 5. Exact Install, Audit, MCP & Test Commands

Core runtime uses **Python 3.12+ stdlib** and **Node.js 20+ native ESM** (zero external runtime dependencies):

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# Run unit tests without emitting .pyc bytecode
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# Validate committed 41-repo / 408-signal snapshots
python3 engine/ten_layer_auditor.py --validate-only

# Inspect exported MCP tools via STDIO
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# Run staged forensic & 7-language documentation worker
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## 6. Environment & Runtime Configuration Matrix

| Variable | Consumer | Required | Default / Behavior | Security Handling |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | Optional | Parent dir (`../..`) | Resolves `.metarang-intel-cache`, `catalog/index-40-repos.json`, `i18n-engine/registry/locales.json`. |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | Conditional | Empty | Passed explicitly via GitHub Secrets; never committed or echoed. |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | Optional | Falls back to `GEMINI_API_KEY` | Quota-isolated forensic key; overrides `GEMINI_API_KEY` in worker subprocesses. |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | Optional | Cascade: `gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | Workflow sets `gemini-3.8-flash` (tracked in `SEC-AE-01` for alignment). |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | Conditional | Empty | Short-lived GitHub App token minted by `actions/create-github-app-token`. |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | Optional | `$RUNNER_TEMP/metarang-forensic-stage` | Destination directory for staged forensic dossiers & 7-language bundles. |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | CI Secret | None | Numeric GitHub App ID for org-scoped token minting. |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | CI Secret | None | PEM private key stored strictly in GitHub Actions Secrets. |

---

## 7. Zero-Override 4-Gate `ci-actions@v2` Governance & Active Forensic Audit Notes

All pull requests pass the **Zero-Override CI Gates** in `.github/workflows/metarang-core.yml` (`WORLD-OF-METARANG/ci-actions@v2`):

1. **`governance`**: Conventional Commits, `git commit -s` DCO sign-off, `task-hub` `Task-UID`, `Citizen-ID`, and issue links.
2. **`auto-ci` & `domain-pr-gates`**: Unit tests, LF line-ending enforcement, and structural schema validation.
3. **`security-gate`**: Gitleaks, Semgrep SAST, Trivy, 40-char Action SHA pinning, explicit secrets (no `secrets: inherit`), and zero inline scanner-suppression annotations.
4. **`ai-spec-gate`** (`needs: [governance, security-gate]`): Sequential Gemini specification parity gate.

### 7.1 Active Forensic Findings (`AUDIT-v2026.12.19-R3`)

| Finding ID | Severity | Location | Ground-Truth Finding & Tracked Task |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | Unpinned `npm install -g @google/gemini-cli`, mismatched checkout/setup-python 40-char SHAs, non-standard `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'`, and unconditional `--force` push (`MR-AE-02-CLOUD-WORKFLOW-PIN`, P0). |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 9 compiled Python 3.14 `.pyc` binaries committed to `origin/main` due to missing `.gitignore` (`MR-AE-01-GITIGNORE-PYC`, P0). |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | Unauthenticated HTTP probes in `_http_json()` swallow broad `Exception` without strict schema validation or `X-Audit-Key` header (`MR-AE-05-PROBE-AUTH`, P2). |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | Runs `gh auth setup-git` and `gemini` CLI via `subprocess.run` with `CROSS_REPO_TOKEN` in a shared environment without output/path confinement beyond `SAFE_SLUG_RE`. |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | Hardcodes `95%` on `badges/audit-engine.svg` instead of reading `87%` from `audits/latest-audit-report.json` (`MR-AE-03-REGISTRY-PARITY`, P1). |

Additional backlog under `EP-ORG-AUDIT-00`: **`PERF-AE-01`** (sequential 8-pass Gemini loop timeout risk beyond 4–5 repos), **`DEBT-AE-01`** (`registry/repos-40.json` entry #40 key drift & `security-http3-api` `ci_profile`), and **`TEST-AE-01`** (`MR-AE-04-TEST-COVERAGE-90` targeting `96%+` readiness).

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vault Cross-References

1. **Issue-First Intake:** Claim an approved `Task-UID` in [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) linked to your verified **Time-Tunnel SSO** `Citizen-ID`.
2. **Signed Commits & 7-Lang Parity:** Branch off `main`, sign commits (`git commit -s`), enforce LF line endings, keep all 7 `README` locales synchronized, and update `docs/tasks/<TASK-UID>/README.md`.
3. **Zero-Override Merge & XP Settlement:** After all **Zero-Override CI Gates** pass and the PR merges, `FLOW_03_pr_merge_xp_settlement` records verified points in the **XP Equity Ledger**.

| Governance Vault / Peer | Synchronized Artifact / Interface |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json` (71 symbols & 8 blast-radius edges) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | Constitutional architecture charters & 41-repo governance standards |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | Bilingual EN/FA discussion queue & GEO engineering dossiers |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | Reusable `@v2` Zero-Override CI Gates & 40-char Action SHA registry |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | 3-bot failover router, `/audit/bale-receipts`, and Bale Group `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json` (`en, fa, ar, ru, zh, tr, ja`) |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** None (independent leaf/control-plane node)
- **Downstream Consumers (`LOCKSTEP` Peers):** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
