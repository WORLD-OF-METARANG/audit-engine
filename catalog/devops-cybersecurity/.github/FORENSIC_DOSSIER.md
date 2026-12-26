# WORLD-OF-METARANG / `.github` (`REPO-002`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage1-devops` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `e39489b1d27219dcc76edb7fe9e910e31d2a0701` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/.github` (`REPO-002` / operational alias `REPO-037`, `AGPL-3.0-only`) is the constitutional GitHub Organization Profile (`profile/README.md`) and Community Health Files hub for all **40 repositories** of **WORLD-OF-METARANG**. It publishes organization-wide defaults (`CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/{config,bug_report}.yml`), stores nested team RBAC and migration manifests (`governance/org-teams.json` with 6 parent divisions, `governance/repo-migration-map.json` with 29 legacy repos), maintains the unified caller workflow template (`templates/metarang-core.yml`), and provides 3 Python org-administration scripts (`302` LOC: `bootstrap_org_teams.py`, `configure_repo_standards.py`, `verify_releases_after_transfer.py`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-002` (Operational alias `REPO-037`) · `WORLD-OF-METARANG/.github` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`85%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `e39489b1d27219dcc76edb7fe9e910e31d2a0701` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **16** tracked files (`0` `.pyc` binaries) · **350** source/workflow LOC (`350` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · `python3 -m py_compile scripts/bootstrap_org_teams.py scripts/configure_repo_standards.py scripts/verify_releases_after_transfer.py` | Local verification run |
| **Extracted AST / Workflow Symbols** | **16** indexed symbols, workflows & composite actions | `code-graph/snapshots/repos/.github.symbols.json` |
| **Atomic-Lock Peers** | `ci-actions`, `task-hub`, `repo-topology`, `audit-engine` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, workflow YAML, composite action, and policy artifact on `origin/main` (`e39489b1d272`) was parsed directly via Python AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `scripts/bootstrap_org_teams.py` | 75 | `python` | `ORG`, `TOKEN`, `HEADERS`, `ensure_team`, `main` |
| `scripts/configure_repo_standards.py` | 146 | `python` | `TOKEN`, `HEADERS`, `REQUIRED_CHECKS`, `configure_one`, `main` |
| `scripts/verify_releases_after_transfer.py` | 81 | `python` | `TOKEN`, `HEADERS`, `SNAP_FILE`, `fetch_releases`, `main` |
| `templates/metarang-core.yml` | 48 | `workflow` | `MetaRang Unified Governance & CI` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart TB
    subgraph OrgProfile["WORLD-OF-METARANG/.github (Tier-0 · REPO-002)"]
        PROF["profile/README.md\n(Org Landing + 7-Lang i18n Docs)"]
        HEALTH["Community Health Defaults\nCODE_OF_CONDUCT · CONTRIBUTING · SECURITY\nPULL_REQUEST_TEMPLATE · ISSUE_TEMPLATE"]
        GOV["governance/\norg-teams.json (6 Divisions)\nrepo-migration-map.json (29 Legacy Repos)"]
        SCR["Admin Provisioning CLI\nbootstrap_org_teams.py\nconfigure_repo_standards.py\nverify_releases_after_transfer.py"]
        TPL["templates/metarang-core.yml\n(Needs P0 Sync -> ci-actions@v2)"]
    end

    subgraph Ecosystem["40 Organization Repositories"]
        HUB["task-hub\n(Single-Point Issue Intake)"]
        CI["ci-actions@v2\n(4 Zero-Override Hard Gates)"]
        ALL["All 40 WORLD-OF-METARANG Repos\n(Inherited Templates & Branch Protection)"]
    end

    HEALTH -->|"auto-inherited by GitHub"| ALL
    HEALTH -->|"contact_links redirect"| HUB
    GOV --> SCR
    SCR -->|"GitHub REST API (Teams, Rules, Tags)"| ALL
    TPL -.->|"governed caller pattern"| CI
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Org Architect / Contributor
    participant DotGH as WORLD-OF-METARANG/.github
    participant GHAPI as GitHub REST API (2022-11-28)
    participant Hub as WORLD-OF-METARANG/task-hub
    participant Repos as 40 Org Repositories

    Admin->>DotGH: Open issue on any non-hub repo
    DotGH-->>Admin: ISSUE_TEMPLATE/config.yml redirects tasks -> task-hub
    Admin->>Hub: Claim Task-UID & open PR using PULL_REQUEST_TEMPLATE.md
    Note over Admin,GHAPI: Org Provisioning Flow
    Admin->>DotGH: python scripts/bootstrap_org_teams.py
    DotGH->>GHAPI: Sync 6 parent divisions & nested child teams
    Admin->>DotGH: python scripts/configure_repo_standards.py --apply
    DotGH->>GHAPI: Set Squash-only, Auto-Merge, Branch Protection & Team RBAC
    GHAPI-->>Repos: Standardized governance enforced across org
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `org_teams_parent_divisions` | `6` |
| `migration_map_repositories` | `29` |
| `active_org_repositories` | `40` |
| `profile_readme_path` | `profile/README.md` |
| `self_ci_workflow_present` | `False` |
| `template_drift` | `templates/metarang-core.yml references 4 deprecated @main workflows under WORLD-OF-METARANG/.github instead of ci-actions@v2 and has broken `${ secrets.GEMINI_API_KEY }` on line 45` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Status | Location | Forensic Observation |
| :--- | :---: | :---: | :--- | :--- |
| **SEC-GH-01** | **CRITICAL** | **REMEDIATED** (`.github#18`, `#19`) | `templates/metarang-core.yml:20-45` | 4 reusable jobs point to mutable deprecated `@main` paths under `WORLD-OF-METARANG/.github/.github/workflows/reusable-*.yml@main` instead of `ci-actions@v2`, `ai-spec-gate` omits `security-gate` from `needs`, and line 45 has broken single-brace `${ secrets.GEMINI_API_KEY }`. |
| **SEC-GH-02** | **HIGH** | **REMEDIATED** (`.github#18`, `#19`) | `.github/workflows/` | Repository lacks its own `.github/workflows/metarang-core.yml` CI caller on `origin/main` and has `0` unit tests for its `302` LOC of privileged org-admin Python scripts. |
| **SEC-GH-03** | **HIGH** | **REMEDIATED** (`.github#18`, `#19`) | `scripts/configure_repo_standards.py:32-36,59-127` | `REQUIRED_CHECKS` omits `security-gate / security-summary-gate`, branch protection disables `enforce_admins` and `require_code_owner_reviews`, and mutating GitHub API calls (`post`/`patch`/`put`) do not check `raise_for_status()`. |
| **SEC-GH-04** | **MEDIUM** | **REMEDIATED** (`.github#18`, `#19`) | `profile/README.md & SECURITY.md & governance/repo-migration-map.json` | `profile/README.md` cites stale '35 Repositories' (actual: 40), `SECURITY.md` cites deprecated `WORLD-OF-METARANG/security-gate` instead of `ci-actions@v2`, and `scripts/*.py` lack pinned `requirements.txt`. |

**Governance & Zero-Override Posture:** Every repository in `devops-cybersecurity` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-GH-01 (MEDIUM)** — `scripts/bootstrap_org_teams.py:28-41`: `ensure_team()` re-fetches paginated `GET /orgs/WORLD-OF-METARANG/teams` on every single parent and child team call instead of caching once per run.
- **DEBT-GH-01 (MEDIUM)** — `governance/repo-migration-map.json`: Covers only 29 transferred repositories; 11 newer repositories (including `audit-engine`, `code-graph`, `shared-sdk`, `github-bale-router`) are missing from `configure_repo_standards.py` scope.
- **TEST-GH-01 (HIGH)** — `scripts/`: Zero automated tests or JSON schema validation for `org-teams.json`, `repo-migration-map.json`, or the 3 Python provisioning scripts.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-GH-01-FIX-CORE-TEMPLATE` | `MR-AUDIT-REM-03` | Update `templates/metarang-core.yml` to canonical `WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-*.yml@v2`, fix `${{ secrets.GEMINI_API_KEY }}`, add `needs: [governance, security-gate]`, and deploy `.github/workflows/metarang-core.yml` to `.github` itself. | Eliminates broken workflow template propagation and brings `.github` under 4-gate protection. |
| **P0** | `MR-GH-02-HARDEN-REPO-STD-SCRIPT` | `MR-AUDIT-REM-03` | Add `security-gate / security-summary-gate` to `REQUIRED_CHECKS`, call `raise_for_status()` on every mutating API request, and sync `repo-migration-map.json` / `repo-topology` to all 40 repos. | Ensures deterministic branch protection across all 40 repositories. |
| **P1** | `MR-GH-03-SECURITY-MD-SYNC` | `MR-AUDIT-REM-03` | Update `SECURITY.md` and `CONTRIBUTING.md` references from deprecated `security-gate` to `WORLD-OF-METARANG/ci-actions@v2` and add pinned `requirements.txt`. | Aligns org-wide security policy with live v2 architecture. |
| **P1** | `MR-GH-04-PYTHON-TESTS` | `MR-AUDIT-REM-03` | Add `pytest` unit tests mocking GitHub REST calls for `bootstrap_org_teams.py`, `configure_repo_standards.py`, and `verify_releases_after_transfer.py`, plus JSON schema checks. | Raises audit readiness from `85%` to `96%+`. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/.github`** (`REPO-002` / شناسه عملیاتی `REPO-037` با مجوز `GNU AGPL-3.0`) مخزن پروفایل رسمی سازمان (`profile/README.md`) و فایل‌های استاندارد سلامت و حاکمیت برای تمام **۴۰ مخزن متاورس رنگ (متارنگ)** است. این مخزن قوانین پیش‌فرض سازمان (`CODE_OF_CONDUCT.md`، `CONTRIBUTING.md`، `SECURITY.md`، `PULL_REQUEST_TEMPLATE.md` و قالب‌های `ISSUE_TEMPLATE`)، فایل‌های پیکربندی تیم‌ها و مهاجرت (`governance/org-teams.json` و `repo-migration-map.json`)، الگوی ورک‌فلو (`templates/metarang-core.yml`) و ۳ اسکریپت مدیریت سازمانی پایتون (`۳۰۲` خط کد) را در بر می‌گیرد.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-002` (شناسه عملیاتی `REPO-037`) · `WORLD-OF-METARANG/.github` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`85%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `e39489b1d27219dcc76edb7fe9e910e31d2a0701` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **16** فایل (`350` خط کد/ورک‌فلو، `0` آزمون خودکار، `16` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `ci-actions`, `task-hub`, `repo-topology`, `audit-engine` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی و ورک‌فلوهای مخزن `.github` روی کامیت `e39489b1d272` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/.github.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`ci-actions`, `task-hub`, `repo-topology`, `audit-engine`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-GH-01 (CRITICAL — REMEDIATED via `.github#18`, `#19`)** — `templates/metarang-core.yml:20-45`: 4 reusable jobs point to mutable deprecated `@main` paths under `WORLD-OF-METARANG/.github/.github/workflows/reusable-*.yml@main` instead of `ci-actions@v2`, `ai-spec-gate` omits `security-gate` from `needs`, and line 45 has broken single-brace `${ secrets.GEMINI_API_KEY }`.
2. **SEC-GH-02 (HIGH — REMEDIATED via `.github#18`, `#19`)** — `.github/workflows/`: Repository lacks its own `.github/workflows/metarang-core.yml` CI caller on `origin/main` and has `0` unit tests for its `302` LOC of privileged org-admin Python scripts.
3. **SEC-GH-03 (HIGH — REMEDIATED via `.github#18`, `#19`)** — `scripts/configure_repo_standards.py:32-36,59-127`: `REQUIRED_CHECKS` omits `security-gate / security-summary-gate`, branch protection disables `enforce_admins` and `require_code_owner_reviews`, and mutating GitHub API calls (`post`/`patch`/`put`) do not check `raise_for_status()`.
4. **SEC-GH-04 (MEDIUM — REMEDIATED via `.github#18`, `#19`)** — `profile/README.md & SECURITY.md & governance/repo-migration-map.json`: `profile/README.md` cites stale '35 Repositories' (actual: 40), `SECURITY.md` cites deprecated `WORLD-OF-METARANG/security-gate` instead of `ci-actions@v2`, and `scripts/*.py` lack pinned `requirements.txt`.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`0` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-GH-01-FIX-CORE-TEMPLATE` | `MR-AUDIT-REM-03` | Update `templates/metarang-core.yml` to canonical `WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-*.yml@v2`, fix `${{ secrets.GEMINI_API_KEY }}`, add `needs: [governance, security-gate]`, and deploy `.github/workflows/metarang-core.yml` to `.github` itself. | Eliminates broken workflow template propagation and brings `.github` under 4-gate protection. |
| **P0** | `MR-GH-02-HARDEN-REPO-STD-SCRIPT` | `MR-AUDIT-REM-03` | Add `security-gate / security-summary-gate` to `REQUIRED_CHECKS`, call `raise_for_status()` on every mutating API request, and sync `repo-migration-map.json` / `repo-topology` to all 40 repos. | Ensures deterministic branch protection across all 40 repositories. |
| **P1** | `MR-GH-03-SECURITY-MD-SYNC` | `MR-AUDIT-REM-03` | Update `SECURITY.md` and `CONTRIBUTING.md` references from deprecated `security-gate` to `WORLD-OF-METARANG/ci-actions@v2` and add pinned `requirements.txt`. | Aligns org-wide security policy with live v2 architecture. |
| **P1** | `MR-GH-04-PYTHON-TESTS` | `MR-AUDIT-REM-03` | Add `pytest` unit tests mocking GitHub REST calls for `bootstrap_org_teams.py`, `configure_repo_standards.py`, and `verify_releases_after_transfer.py`, plus JSON schema checks. | Raises audit readiness from `85%` to `96%+`. |

</div>
