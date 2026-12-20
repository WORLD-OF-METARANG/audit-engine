# WORLD-OF-METARANG / `executive-specs` (`REPO-008`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage2-arch` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/executive-specs` (`REPO-008` / operational alias `REPO-035`, `AGPL-3.0-only`) is the constitutional Architecture Decision Record (`ADR/RFC`), Executive MCP V2 Hyperscale Specification (`specs/MCP_V2_EXECUTIVE_SPEC.md`, dual `/mcp` + `/mcp/dev` Cloudflare Workers & RPC topology for 100M+ citizens), and Machine-Readable Multi-Repository AI Refactoring Playbook vault (`playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md` + `playbooks/refactor-protocol.schema.json`, `61` LOC), also serving as **Governance Vault 4** for 8-branch executive charters and `MASTER_ARCHITECTURE_INDEX.md`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-008` (Operational alias `REPO-035`) · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`89%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **10** tracked files (`0` `.pyc` binaries) · **119** source/workflow LOC (`119` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` | Local verification run |
| **Extracted AST / Workflow Symbols** | **2** indexed symbols, workflows, gRPC services & schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **Atomic-Lock Peers** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, Protobuf contract, workflow YAML, and JSON Schema on `origin/main` (`bb214b0ddf1d`) was parsed directly via AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph DAO["Public Deliberation"]
        DG["dao-governance\n(ImpactEngineDO & Public RFCs)"]
    end

    subgraph Specs["executive-specs (Tier-0 · REPO-008 / Alias REPO-035)"]
        ADR["adr/ADR-0001 & TEMPLATE-ADR.md"]
        MCP["specs/MCP_V2_EXECUTIVE_SPEC.md\n(/mcp & /mcp/dev Dual-Endpoint)"]
        PB["playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md\n+ refactor-protocol.schema.json"]
        V4["Vault 4: architecture/\nMASTER_ARCHITECTURE_INDEX.md\n& dossiers/<branch>/*-charter.md"]
    end

    subgraph Exec["Execution & Enforcement"]
        HUB["task-hub (Dependency-Locked Epics)"]
        AIMCP["ai-mcp-server (Cloudflare Workers)"]
        CG["code-graph (CodeGraphRPC)"]
        CI["ci-actions@v2 (4 Zero-Override Gates)"]
    end

    DG --> ADR --> HUB --> CI
    MCP --> AIMCP --> CG
    PB --> HUB
    V4 -.->|"Executive Charters"| HUB
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant DAO as dao-governance (Public RFC)
    participant ES as executive-specs (ADR + Refactor Schema)
    participant Hub as task-hub (Epic & Sub-Issues)
    participant AI as Gemini CLI / Antigravity
    participant CI as ci-actions@v2 (4 Hard Gates)

    DAO->>ES: Approve breaking architectural proposal -> codify ADR-XXXX
    ES->>ES: Validate multi-repo refactor plan against refactor-protocol.schema.json
    ES->>Hub: Materialize dependency-locked Epic & ordered wave sub-issues
    AI->>ES: Read 6-step Playbook + target metarang.dna.json & code-graph blast radius
    AI->>CI: Execute Contract -> SDK -> Consumer waves & pass all 4 CI gates
    CI-->>Hub: Settle verified XP & update Vault 4 charter scorecards
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs cite 39 repositories instead of 40 (omitting REPO-040:audit-engine)` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | All 4 constitutional specifications state `39` repositories (omitting `audit-engine`, `REPO-040`), and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

**Governance & Zero-Override Posture:** Every repository in `architecture-topology` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-ES-01 (MEDIUM)** — `specs/MCP_V2_EXECUTIVE_SPEC.md`: Declares `<50ms` P99 edge latency at 100M+ scale but lacks explicit cache TTL budgets, stale-while-revalidate rules, circuit-breaker thresholds, and k6 load-verification criteria linking to `audit-engine/perf_k6/`.
- **TEST-ES-01 (MEDIUM)** — `tests/ (absent on origin/main)`: Zero automated `jsonschema` meta-validation tests verify `playbooks/refactor-protocol.schema.json` against valid and invalid refactor plan fixtures or validate ADR frontmatter integrity.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Update all 4 constitutional docs to reflect `40` active repositories (including `audit-engine`), `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/executive-specs`** (`REPO-008` / شناسه عملیاتی `REPO-035` با مجوز `GNU AGPL-3.0`) خزانه قانونی تصمیمات معماری (`ADR/RFC`)، مشخصه اجرایی فرامقیاس **MCP V2** (`specs/MCP_V2_EXECUTIVE_SPEC.md` با دو اندپوینت `/mcp` و `/mcp/dev` روی کلودفلر برای بیش از ۱۰۰ میلیون کاربر) و دستورالعمل ماشین‌خوان بازآرایی چندمخزنی هوش مصنوعی (`playbooks/refactor-protocol.schema.json`) است و هم‌زمان به عنوان **خزانه چهارم حاکمیت** میزبان منشورهای اجرایی ۸ شاخه علمی و فهرست جامع معماری سازمان است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-008` (شناسه عملیاتی `REPO-035`) · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` (معماری، توپولوژی و قراردادهای کلان) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`89%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **10** فایل (`119` خط کد/ورک‌فلو، `0` آزمون خودکار، `2` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، قراردادها و ورک‌فلوهای مخزن `executive-specs` روی کامیت `bb214b0ddf1d` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/executive-specs.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-ES-01 (CRITICAL)** — `.github/workflows/metarang-core.yml:34, 55`: `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`.
2. **SEC-ES-02 (HIGH)** — `playbooks/refactor-protocol.schema.json:15-58`: `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`).
3. **SEC-ES-03 (MEDIUM)** — `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md`: All 4 constitutional specifications state `39` repositories (omitting `audit-engine`, `REPO-040`), and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates.
4. **SEC-ES-04 (MEDIUM)** — `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)`: Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`.
5. **SEC-ES-05 (LOW)** — `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12`: References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`0` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Update all 4 constitutional docs to reflect `40` active repositories (including `audit-engine`), `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

</div>
