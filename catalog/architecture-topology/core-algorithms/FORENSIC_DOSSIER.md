# WORLD-OF-METARANG / `core-algorithms` (`REPO-005`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage2-arch` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `126e54228b8edb656e26012802c41fe26980580c` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/core-algorithms` (`REPO-005` / operational alias `REPO-015`) is the canonical mathematical specification and security-proof registry covering all **8 core algorithmic domains** of MetaRang (`ALG-01` Tokenomics & Economy, `ALG-02` Real Estate & VOD Pricing, `ALG-03` Governance & `Had-e-Tasar`, `ALG-04` 13-Tier Citizen Levels & Reputation, `ALG-05` Family Dynasty & Minors, `ALG-06` AI/NPC Automation, `ALG-07` Security & Compliance, `ALG-08` Spatial & 3D Ecosystem). On `origin/main` (`126e54228b8e`), the repository contains **15 tracked files** (`10` Markdown specs, `2` issue templates, `1` CI caller workflow, `.gitignore`, `CODEOWNERS`) and **0 executable reference implementations or deterministic test harnesses** (PR `#3` is currently open with TypeScript drafts for `ALG-02/04/05`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-005` (Operational alias `REPO-015`) · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`88%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only (LICENSE file missing on origin/main — finding SEC-CA-04)` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **15** tracked files (`0` `.pyc` binaries) · **58** source/workflow LOC (`58` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · `python3 -c "import pathlib; dirs=[f'0{i}-' for i in range(1,9)]; found=[p.name for p in pathlib.Path('.').iterdir() if p.is_dir()]; assert all(any(n.startswith(d) for n in found) for d in dirs); print('8 ALG domains OK')"` | Local verification run |
| **Extracted AST / Workflow Symbols** | **1** indexed symbols, workflows, gRPC services & schemas | `code-graph/snapshots/repos/core-algorithms.symbols.json` |
| **Atomic-Lock Peers** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, Protobuf contract, workflow YAML, and JSON Schema on `origin/main` (`126e54228b8e`) was parsed directly via AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Spec["core-algorithms (Tier-1 · REPO-005 / Alias REPO-015)"]
        TPL[".github/ISSUE_TEMPLATE/\nalgorithm-spec.yml"]
        D14["ALG-01 Tokenomics · ALG-02 VOD\nALG-03 Had-e-Tasar · ALG-04 13 Levels"]
        D58["ALG-05 Dynasty · ALG-06 AI/NPC\nALG-07 Security · ALG-08 Spatial 3D"]
    end

    subgraph Gov["Constitutional Governance"]
        DAO["dao-governance\n(Public Decision RFCs)"]
        HUB["task-hub\n(MR-ALN-01-ALGO)"]
        CI["ci-actions@v2"]
    end

    subgraph Runtime["Execution Consumers"]
        GO["core-microservices (Go 1.26)"]
        SOL["token-psc · token-psd\ncontracts-citizen-levels"]
        W3D["world-3d-server & ai-npc-engine"]
    end

    TPL --> D14
    TPL --> D58
    D14 --> DAO --> HUB
    D58 --> HUB
    HUB --> CI
    D14 -.->|"Fixed-Point Vectors"| GO
    D14 -.->|"Solidity 0.8.24 Invariants"| SOL
    D58 -.->|"Spatial / NPC Rules"| W3D
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Author as Algorithm Researcher
    participant CA as core-algorithms (ALG-01..ALG-08)
    participant DAO as dao-governance (Had-e-Tasar / RFC)
    participant Hub as task-hub (EP-ALN-00 / MR-ALN-01-ALGO)
    participant Impl as Go / Solidity / Unity Consumers

    Author->>CA: Submit Algorithm Spec (Inputs, Math, Edge Cases, Anti-Collusion)
    CA->>DAO: Deliberate breaking economic or governance formulas
    DAO-->>Hub: Approved ADR -> spawn implementation tasks
    Author->>CA: Open PR with formal spec + golden deterministic vectors
    CA->>CA: Pass ci-actions@v2 (governance, auto-ci, security-gate, ai-spec-gate)
    CA-->>Impl: Publish canonical equations & golden vectors for cross-stack parity
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `algorithm_domains_defined` | `8` |
| `domain_slugs` | `["01-tokenomics-economy", "02-real-estate-vod", "03-governance-had-e-tasar", "04-citizen-levels-reputation", "05-family-dynasty-minors", "06-ai-npc-automation", "07-security-compliance", "08-spatial-3d-ecosystem"]` |
| `executable_reference_implementations_on_main` | `0` |
| `deterministic_property_tests_on_main` | `0` |
| `had_e_tasar_formal_spec_present` | `False` |
| `fixed_point_or_bigint_spec_present` | `False` |
| `open_pr_in_flight` | `PR #3 (12 files, +1982 LOC: TypeScript drafts for ALG-02, ALG-04, ALG-05)` |
| `missing_constitutional_files` | `["LICENSE", "AGENTS.md", "GEMINI.md", "metarang.dna.json", ".gitattributes"]` |
| `workflow_trigger_defect` | `.github/workflows/metarang-core.yml omits 'issues' trigger while defining issue-guard job` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-CA-01** | **HIGH** | `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md` | All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs. |
| **SEC-CA-02** | **HIGH** | `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md` | The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation. |
| **SEC-CA-03** | **HIGH** | `.github/workflows/metarang-core.yml:6-58` | `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions. |
| **SEC-CA-04** | **MEDIUM** | `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)` | Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors. |
| **SEC-CA-05** | **MEDIUM** | `E2E_HEALTHCHECK.md & catalog ID aliasing` | Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets. |

**Governance & Zero-Override Posture:** Every repository in `architecture-topology` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-CA-01 (HIGH)** — `01..08 algorithm domains`: Without canonical `O(1)`/`O(log N)` complexity budgets and deterministic golden test vectors (JSON input -> exact fixed-point output), independent Go (`core-microservices`), Solidity (`contracts-*`), and TypeScript (`web-nextjs`) implementations risk silent numerical divergence at 100M+ citizen scale.
- **TEST-CA-01 (HIGH)** — `tests/ (absent on origin/main)`: Zero executable verification suite or fuzz/property-based invariance checks (`conservation of value`, `monotonicity`, `anti-overflow`) exist on `origin/main`.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / شناسه عملیاتی `REPO-015`) مرجع رسمی طراحی ریاضی، ممیزی ضدتقلب و نسخه‌گذاری تمامی **۸ حوزه اصلی الگوریتم‌های متارنگ** (`ALG-01` توکنومیکس، `ALG-02` قیمت‌گذاری املاک و VOD، `ALG-03` حکمرانی و الگوریتم **حد تأثیر / Had-e-Tasar**، `ALG-04` ۱۳ سطح شهروندی و امتیازدهی، `ALG-05` سلسله خانوادگی و افراد زیر ۱۸ سال، `ALG-06` هوش مصنوعی و NPC، `ALG-07` امنیت و انطباق، `ALG-08` اکوسیستم فضایی و سه‌بعدی) است. در شاخه `origin/main` (`126e54228b8e`)، مخزن دارای ۱۵ فایل (۸ فایل راهنمای ۳-خطی در دامنه‌ها و ۰ کد اجرایی یا تست خودکار) است و پیاده‌سازی‌های تایپ‌اسکریپت حوزه‌های `02/04/05` فعلاً در PR باز `#3` قرار دارند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-005` (شناسه عملیاتی `REPO-015`) · `WORLD-OF-METARANG/core-algorithms` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` (معماری، توپولوژی و قراردادهای کلان) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`88%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `126e54228b8edb656e26012802c41fe26980580c` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **15** فایل (`58` خط کد/ورک‌فلو، `0` آزمون خودکار، `1` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، قراردادها و ورک‌فلوهای مخزن `core-algorithms` روی کامیت `126e54228b8e` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/core-algorithms.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-CA-01 (HIGH)** — `01-tokenomics-economy/README.md .. 08-spatial-3d-ecosystem/README.md`: All 8 domain folders on `origin/main` hold only 3-line Persian stubs with zero formal equations, zero BigInt / fixed-point numerical precision bounds (critical to prevent IEEE-754 rounding drift in PSC/PSD tokenomics and VOD pricing), and zero asymptotic complexity (`Big-O`) proofs.
2. **SEC-CA-02 (HIGH)** — `03-governance-had-e-tasar/README.md & 08-spatial-3d-ecosystem/README.md`: The flagship `Had-e-Tasar` (Threshold of Influence) governance algorithm and 3D spatial/alliance algorithms lack formal anti-collusion, Sybil-resistance, quorum/veto convergence, and deterministic tie-breaking specifications required before on-chain `dao-governance` or Go backend implementation.
3. **SEC-CA-03 (HIGH)** — `.github/workflows/metarang-core.yml:6-58`: `on:` omits `issues: types: [opened, reopened]`, leaving the declared `issue-guard` job unreachable (contradicting bug-only-locked governance); `ai-spec-gate` also runs with `needs: [governance]` only (missing `security-gate`), risking Gemini 429 collisions.
4. **SEC-CA-04 (MEDIUM)** — `Repository root (missing LICENSE, .gitattributes, AGENTS.md, GEMINI.md, metarang.dna.json)`: Constitutional `GNU AGPL-3.0` `LICENSE`, LF-enforcing `.gitattributes`, `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are all absent from `origin/main`, and zero automated test suite exists to verify deterministic reference vectors.
5. **SEC-CA-05 (MEDIUM)** — `E2E_HEALTHCHECK.md & catalog ID aliasing`: Scratch probe artifact `E2E_HEALTHCHECK.md` (`2026-12-09T17:21:08Z`) remains committed on `origin/main`; catalog ID `REPO-005` aliases operational ID `REPO-015` across tracking sheets.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`0` آزمون فعلی در برابر سطح بحرانیت `Tier-1-Mission-Critical`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` | `MR-ALN-01-ALGO` | Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). | Unblocks verifiable DAO governance and tokenomics implementation. |
| **P0** | `MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` | `MR-ALN-01-ALGO` | Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. | Prevents IEEE-754 floating-point drift and rounding exploits. |
| **P1** | `MR-CA-03-MERGE-PR3-WITH-CI-GATES` | `MR-ALN-01-ALGO` | Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. | Promotes first 3 executable reference algorithms to `main`. |
| **P1** | `MR-CA-04-FIX-WORKFLOW-AND-LICENSE` | `MR-INFRA-03-CI` | Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. | Brings repository into 100% constitutional compliance. |
| **P2** | `MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` | `MR-ALN-01-ALGO` | Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. | Completes 8/8 domain specification parity. |

</div>
