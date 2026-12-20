# WORLD-OF-METARANG / `repo-topology` (`REPO-004`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage2-arch` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `c0d510d55e0f1adcbfae1fe094567ced57c843f5` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/repo-topology` (`REPO-004`, `AGPL-3.0-only`) is the constitutional macro-topology registry, per-repository DNA contract vault (`topology/dna/*.dna.json`), cross-repository edge graph (`topology/edges.json`, `104` edges validated by `schemas/edges.schema.json`), and Vault 3 host for canonical `AGENTS.md` / `GEMINI.md` guides. Four Python CLI scripts (`scripts/init_repo_list.py`, `scan_repo_batch.py`, `analyze_snapshots.py`, `distribute_dna_wave.py`, `402` LOC) maintain repository snapshots, infer dependency edges, and distribute DNA waves across the organization.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-004` · `WORLD-OF-METARANG/repo-topology` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`97%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `c0d510d55e0f1adcbfae1fe094567ced57c843f5` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **135** tracked files (`0` `.pyc` binaries) · **490** source/workflow LOC (`490` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · `python3 -c "import json,glob; [json.load(open(f)) for f in glob.glob('topology/**/*.json', recursive=True) + glob.glob('schemas/*.json')]; print('JSON OK')"` | Local verification run |
| **Extracted AST / Workflow Symbols** | **11** indexed symbols, workflows, gRPC services & schemas | `code-graph/snapshots/repos/repo-topology.symbols.json` |
| **Atomic-Lock Peers** | `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, Protobuf contract, workflow YAML, and JSON Schema on `origin/main` (`c0d510d55e0f`) was parsed directly via AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `schemas/edges.schema.json` | 30 | `json_schema` | `Repository Topology Edges` |
| `scripts/analyze_snapshots.py` | 205 | `python` | `detect_stack_and_role`, `extract_edges`, `main` |
| `scripts/distribute_dna_wave.py` | 38 | `python` | `main` |
| `scripts/init_repo_list.py` | 58 | `python` | — |
| `scripts/scan_repo_batch.py` | 101 | `python` | `gh_json`, `get_file_text`, `list_tree`, `scan_one`, `main` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Sources["40 Active WORLD-OF-METARANG Repositories"]
        GH["GitHub Org Metadata\n& .github/workflows/*"]
        DNA["metarang.dna.json\n+ AGENTS.md / GEMINI.md"]
    end

    subgraph Topo["repo-topology (Tier-0 · REPO-004)"]
        INIT["scripts/init_repo_list.py\n+ scan_repo_batch.py"]
        AN["scripts/analyze_snapshots.py"]
        REG["topology/repos.json (39->40)\ntopology/edges.json (104 edges)\ntopology/dna/*.dna.json"]
        GUIDES["topology/agents-guides/\n*.AGENTS.md & *.GEMINI.md"]
        DIST["scripts/distribute_dna_wave.py"]
    end

    subgraph Consumers["Governance & AI Consumers"]
        MCP["ai-mcp-server (/mcp/dev)"]
        CG["code-graph (Blast Radius)"]
        HUB["task-hub (Dependency Ledger)"]
        AE["audit-engine (40-Repo Audit)"]
    end

    GH --> INIT --> AN --> REG
    REG --> MCP
    REG --> CG
    REG --> HUB
    REG --> AE
    GUIDES --> DIST --> DNA
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Ops as Architect / CI Runner
    participant Init as init_repo_list.py
    participant Scan as scan_repo_batch.py
    participant Analyze as analyze_snapshots.py
    participant Registry as topology/{repos,edges,state}.json
    participant Consumers as code-graph & ai-mcp-server

    Ops->>Init: Sync active org repositories via gh repo list
    Init->>Registry: Update pending_repos in state.json
    Ops->>Scan: Batch-fetch key files & workflows per pending repo
    Scan->>Registry: Write topology/snapshots/<repo>.json
    Ops->>Analyze: Infer stack, role & cross-repo edges
    Analyze->>Registry: Persist edges.json (104 edges) & analyzed_repos
    Consumers->>Registry: Read edges.json & dna/*.dna.json for pre-merge blast radius
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `topology_spec_version` | `2.2.0` |
| `repos_json_count` | `39` |
| `org_actual_active_repos` | `40` |
| `missing_repo_in_topology` | `audit-engine (REPO-040)` |
| `dna_profiles_count` | `39` |
| `snapshots_count` | `39` |
| `edges_count` | `104` |
| `analyze_snapshots_org_repos_set_size` | `35` |
| `schema_key_mismatch` | `topology/repos.json uses 'repositories', whereas init_repo_list.py, scan_repo_batch.py, and analyze_snapshots.py read/write 'repos'` |
| `hash_algorithm_defect` | `scripts/analyze_snapshots.py:93,117 uses hashlib.sha1 instead of hashlib.sha256` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-RT-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, breaking AI Redteam secret resolution; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-RT-02** | **HIGH** | `scripts/analyze_snapshots.py:9-17, 93, 117` | Edge ID generation calls `hashlib.sha1(...)` (violating Semgrep SAST `python.lang.security.insecure-hash-algorithms` and `FORENSIC_MASTER_PLAYBOOK.md` SHA-256 mandate); hardcoded `ORG_REPOS` contains only 35 repos (missing `audit-engine`, `code-graph`, `executive-specs`, `shared-contracts`, `shared-sdk`). |
| **SEC-RT-03** | **HIGH** | `topology/repos.json, topology/state.json, topology/dna/index.json` | 39-to-40 Repository Sync Drift: all canonical registries, snapshots, DNA profiles, and `state.json` report `total_repositories: 39` and completely omit `WORLD-OF-METARANG/audit-engine` (`REPO-040`). |
| **SEC-RT-04** | **HIGH** | `scripts/init_repo_list.py:32,52; scripts/scan_repo_batch.py:90; scripts/analyze_snapshots.py:147,183` | Schema key mismatch bug: all 3 pipeline scripts read/write `repos_doc['repos']`, while `topology/repos.json` stores the canonical list under `repos_doc['repositories']`, causing silent data loss or duplicate top-level keys on execution. |
| **SEC-RT-05** | **MEDIUM** | `scripts/scan_repo_batch.py:72, scripts/distribute_dna_wave.py:10,30 & metarang.dna.json` | Hardcoded Windows local path `D:/WORLD-OF-METARANG/{name}`, automated `--force-with-lease` push with stale `task-hub#9` default, zero automated unit tests on `origin/main`, and inaccurate `metarang.dna.json` (`has_agents_md: false`, `abi_json: 1`). |

**Governance & Zero-Override Posture:** Every repository in `architecture-topology` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-RT-01 (MEDIUM)** — `scripts/scan_repo_batch.py:36-70`: Sequential `subprocess.check_output(['gh', 'api', ...])` per key file/workflow across 40 repos incurs O(R*F) CLI process-spawn overhead and GitHub REST rate-limit burn without GraphQL batching or ETag caching.
- **TEST-RT-01 (HIGH)** — `tests/ (absent on origin/main)`: Zero automated tests verify `topology/edges.json` against `schemas/edges.schema.json`, check 40/40 parity between `repos.json`, `state.json`, `dna/index.json`, and `snapshots/`, or guard `analyze_snapshots.py` edge extraction.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-RT-01-FIX-SECRET-EXPR-AND-SHA256` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`. | Restores CI secret integrity and eliminates Semgrep weak-hash violations. |
| **P0** | `MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE` | `MR-INFRA-02-TOPO` | Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`. | Closes the 39-to-40 repository synchronization drift across the mesh. |
| **P0** | `MR-RT-03-FIX-REPOSITORIES-KEY-BUG` | `MR-INFRA-02-TOPO` | Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`. | Prevents silent registry corruption during batch topology scans. |
| **P1** | `MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR` | `MR-INFRA-02-TOPO` | Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism. | Establishes automated regression protection for Tier-0 topology. |
| **P2** | `MR-RT-05-GRAPHQL-BATCH-SCANNER` | `EP-02-DNA` | Replace per-file `gh api` loops with batched GitHub GraphQL queries and update `metarang.dna.json` (`has_agents_md: true`, `abi_json: 0`, verification commands). | Cuts topology refresh latency by >10x and aligns DNA metadata. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/repo-topology`** (`REPO-004` با مجوز `GNU AGPL-3.0`) رجیستری قانونی کلان‌توپولوژی سازمان، خزانه پرونده‌های `metarang.dna.json` مخازن، گراف ۱۰۴ یال وابستگی میان‌مخزنی (`topology/edges.json` با اسکیمای `schemas/edges.schema.json`) و خزانه سوم راهنماهای رسمی ایجنت‌ها (`AGENTS.md` و `GEMINI.md`) است. چهار اسکریپت پایتونی (`init_repo_list.py`، `scan_repo_batch.py`، `analyze_snapshots.py` و `distribute_dna_wave.py` مجموعاً ۴۰۲ خط کد) پایش اسنپ‌شات‌ها، استخراج یال‌های وابستگی و توزیع موجی فایل‌های DNA را انجام می‌دهند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-004` · `WORLD-OF-METARANG/repo-topology` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` (معماری، توپولوژی و قراردادهای کلان) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`97%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `c0d510d55e0f1adcbfae1fe094567ced57c843f5` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **135** فایل (`490` خط کد/ورک‌فلو، `0` آزمون خودکار، `11` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، قراردادها و ورک‌فلوهای مخزن `repo-topology` روی کامیت `c0d510d55e0f` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/repo-topology.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-RT-01 (CRITICAL)** — `.github/workflows/metarang-core.yml:34, 55`: `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, breaking AI Redteam secret resolution; `ai-spec-gate` also omits `security-gate` from `needs:`.
2. **SEC-RT-02 (HIGH)** — `scripts/analyze_snapshots.py:9-17, 93, 117`: Edge ID generation calls `hashlib.sha1(...)` (violating Semgrep SAST `python.lang.security.insecure-hash-algorithms` and `FORENSIC_MASTER_PLAYBOOK.md` SHA-256 mandate); hardcoded `ORG_REPOS` contains only 35 repos (missing `audit-engine`, `code-graph`, `executive-specs`, `shared-contracts`, `shared-sdk`).
3. **SEC-RT-03 (HIGH)** — `topology/repos.json, topology/state.json, topology/dna/index.json`: 39-to-40 Repository Sync Drift: all canonical registries, snapshots, DNA profiles, and `state.json` report `total_repositories: 39` and completely omit `WORLD-OF-METARANG/audit-engine` (`REPO-040`).
4. **SEC-RT-04 (HIGH)** — `scripts/init_repo_list.py:32,52; scripts/scan_repo_batch.py:90; scripts/analyze_snapshots.py:147,183`: Schema key mismatch bug: all 3 pipeline scripts read/write `repos_doc['repos']`, while `topology/repos.json` stores the canonical list under `repos_doc['repositories']`, causing silent data loss or duplicate top-level keys on execution.
5. **SEC-RT-05 (MEDIUM)** — `scripts/scan_repo_batch.py:72, scripts/distribute_dna_wave.py:10,30 & metarang.dna.json`: Hardcoded Windows local path `D:/WORLD-OF-METARANG/{name}`, automated `--force-with-lease` push with stale `task-hub#9` default, zero automated unit tests on `origin/main`, and inaccurate `metarang.dna.json` (`has_agents_md: false`, `abi_json: 1`).

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`0` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-RT-01-FIX-SECRET-EXPR-AND-SHA256` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`. | Restores CI secret integrity and eliminates Semgrep weak-hash violations. |
| **P0** | `MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE` | `MR-INFRA-02-TOPO` | Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`. | Closes the 39-to-40 repository synchronization drift across the mesh. |
| **P0** | `MR-RT-03-FIX-REPOSITORIES-KEY-BUG` | `MR-INFRA-02-TOPO` | Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`. | Prevents silent registry corruption during batch topology scans. |
| **P1** | `MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR` | `MR-INFRA-02-TOPO` | Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism. | Establishes automated regression protection for Tier-0 topology. |
| **P2** | `MR-RT-05-GRAPHQL-BATCH-SCANNER` | `EP-02-DNA` | Replace per-file `gh api` loops with batched GitHub GraphQL queries and update `metarang.dna.json` (`has_agents_md: true`, `abi_json: 0`, verification commands). | Cuts topology refresh latency by >10x and aligns DNA metadata. |

</div>
