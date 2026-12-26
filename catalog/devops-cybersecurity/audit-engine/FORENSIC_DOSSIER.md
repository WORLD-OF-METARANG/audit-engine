# WORLD-OF-METARANG / `audit-engine` (`REPO-040`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage1-devops` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/audit-engine` (`REPO-040`, `AGPL-3.0-only`) is the autonomous Two-Plane Enterprise Audit, Self-Healing & Polyrepo Intelligence Engine for the 40-repository **WORLD-OF-METARANG** ecosystem. It executes **408 combined signals** (Plane A: `40 repos x 10 structural layers = 400` deterministic checks via `engine/ten_layer_auditor.py`; Plane B: `8` live operational flow probes via `engine/operational_flow_probes.py`), enforces anti-loop and anti-domino circuit-breakers (`engine/self_healing_orchestrator.py`), generates live SVG badges (`engine/badge_generator.py`), serves a local JSON-RPC 2.0 STDIO MCP server (`mcp/polyrepo-stdio-server.mjs`), and orchestrates staged Gemini CLI + MCP forensic and 7-language README pipelines (`engine/cloud_gemini_7lang_worker.py`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-040` (Operational alias `REPO-040`) · `WORLD-OF-METARANG/audit-engine` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`87%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **47** tracked files (`9` `.pyc` binaries) · **1,371** source/workflow LOC (`1,417` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **2** test file(s) (`46` LOC, **3** test cases) · `python3 -m unittest discover -s tests -v` | Local verification run |
| **Extracted AST / Workflow Symbols** | **71** indexed symbols, workflows & composite actions | `code-graph/snapshots/repos/audit-engine.symbols.json` |
| **Atomic-Lock Peers** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, workflow YAML, composite action, and policy artifact on `origin/main` (`93f32ecd9cf7`) was parsed directly via Python AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `engine/__init__.py` | 0 | `python` | — |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS` |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H`, `SELF_HEAL_COMMIT_PREFIX`, `compute_fault_fingerprint`, `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit` |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` |
| `perf_k6/__init__.py` | 0 | `python` | — |
| `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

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

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Cron as GitHub Actions (cyclic-audit-loop.yml)
    participant PA as ten_layer_auditor.py (Plane A)
    participant PB as operational_flow_probes.py (Plane B)
    participant SH as self_healing_orchestrator.py
    participant Bale as github-bale-router (Group 6129972728)
    participant Vault as 5 Governance Vaults

    Cron->>PA: Execute 400 structural checks across 40 repos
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

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `total_repositories_indexed` | `40` |
| `science_branches_count` | `8` |
| `plane_a_structural_signals` | `400` |
| `plane_b_operational_flows` | `8` |
| `total_combined_signals` | `408` |
| `bale_infra_audit_group_id` | `6129972728` |
| `mcp_tools_exported` | `["get_repo_evidence_pack", "list_org_40_taxonomy", "get_i18n_glossary", "read_repo_source_file"]` |
| `registry_schema_drift` | `registry/repos-40.json uses 'name' on entries 1-39 vs 'repo_slug' on entry 40; badge_generator.py hardcodes '95%' on audit-engine.svg vs 87% computed readiness` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Status | Location | Forensic Observation |
| :--- | :---: | :---: | :--- | :--- |
| **SEC-AE-01** | **HIGH** | **REMEDIATED** (`audit-engine#33`) | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | Unpinned global `npm install -g @google/gemini-cli`, mismatched checkout/setup-python 40-char SHAs vs ci-actions@v2 canonical SHAs, non-standard PREFERRED_GEMINI_MODEL='gemini-3.8-flash', and unconditional `--force` branch push. |
| **SEC-AE-02** | **MEDIUM** | **REMEDIATED** (`audit-engine#33`) | `engine/__pycache__/*.pyc & tests/__pycache__/*.pyc` | 9 compiled Python 3.14 `.pyc` bytecode binaries are committed to origin/main due to missing `.gitignore`. |
| **SEC-AE-03** | **MEDIUM** | **REMEDIATED** (`audit-engine#33`) | `engine/operational_flow_probes.py:37-49` | Unauthenticated HTTP probes in `_http_json()` swallow broad `Exception` without TLS certificate/response-schema hardening or authenticated audit header injection. |
| **SEC-AE-04** | **MEDIUM** | **REMEDIATED** (`audit-engine#33`) | `engine/cloud_gemini_7lang_worker.py:384-396` | Invokes `gh auth setup-git` and external `gemini` CLI via `subprocess.run` with cross-repo installation token in shared environment without explicit output/path confinement beyond `SAFE_SLUG_RE`. |
| **SEC-AE-05** | **LOW** | **REMEDIATED** (`audit-engine#33`) | `engine/badge_generator.py:29` | Hardcodes `95%` for `badges/audit-engine.svg` instead of reading `audit-engine`'s computed stability score (`87%`) from `audits/latest-audit-report.json`. |

**Governance & Zero-Override Posture:** Every repository in `devops-cybersecurity` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-AE-01 (MEDIUM)** — `engine/cloud_gemini_7lang_worker.py:373-530`: Sequential single-repo clone + 8-pass Gemini loop (Forensic + EN + 6 translations) risks hitting the 45-minute Actions timeout when `repos_csv` exceeds 4-5 large repositories.
- **DEBT-AE-01 (MEDIUM — REMEDIATED via `MR-AUDIT-REM-09`)** — `registry/repos-40.json`: Schema key inconsistency on entry #40 (`repo_slug` vs `name` on entries 1-39) and `ci_profile: 'golang'` mislabeling on `security-http3-api`.
- **TEST-AE-01 (HIGH)** — `tests/`: Only 3 unit tests cover 1,116 Python LOC and 140 MJS LOC; `cloud_gemini_7lang_worker.py` (548 LOC), `badge_generator.py`, `readme_7lang_synchronizer.py`, `adaptive_scheduler.py`, and `mcp/polyrepo-stdio-server.mjs` have zero direct tests.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AE-01-GITIGNORE-PYC` | `EP-ORG-AUDIT-00` | Add `.gitignore` and remove all 9 tracked `__pycache__/*.pyc` binary artifacts from `main`. | Eliminates binary pollution and cross-Python bytecode drift. |
| **P0** | `MR-AE-02-CLOUD-WORKFLOW-PIN` | `EP-ORG-AUDIT-00` | Pin `@google/gemini-cli` to an exact version, align `actions/checkout` & `actions/setup-python` SHAs with `ci-actions@v2`, set canonical `gemini-2.5-flash` default, and replace `--force` push with `--force-with-lease`. | Closes CI supply-chain and model-drift risks in cloud forensic runs. |
| **P1** | `MR-AE-03-REGISTRY-PARITY` | `EP-ORG-AUDIT-00` | Normalize `registry/repos-40.json` schema keys across all 40 entries, fix `security-http3-api` `ci_profile` (`python`), and compute `badges/audit-engine.svg` dynamically from real report data. | Restores 100% ground-truth consistency across badges and catalogs. |
| **P1** | `MR-AE-04-TEST-COVERAGE-90` | `EP-ORG-AUDIT-00` | Add unit tests for `mcp/polyrepo-stdio-server.mjs`, `badge_generator.py`, `readme_7lang_synchronizer.py`, `adaptive_scheduler.py`, and `cloud_gemini_7lang_worker.py` parsers/sanitizers. | Raises audit readiness from `87%` to `96%+`. |
| **P2** | `MR-AE-05-PROBE-AUTH` | `EP-ORG-AUDIT-00` | Pass scoped `X-Audit-Key` header in `operational_flow_probes.py` when probing `github-bale-router` `/audit/bale-receipts` and enforce strict response schema checks. | Hardens Plane B live operational flow verification. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/audit-engine`** (`REPO-040` با مجوز `GNU AGPL-3.0`) موتور خودکار ممیزی دوصفحه‌ای، خودترمیمی ضددومینو و هوش چندمخزنی (Polyrepo Intelligence) برای ۴۰ مخزن **متاورس رنگ (متارنگ)** است. این مخزن **۴۰۸ سیگنال ترکیبی** (صفحه A: `۴۰ مخزن × ۱۰ لایه ساختاری = ۴۰۰` شاخص در `engine/ten_layer_auditor.py` و صفحه B: `۸` کاوشگر زنده فرآیندی در `engine/operational_flow_probes.py`) را اجرا می‌کند، قفل ضدحلقه و ضددومینو (`engine/self_healing_orchestrator.py`) را اعمال می‌نماید، نشان‌های SVG زنده تولید می‌کند، سرور محلی MCP مبتنی بر JSON-RPC 2.0 STDIO (`mcp/polyrepo-stdio-server.mjs`) را ارائه می‌دهد و خط لوله مرحله‌ای تحلیل عمیق و مستندات ۷ زبانه (`engine/cloud_gemini_7lang_worker.py`) را راهبری می‌کند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-040` (شناسه عملیاتی `REPO-040`) · `WORLD-OF-METARANG/audit-engine` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`87%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **47** فایل (`1,371` خط کد/ورک‌فلو، `3` آزمون خودکار، `71` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی و ورک‌فلوهای مخزن `audit-engine` روی کامیت `93f32ecd9cf7` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/audit-engine.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-AE-01 (HIGH — REMEDIATED via `audit-engine#33`)** — `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74`: Unpinned global `npm install -g @google/gemini-cli`, mismatched checkout/setup-python 40-char SHAs vs ci-actions@v2 canonical SHAs, non-standard PREFERRED_GEMINI_MODEL='gemini-3.8-flash', and unconditional `--force` branch push.
2. **SEC-AE-02 (MEDIUM — REMEDIATED via `audit-engine#33`)** — `engine/__pycache__/*.pyc & tests/__pycache__/*.pyc`: 9 compiled Python 3.14 `.pyc` bytecode binaries are committed to origin/main due to missing `.gitignore`.
3. **SEC-AE-03 (MEDIUM — REMEDIATED via `audit-engine#33`)** — `engine/operational_flow_probes.py:37-49`: Unauthenticated HTTP probes in `_http_json()` swallow broad `Exception` without TLS certificate/response-schema hardening or authenticated audit header injection.
4. **SEC-AE-04 (MEDIUM — REMEDIATED via `audit-engine#33`)** — `engine/cloud_gemini_7lang_worker.py:384-396`: Invokes `gh auth setup-git` and external `gemini` CLI via `subprocess.run` with cross-repo installation token in shared environment without explicit output/path confinement beyond `SAFE_SLUG_RE`.
5. **SEC-AE-05 (LOW — REMEDIATED via `audit-engine#33`)** — `engine/badge_generator.py:29`: Hardcodes `95%` for `badges/audit-engine.svg` instead of reading `audit-engine`'s computed stability score (`87%`) from `audits/latest-audit-report.json`.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`3` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AE-01-GITIGNORE-PYC` | `EP-ORG-AUDIT-00` | Add `.gitignore` and remove all 9 tracked `__pycache__/*.pyc` binary artifacts from `main`. | Eliminates binary pollution and cross-Python bytecode drift. |
| **P0** | `MR-AE-02-CLOUD-WORKFLOW-PIN` | `EP-ORG-AUDIT-00` | Pin `@google/gemini-cli` to an exact version, align `actions/checkout` & `actions/setup-python` SHAs with `ci-actions@v2`, set canonical `gemini-2.5-flash` default, and replace `--force` push with `--force-with-lease`. | Closes CI supply-chain and model-drift risks in cloud forensic runs. |
| **P1** | `MR-AE-03-REGISTRY-PARITY` | `EP-ORG-AUDIT-00` | Normalize `registry/repos-40.json` schema keys across all 40 entries, fix `security-http3-api` `ci_profile` (`python`), and compute `badges/audit-engine.svg` dynamically from real report data. | Restores 100% ground-truth consistency across badges and catalogs. |
| **P1** | `MR-AE-04-TEST-COVERAGE-90` | `EP-ORG-AUDIT-00` | Add unit tests for `mcp/polyrepo-stdio-server.mjs`, `badge_generator.py`, `readme_7lang_synchronizer.py`, `adaptive_scheduler.py`, and `cloud_gemini_7lang_worker.py` parsers/sanitizers. | Raises audit readiness from `87%` to `96%+`. |
| **P2** | `MR-AE-05-PROBE-AUTH` | `EP-ORG-AUDIT-00` | Pass scoped `X-Audit-Key` header in `operational_flow_probes.py` when probing `github-bale-router` `/audit/bale-receipts` and enforce strict response schema checks. | Hardens Plane B live operational flow verification. |

</div>
