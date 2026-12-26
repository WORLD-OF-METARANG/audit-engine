# WORLD-OF-METARANG / `ci-actions` (`REPO-003`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage1-devops` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/ci-actions` (`REPO-003` / operational alias `REPO-038`, `AGPL-3.0-only`) is the immutable central DevSecOps, Governance, and CI/CD engine orchestrating all 40 **WORLD-OF-METARANG** repositories via the floating tag `@v2`. It exposes **14 workflows** (11 reusable `workflow_call` pipelines plus `ci-and-floating-tag.yml`, `daily-matrix-audit.yml`, and self-governing `metarang-core.yml`), **12 composite actions**, a **258-LOC Gemini AI Red Team pentesting agent** (`agents/redteam_agent.py` + `agents/context_collector.py` + 6 stack-specialized prompts), centralized Zero-Override security policies (`configs/gate-status.json`, `gitleaks.toml`, `semgrep-custom-rules.yml`, `trivy-policy.yaml`, `nuclei-profile.yaml`), and a CI-for-CI verification suite enforcing 40-char Action SHA pinning and LF line endings.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-003` (Operational alias `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`81%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **56** tracked files (`0` `.pyc` binaries) · **3,009** source/workflow LOC (`3,210` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **2** test file(s) (`201` LOC, **5** test cases) · `python3 -m pytest -v tests/` | Local verification run |
| **Extracted AST / Workflow Symbols** | **44** indexed symbols, workflows & composite actions | `code-graph/snapshots/repos/ci-actions.symbols.json` |
| **Atomic-Lock Peers** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, workflow YAML, composite action, and policy artifact on `origin/main` (`fab0cb9a3b7c`) was parsed directly via Python AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/ci-and-floating-tag.yml` | 38 | `workflow` | `CI-for-CI Tests & Floating Major Tag (@v2)` |
| `.github/workflows/daily-matrix-audit.yml` | 145 | `workflow` | `Daily Org CI Matrix Audit, Retry & Auto-Issue` |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `.github/workflows/reusable-ai-spec-gate.yml` | 238 | `workflow` | `MetaRang Core: Gemini AI Spec Hard Gate & KPI Evaluator` |
| `.github/workflows/reusable-auto-ci.yml` | 181 | `workflow` | `MetaRang Core: Zero-Touch Auto-Detect Stack CI` |
| `.github/workflows/reusable-domain-pr-gates.yml` | 240 | `workflow` | `MetaRang Core: Domain-Specific PR Gates (3D V5.0 & UI/UX Guard)` |
| `.github/workflows/reusable-issue-guard.yml` | 33 | `workflow` | `MetaRang Bug-Only Issue Guard` |
| `.github/workflows/reusable-nextjs-code-quality.yml` | 135 | `workflow` | `MetaRang Reusable: Next.js Code Quality (ESLint, Knip, jscpd & Mocked Build)` |
| `.github/workflows/reusable-nextjs-google-rich-results.yml` | 63 | `workflow` | `MetaRang Reusable: Google Search Console Rich Results Inspection` |
| `.github/workflows/reusable-nextjs-isolated-tests.yml` | 302 | `workflow` | `MetaRang Reusable: Next.js Isolated Test Suite` |
| `.github/workflows/reusable-nextjs-lighthouse.yml` | 131 | `workflow` | `MetaRang Reusable: Next.js Lighthouse Performance Tests` |
| `.github/workflows/reusable-pr-governance.yml` | 156 | `workflow` | `MetaRang Core: PR Governance & Mandatory Policy Gate` |
| `.github/workflows/reusable-security-gate.yml` | 207 | `workflow` | `MetaRang Reusable Security Gate` |
| `.github/workflows/reusable-semantic-release.yml` | 49 | `workflow` | `MetaRang Core: Automated Semantic Release` |
| `actions/agent-redteam/action.yml` | 38 | `composite_action` | `MetaRang Context-Aware AI Red Team Agent` |
| `actions/dast-nuclei/action.yml` | 72 | `composite_action` | `MetaRang DAST Scanner (Nuclei on Staging)` |
| `actions/detect-stack/action.yml` | 62 | `composite_action` | `MetaRang Detect Project Stack` |
| `actions/governance/pr-policy-check/action.yml` | 36 | `composite_action` | `MetaRang PR Governance Policy Check` |
| `actions/scan-deps/action.yml` | 13 | `composite_action` | `MetaRang Dependency & Misconfig Scanner (Trivy)` |
| `actions/scan-sast/action.yml` | 165 | `composite_action` | `MetaRang SAST Scanner (Semgrep + SARIF)` |
| `actions/scan-secrets/action.yml` | 58 | `composite_action` | `MetaRang Secret Scanner (Gitleaks CLI)` |
| `actions/stack-go/action.yml` | 151 | `composite_action` | `MetaRang Go Security Stack (govulncheck + gosec)` |
| `actions/stack-go/scan-modules.py` | 48 | `python` | `workspace_members`, `main` |
| `actions/stack-laravel/action.yml` | 14 | `composite_action` | `MetaRang PHP / Laravel Security Stack` |
| `actions/stack-node/action.yml` | 18 | `composite_action` | `MetaRang Node / Next.js Security Stack` |
| `actions/stack-solidity/action.yml` | 19 | `composite_action` | `MetaRang Solidity Security Stack (Slither + Foundry Fuzzing)` |
| `agents/context_collector.py` | 79 | `python` | `SENSITIVE_KEYWORDS`, `ALLOWED_EXTS`, `MAX_DIFF_CHARS`, `MAX_CONTEXT_FILES`, `MAX_FILE_CHARS`, `get_pr_diff`, `collect_sensitive_context` |
| `agents/redteam_agent.py` | 258 | `python` | `BLOCKING_SEVERITIES`, `QuotaExhaustedError`, `load_prompts`, `call_gemini`, `gh_api`, `find_existing_pr_issue`, `upsert_security_issue`, `close_pr_issue_if_open`, `format_bilingual_report`, `main` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart TB
    subgraph Consumers["40 WORLD-OF-METARANG Repositories"]
        CALLER["metarang-core.yml\n(Zero-Touch Caller v2.3.0)"]
    end

    subgraph CoreEngine["ci-actions@v2 (Tier-0 · REPO-003)"]
        G1["Gate 1: governance\nreusable-pr-governance.yml"]
        G2["Gate 2: auto-ci & domain-pr-gates\nNode · Go · PHP · Python · Solidity · Next.js"]
        G3["Gate 3: security-gate\nGitleaks · Semgrep · Trivy · Stack Sec · AI Red Team"]
        G4["Gate 4: ai-spec-gate\ngemini-spec-hard-gate (needs: governance, security-gate)"]
        REL["reusable-semantic-release.yml\n+ reusable-issue-guard.yml"]
        TAG["ci-and-floating-tag.yml\n(pytest 100% PASS -> shift @v2)"]
    end

    subgraph Controls["Central Policies & Verification"]
        CFG["configs/\ngate-status.json · gitleaks.toml · semgrep-custom-rules.yml\ntrivy-policy.yaml · nuclei-profile.yaml"]
        AI["agents/redteam_agent.py\n+ 6 Stack Pentester Prompts"]
    end

    CALLER --> G1
    CALLER --> G2
    CALLER --> G3
    G1 --> G4
    G3 --> G4
    G3 --> CFG
    G3 --> AI
    CALLER -.->|"push main / issues"| REL
    TAG -.->|"publishes verified tag"| Consumers
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant PR as Consumer PR (Any of 40 Repos)
    participant Gov as reusable-pr-governance.yml@v2
    participant Auto as reusable-auto-ci.yml@v2
    participant Sec as reusable-security-gate.yml@v2
    participant Spec as reusable-ai-spec-gate.yml@v2
    participant Gem as Gemini API (2.5-flash / 2.5-pro)

    PR->>Gov: Validate Conventional Title, Citizen-ID, DCO & Linked Issue
    PR->>Auto: Detect Stack & Run Deterministic Tests / JSON Checks
    PR->>Sec: Run Gitleaks + Semgrep + Trivy + Stack Scanners
    Sec->>Gem: agent-redteam (stack pentester prompt + PR diff)
    Gem-->>Sec: Structured Red-Team Verdict
    Note over Gov,Sec: Sequential AI Queueing prevents 429 collisions
    Gov-->>Spec: Outputs (task_uid, linked_issue_number, citizen_id)
    Sec-->>Spec: security-summary-gate PASS
    Spec->>Gem: gemini-spec-hard-gate (Issue AC vs PR Diff)
    Gem-->>Spec: PASS / BLOCK Verdict
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `reusable_workflows_count` | `11` |
| `total_workflows_count` | `14` |
| `composite_actions_count` | `12` |
| `third_party_sha40_pinning_pct` | `100.0` |
| `lf_line_endings_enforced` | `True` |
| `secrets_inherit_occurrences` | `0` |
| `gate_status_repo_count` | `39` |
| `actual_org_repo_count` | `40` |
| `policy_drift` | `configs/gate-status.json still declares total_enforced_repositories=39 (missing audit-engine REPO-040); semgrep-custom-rules.yml marks unpinned external actions as WARNING instead of ERROR` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Status | Location | Forensic Observation |
| :--- | :---: | :---: | :--- | :--- |
| **SEC-CI-01** | **HIGH** | **REMEDIATED** (`ci-actions#62`) | `actions/scan-secrets/action.yml:13-17` | Downloads `gitleaks_8.21.2_linux_x64.tar.gz` via `curl -sSL` and installs it to `/usr/local/bin/gitleaks` without verifying its SHA-256 tarball checksum. |
| **SEC-CI-02** | **HIGH** | **REMEDIATED** (`ci-actions#62`) | `configs/gitleaks.toml:20-25` | Global allowlist exempts `^\.github/workflows/` and `^docs/` across all 40 repositories, creating a blind spot if secrets are leaked in workflow YAML or documentation files. |
| **SEC-CI-03** | **MEDIUM** | **REMEDIATED** (`ci-actions#62`) | `configs/semgrep-custom-rules.yml:52` | Rule `metarang-github-actions-unpinned-external-action` uses `severity: WARNING` instead of `ERROR`, allowing mutable third-party tags in consumer workflows to avoid hard-failing Semgrep. |
| **SEC-CI-04** | **MEDIUM** | **REMEDIATED** (`ci-actions#62`) | `.github/workflows/metarang-core.yml:16-20` | Top-level `permissions` grants broad `write` scopes (`contents`, `pull-requests`, `issues`, `security-events`) globally instead of least-privilege per-job permissions. |
| **SEC-CI-05** | **LOW** | **REMEDIATED** (`ci-actions#62`) | `configs/gate-status.json:4` | `total_enforced_repositories` is stale at `39` instead of the current `40` active repositories (`audit-engine` REPO-040 omitted). |

**Governance & Zero-Override Posture:** Every repository in `devops-cybersecurity` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-CI-01 (MEDIUM)** — `actions/scan-secrets/action.yml:13`: Re-downloads Gitleaks binary from GitHub Releases on every PR job across 40 repos instead of caching via `actions/cache` or tool-cache, risking GitHub Release rate throttling during multi-repo waves.
- **PERF-CI-02 (MEDIUM)** — `agents/redteam_agent.py:90,186-187`: Gemini Red Team calls `urllib.request.urlopen(..., timeout=30)` with primary `gemini-2.5-flash` and fallback `gemini-2.5-pro`; concurrent PR storms across 40 repos require exponential jitter and token-budget truncation verification.
- **TEST-CI-01 (HIGH)** — `tests/`: 5 pytest cases validate workflow YAML/SHA pinning, Go scanner, Next.js workflows, and gate-status lock, but `agents/redteam_agent.py` (258 LOC) and `agents/context_collector.py` (79 LOC) have 0 unit tests.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CI-01-GITLEAKS-SHA256` | `MR-INFRA-08-AUDIT` | Pin expected SHA-256 digest and verify `sha256sum -c` before installing `gitleaks_8.21.2_linux_x64.tar.gz` in `actions/scan-secrets/action.yml`. | Eliminates binary supply-chain tampering across all 40 repos. |
| **P0** | `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN` | `MR-ALN-14-SEC-VIP` | Remove blanket `^\.github/workflows/` and `^docs/` path exclusions from `configs/gitleaks.toml` (scope exceptions strictly to verified fixture files). | Closes secret-leak blind spot across workflows and docs. |
| **P1** | `MR-CI-03-SEMGREP-ERROR-AND-40REPOS` | `MR-ALN-15-CI-TESTS` | Upgrade `metarang-github-actions-unpinned-external-action` to `severity: ERROR`, update `configs/gate-status.json` to `total_enforced_repositories: 40`, and scope job-level permissions. | Hardens Zero-Override enforcement to full 40-repo parity. |
| **P1** | `MR-CI-04-REDTEAM-UNIT-TESTS` | `MR-ALN-15-CI-TESTS` | Add deterministic pytest unit tests mocking Gemini API 200/429/500 responses, missing-key fail-closed behavior, and diff context truncation for `redteam_agent.py` & `context_collector.py`. | Raises audit readiness from `81%` to `95%+`. |
| **P2** | `MR-CI-05-SCANNER-CACHE` | `MR-ALN-15-CI-TESTS` | Cache verified scanner binaries (Gitleaks/Semgrep/Trivy) with SHA-keyed tool caching to reduce PR wall-clock latency across 40-repo waves. | Accelerates CI throughput for multi-repo autonomous waves. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/ci-actions`** (`REPO-003` / شناسه عملیاتی `REPO-038` با مجوز `GNU AGPL-3.0`) موتور مرکزی و تغییرناپذیر DevSecOps، حاکمیت کد و CI/CD است که تمام ۴۰ مخزن **متاورس رنگ (متارنگ)** را از طریق تگ شناور `@v2` هدایت می‌کند. این مخزن شامل **۱۴ ورک‌فلو** (۱۱ ورک‌فلو قابل استفاده مجدد `workflow_call` به‌علاوه `ci-and-floating-tag.yml`، `daily-matrix-audit.yml` و `metarang-core.yml`)، **۱۲ اکشن ترکیبی (Composite Actions)**، ایجنت تیم قرمز هوش مصنوعی جمینای (`agents/redteam_agent.py` با ۲۵۸ خط کد و ۶ پرامپت تخصصی پشته)، سیاست‌های متمرکز بدون استثنا در `configs/` و مجموعه تست CI-for-CI برای تضمین پین‌کردن ۴۰ کاراکتری SHA و پایان خط LF است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-003` (شناسه عملیاتی `REPO-038`) · `WORLD-OF-METARANG/ci-actions` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`81%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **56** فایل (`3,009` خط کد/ورک‌فلو، `5` آزمون خودکار، `44` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی و ورک‌فلوهای مخزن `ci-actions` روی کامیت `fab0cb9a3b7c` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/ci-actions.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-CI-01 (HIGH — REMEDIATED via `ci-actions#62`)** — `actions/scan-secrets/action.yml:13-17`: Downloads `gitleaks_8.21.2_linux_x64.tar.gz` via `curl -sSL` and installs it to `/usr/local/bin/gitleaks` without verifying its SHA-256 tarball checksum.
2. **SEC-CI-02 (HIGH — REMEDIATED via `ci-actions#62`)** — `configs/gitleaks.toml:20-25`: Global allowlist exempts `^\.github/workflows/` and `^docs/` across all 40 repositories, creating a blind spot if secrets are leaked in workflow YAML or documentation files.
3. **SEC-CI-03 (MEDIUM — REMEDIATED via `ci-actions#62`)** — `configs/semgrep-custom-rules.yml:52`: Rule `metarang-github-actions-unpinned-external-action` uses `severity: WARNING` instead of `ERROR`, allowing mutable third-party tags in consumer workflows to avoid hard-failing Semgrep.
4. **SEC-CI-04 (MEDIUM — REMEDIATED via `ci-actions#62`)** — `.github/workflows/metarang-core.yml:16-20`: Top-level `permissions` grants broad `write` scopes (`contents`, `pull-requests`, `issues`, `security-events`) globally instead of least-privilege per-job permissions.
5. **SEC-CI-05 (LOW — REMEDIATED via `ci-actions#62`)** — `configs/gate-status.json:4`: `total_enforced_repositories` is stale at `39` instead of the current `40` active repositories (`audit-engine` REPO-040 omitted).

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`5` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CI-01-GITLEAKS-SHA256` | `MR-INFRA-08-AUDIT` | Pin expected SHA-256 digest and verify `sha256sum -c` before installing `gitleaks_8.21.2_linux_x64.tar.gz` in `actions/scan-secrets/action.yml`. | Eliminates binary supply-chain tampering across all 40 repos. |
| **P0** | `MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN` | `MR-ALN-14-SEC-VIP` | Remove blanket `^\.github/workflows/` and `^docs/` path exclusions from `configs/gitleaks.toml` (scope exceptions strictly to verified fixture files). | Closes secret-leak blind spot across workflows and docs. |
| **P1** | `MR-CI-03-SEMGREP-ERROR-AND-40REPOS` | `MR-ALN-15-CI-TESTS` | Upgrade `metarang-github-actions-unpinned-external-action` to `severity: ERROR`, update `configs/gate-status.json` to `total_enforced_repositories: 40`, and scope job-level permissions. | Hardens Zero-Override enforcement to full 40-repo parity. |
| **P1** | `MR-CI-04-REDTEAM-UNIT-TESTS` | `MR-ALN-15-CI-TESTS` | Add deterministic pytest unit tests mocking Gemini API 200/429/500 responses, missing-key fail-closed behavior, and diff context truncation for `redteam_agent.py` & `context_collector.py`. | Raises audit readiness from `81%` to `95%+`. |
| **P2** | `MR-CI-05-SCANNER-CACHE` | `MR-ALN-15-CI-TESTS` | Cache verified scanner binaries (Gitleaks/Semgrep/Trivy) with SHA-keyed tool caching to reduce PR wall-clock latency across 40-repo waves. | Accelerates CI throughput for multi-repo autonomous waves. |

</div>
