# WORLD-OF-METARANG / `task-hub` (`REPO-001`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage2-arch` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `e2819ebdf3709605298d7ec0b67afea93d348135` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/task-hub` (`REPO-001`, `AGPL-3.0-only`) is the Single Point of Entry, Autonomous Governance Orchestrator, and Verified **XP Equity Ledger** governing all 40 public repositories of the MetaRang ecosystem. It combines a 5-module Cloudflare Worker (`worker/src/index.js` 1,614 LOC + `fanout-utils.js`, `media-discussions.js`, `projects-sync.js`, `staged-publication-queue.js`), 11 Python lifecycle/ledger scripts (`scripts/task_lifecycle_orchestrator.py` 802 LOC, `rebuild_ledgers.py` 294 LOC, etc.), a bidirectional Google Sheets bridge (`apps-script/Code.gs`), 6 domain YAML issue templates, and 5 GitHub Actions workflows that mirror multi-repo sub-issues, compute 5-KPI `S_final = S_task * Q_exec` scores with effort-preserving multi-repo `gamma = min(2.0, 1 + 0.25*(N-1))`, and publish live developer portfolios.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-001` · `WORLD-OF-METARANG/task-hub` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`cloudflare-workers-and-declarative-ledger`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`95%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `e2819ebdf3709605298d7ec0b67afea93d348135` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **210** tracked files (`0` `.pyc` binaries) · **6621** source/workflow LOC (`6942` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **5** test file(s) (`321` LOC, **13** test cases) · `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v && npm --prefix worker test` | Local verification run |
| **Extracted AST / Workflow Symbols** | **129** indexed symbols, workflows, gRPC services & schemas | `code-graph/snapshots/repos/task-hub.symbols.json` |
| **Atomic-Lock Peers** | `repo-topology`, `ci-actions`, `github-bale-router`, `metarang-media`, `audit-engine` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, Protobuf contract, workflow YAML, and JSON Schema on `origin/main` (`e2819ebdf370`) was parsed directly via AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/build-science-resume.yml` | 65 | `workflow` | `Rebuild Templates, Science Pages & Contributor Resumes` |
| `.github/workflows/capture-3d-preview.yml` | 67 | `workflow` | `Capture 3D Architecture Preview` |
| `.github/workflows/metarang-core.yml` | 48 | `workflow` | `MetaRang Unified Governance & CI` |
| `.github/workflows/sla-watchdog.yml` | 46 | `workflow` | `Automated SLA Deadline Warning & Stalled Task Unassign Watchdog` |
| `.github/workflows/validate-task-schema.yml` | 66 | `workflow` | `Task Schema Audit & Autonomous Lifecycle Orchestrator (v2.2.0)` |
| `apps-script/Code.gs` | 332 | `apps_script` | `onOpen`, `getConfig_`, `optCol_`, `setCellIfCol_`, `publishReadyTasks`, `syncTemplateSchema`, `dispatchDueTasks`, `doPost` |
| `scripts/clean_slate_transfer_prep.py` | 281 | `python` | `process_repo`, `main` |
| `scripts/compile_historical_events_up_to_date.py` | 335 | `python` | `build_queue` |
| `scripts/generalize_approved_templates.py` | 157 | `python` | `validate_yaml_document`, `verify_child_bug_only_template`, `generalize_from_records`, `run_pipeline` |
| `scripts/generate_org_gemini_context.py` | 143 | `python` | `load_repos`, `render_gemini_md`, `generate_all`, `main` |
| `scripts/google-sheets-oneway-discussions-sync.gs` | 107 | `apps_script` | `syncDiscussionsFromGitHubOneWay`, `syncRepoReadmesMasterFromAudit` |
| `scripts/org_repo_manager.py` | 264 | `python` | `clean_desc`, `apply_metadata`, `create_task_hub`, `wait_for_repo`, `transfer_and_configure`, `main` |
| `scripts/rebuild_ledgers.py` | 294 | `python` | `load_json`, `write_md`, `resolve_tier_badge`, `rank_medal`, `build_readme_developer_component`, `main` |
| `scripts/setup_labels.sh` | 34 | `shell` | `setup_labels.sh` |
| `scripts/setup_projects_v2.py` | 419 | `python` | `gql`, `get_org_and_projects`, `get_project_fields`, `ensure_project`, `ensure_fields`, `set_field`, `add_epic`, `main` |
| `scripts/sync_templates_from_schema.py` | 137 | `python` | `yq`, `dump_yaml`, `validate_schema`, `build_yaml_dict`, `main` |
| `scripts/synthesize_deep_engineering_discussions.py` | 371 | `python` | `count_pure_prose_words`, `inspect_local_repo_evidence`, `synthesize_item_longform`, `rebuild_all_queue_items` |
| `scripts/task_lifecycle_orchestrator.py` | 802 | `python` | `gh_api`, `gh_graphql`, `get_repo_file`, `put_repo_file`, `delete_repo_file`, `parse_sections`, `find_field`, `default_directory_for_layer`, … (+12) |
| `worker/src/fanout-utils.js` | 122 | `javascript` | `normalizeRepoSlug`, `resolveFanoutTargets`, `computeSubIssueScore`, `computeProgressRatio`, `buildMirroredSubIssueBody` |
| `worker/src/index.js` | 1614 | `javascript` | `toBase64Url`, `pemToArrayBuffer`, `createAppJwt`, `getInstallationToken`, `jsonResp`, `ghFetch`, `ghGraphQL`, `verifyApiKey`, … (+18) |
| `worker/src/media-discussions.js` | 385 | `javascript` | `getIsoWeek`, `loadMediaConfig`, `createDiscussion`, `updateDiscussion`, `handleExternalMediaPublish`, `handleMediaWebhookEvent`, `runMediaCronTick` |
| `worker/src/projects-sync.js` | 141 | `javascript` | `classifyRepo`, `inferStatus`, `inferPriorityAndType`, `addItemAndSetFields`, `handleProjectWebhookEvent` |
| `worker/src/staged-publication-queue.js` | 391 | `javascript` | `countPureProseWords`, `computeSlaDeliveryBadge`, `enrichWithGeminiEvidenceEngine`, `renderBilingualDiscussionPayload`, `renderBacklinkMarkdownCard`, `processNextQueuedDiscussionTick`, `buildAutoLongformBilingualProse`, `enqueueStagedMediaDiscussionItem`, … (+2) |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Intake["Dual-Channel Governance Intake"]
        GHF["GitHub Issue Templates (6 Domains)"]
        GS["Google Sheets Bridge (apps-script/Code.gs)"]
        AUD["audit-engine Signed Telemetry"]
    end

    subgraph Hub["task-hub (Tier-0 · REPO-001)"]
        WKR["Cloudflare Governance Worker\nworker/src/index.js (v2.4.0)"]
        FAN["fanout-utils.js & projects-sync.js"]
        ORCH["scripts/task_lifecycle_orchestrator.py\n+ scripts/rebuild_ledgers.py"]
        LED["ledger/*.json & schema/scoring-matrix.json\n(S_final = S_task * gamma/N * Q_exec)"]
    end

    subgraph Mesh["40-Repository Downstream Mesh"]
        REPOS["39 Target Repositories\n(Mirrored Sub-Issues & Draft PRs)"]
        BALE["github-bale-router (BaleRouterRPC)"]
        MEDIA["metarang-media (Staged Discussions)"]
        PORT["README.md Live Leaderboard\n+ contributors/profiles/HM-*.md"]
    end

    GHF --> WKR
    GS -->|"X-API-Key"| WKR
    AUD -->|"/api/audit/ingest"| WKR
    WKR --> FAN --> REPOS
    WKR -->|"RPC"| BALE
    WKR --> MEDIA
    WKR --> LED
    LED --> ORCH --> PORT
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Dev as Contributor (@handle · HM-ID)
    participant Repo as Target Repo PR (ci-actions@v2)
    participant Worker as task-hub Cloudflare Worker
    participant Ledger as ledger/verified-completions.json
    participant CI as build-science-resume.yml

    Dev->>Repo: Open PR linked to Task-UID & Citizen-ID
    Repo->>Repo: Pass governance, auto-ci, security-gate, ai-spec-gate
    Repo->>Worker: POST /api/github-webhook (pull_request.closed merged)
    Worker->>Worker: verifyGithubSignature() & parse Gemini KPI telemetry
    Worker->>Worker: Compute baseScore=(S_task*gamma)/N, Q_exec in [0.70,1.25], S_final
    Worker->>Ledger: Optimistic 409-retry commit (completions + evaluations/HM-*.md)
    Ledger->>CI: Trigger build-science-resume.yml on main push
    CI->>CI: python scripts/rebuild_ledgers.py
    CI-->>Dev: Update README.md Leaderboard markers & contributors/profiles/HM-*.md
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `system_version` | `2.1.0` |
| `worker_version` | `2.4.0` |
| `scoring_matrix_schema` | `2.2.0` |
| `xp_base_formula` | `S_task = B_level * (1 + W_tech + W_platform + W_cross)` |
| `xp_multi_repo_gamma` | `gamma = min(2.0, 1.0 + 0.25 * (N - 1)); baseScore = round(((S_task * gamma) / N) * 10) / 10` |
| `xp_final_formula` | `S_final = round(baseScore * Q_exec * 10) / 10 where Q_exec = round((0.70 + (weighted100/100)*0.55)*100)/100 in [0.70, 1.25]` |
| `kpi_weights_sum` | `0.25 + 0.25 + 0.20 + 0.15 + 0.15 = 1.00` |
| `registry_total_repositories` | `40` |
| `registry_defect` | `schema/repo-registry.json audit-engine (REPO-040) entry has url='https://github.com/WORLD-OF-METARANG/ci-actions' and ci_profile='github-actions'` |
| `dynamic_readme_markers` | `["<!-- METARANG-DEVELOPER-RANKING:START -->", "<!-- METARANG-DEVELOPER-RANKING:END -->"]` |
| `bale_rpc_binding` | `BALE_ROUTER -> metarang-github-bale-router (BaleRouterRPC)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-TH-01** | **CRITICAL** | `worker/src/index.js:205-206` | `verifyGithubSignature()` fails open (`if (!env.GITHUB_WEBHOOK_SECRET) return true;`), allowing any unauthenticated HTTP caller to forge `pull_request.closed` webhooks, mint arbitrary XP in `ledger/verified-completions.json`, and trigger privileged GitHub App writes if the secret is ever unset. |
| **SEC-TH-02** | **HIGH** | `worker/src/index.js:200-219, 1520-1545` | `verifyApiKey()`, `verifyGithubSignature()`, and unwired `handleAutoApproveGreenPr()` compare secrets (`WORKER_API_KEY`, `X-Hub-Signature-256`) with non-constant-time `===`/`!==` operators instead of `crypto.subtle.timingSafeEqual`, introducing timing side-channels alongside dead privileged code (`handleAutoApproveGreenPr`). |
| **SEC-TH-03** | **HIGH** | `.github/workflows/metarang-core.yml:1-48` | Tier-0 `task-hub` completely omits the `security-gate` job (`reusable-security-gate.yml@v2`), disabling Gitleaks secret scanning, Semgrep SAST, Trivy, and AI Redteam on Pull Requests; `ai-spec-gate` also lacks `security-gate` in `needs:`. |
| **SEC-TH-04** | **MEDIUM** | `schema/repo-registry.json & worker/src/index.js:1259` | `schema/repo-registry.json` lists `audit-engine` (`REPO-040`) with stale `url: https://github.com/WORLD-OF-METARANG/ci-actions` and `ci_profile: github-actions`; `worker/src/index.js:1259` excludes `'all-39-repos'` but NOT `'all-40-repos'` from `repoSet`, skewing multi-repo XP division on 40-repo epics. |
| **SEC-TH-05** | **MEDIUM** | `metarang.dna.json, worker/wrangler.toml:10-12 & .github/workflows/{build-science-resume,sla-watchdog}.yml` | `metarang.dna.json` reports `has_agents_md: false`, `atomic_lock_peers: []`, and `mandatory_verification_commands: []`; `wrangler.toml` comments state 30-minute heartbeat while cron is `*/10 * * * *`; automated workflow commits omit `-s` DCO sign-off. |

**Governance & Zero-Override Posture:** Every repository in `architecture-topology` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), SHA-256 digests (`hashlib.sha256` / `crypto.subtle`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-TH-01 (MEDIUM)** — `worker/src/index.js:1325-1370`: GitHub Contents API optimistic-locking loop (`attempt <= 4`) on `ledger/verified-completions.json` faces write contention under high concurrent PR merge bursts at 100M+ ecosystem contributor scale without Durable Object serialization or queue batching.
- **TEST-TH-01 (MEDIUM)** — `tests/ & worker/tests/fanout.test.mjs`: 13 tests cover template generalization, deep discussion synthesis, and fanout helpers, but zero unit tests exercise `verifyGithubSignature()` fail-closed behavior, `Q_exec` / `multiRepoGamma` boundary math, or `task_lifecycle_orchestrator.py` (802 LOC).

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-TH-01-FAILCLOSED-WEBHOOK` | `MR-INFRA-04-WORKER` | Fail-closed `verifyGithubSignature()` when `GITHUB_WEBHOOK_SECRET` is empty, switch all secret/HMAC checks to constant-time `crypto.subtle.timingSafeEqual`, and remove or formally gate dead `handleAutoApproveGreenPr()`. | Eliminates critical XP-forgery and unauthenticated webhook takeover vector. |
| **P0** | `MR-TH-02-RESTORE-SEC-GATE` | `MR-INFRA-03-CI` | Add `security-gate` (`reusable-security-gate.yml@v2`) to `.github/workflows/metarang-core.yml` with `ai-spec-gate.needs: [governance, security-gate]` and add `-s` DCO sign-off to automated bot commits. | Restores full 4-gate Zero-Override DevSecOps protection on Tier-0 hub. |
| **P1** | `MR-TH-03-REGISTRY-40-SYNC` | `MR-AUDIT-05-RESUME-CI-FIX` | Correct `audit-engine` URL (`https://github.com/WORLD-OF-METARANG/audit-engine`) and `ci_profile: python` in `schema/repo-registry.json`, and exclude `'all-40-repos'` in `worker/src/index.js:1259`. | Ensures 40/40 repository metadata parity and accurate multi-repo XP math. |
| **P1** | `MR-TH-04-XP-GAMMA-TEST-SUITE` | `MR-INFRA-04-WORKER` | Add deterministic unit tests for `verifyGithubSignature`, `Q_exec` bounds `[0.70, 1.25]`, `multiRepoGamma` ceiling `2.0`, and `task_lifecycle_orchestrator.py` state transitions. | Raises confidence on XP accounting and autonomous issue orchestration. |
| **P2** | `MR-TH-05-DO-LEDGER-SERIALIZER` | `MR-INFRA-04-WORKER` | Introduce a Cloudflare Durable Object write queue for `ledger/*.json` commits and refresh `metarang.dna.json` (`has_agents_md: true`, peers, verify commands). | Eliminates GitHub 409 SHA conflicts under concurrent contributor merges. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/task-hub`** (`REPO-001` با مجوز `GNU AGPL-3.0`) نقطه ورود واحد (Single Point of Entry)، موتور حکمرانی خودکار و **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** برای تمامی ۴۰ مخزن عمومی زیست‌بوم متارنگ است. این مخزن شامل ورکر ۵-ماژوله کلودفلر (`worker/src/index.js` با ۱٬۶۱۴ خط کد)، ۱۱ اسکریپت پایتونی ارکستراسیون و بازسازی دفترکل (`task_lifecycle_orchestrator.py`، `rebuild_ledgers.py`)، پل دوطرفه گوگل شیت (`apps-script/Code.gs`)، ۶ قالب رسمی تسک و ۵ ورک‌فلو گیت‌هاب اکشنز برای توزیع ساب‌ایشوهای چندمخزنی، محاسبه ضریب ۵ شاخص `Q_exec` به همراه ضریب چندمخزنی `gamma` و انتشار زنده تالار افتخارات و رزومه‌های بین‌المللی توسعه‌دهندگان است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-001` · `WORLD-OF-METARANG/task-hub` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` (معماری، توپولوژی و قراردادهای کلان) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `AI-Governance-Specs` (`cloudflare-workers-and-declarative-ledger`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`95%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `e2819ebdf3709605298d7ec0b67afea93d348135` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **210** فایل (`6621` خط کد/ورک‌فلو، `13` آزمون خودکار، `129` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `repo-topology`, `ci-actions`, `github-bale-router`, `metarang-media`, `audit-engine` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، قراردادها و ورک‌فلوهای مخزن `task-hub` روی کامیت `e2819ebdf370` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/task-hub.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`repo-topology`, `ci-actions`, `github-bale-router`, `metarang-media`, `audit-engine`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-TH-01 (CRITICAL)** — `worker/src/index.js:205-206`: `verifyGithubSignature()` fails open (`if (!env.GITHUB_WEBHOOK_SECRET) return true;`), allowing any unauthenticated HTTP caller to forge `pull_request.closed` webhooks, mint arbitrary XP in `ledger/verified-completions.json`, and trigger privileged GitHub App writes if the secret is ever unset.
2. **SEC-TH-02 (HIGH)** — `worker/src/index.js:200-219, 1520-1545`: `verifyApiKey()`, `verifyGithubSignature()`, and unwired `handleAutoApproveGreenPr()` compare secrets (`WORKER_API_KEY`, `X-Hub-Signature-256`) with non-constant-time `===`/`!==` operators instead of `crypto.subtle.timingSafeEqual`, introducing timing side-channels alongside dead privileged code (`handleAutoApproveGreenPr`).
3. **SEC-TH-03 (HIGH)** — `.github/workflows/metarang-core.yml:1-48`: Tier-0 `task-hub` completely omits the `security-gate` job (`reusable-security-gate.yml@v2`), disabling Gitleaks secret scanning, Semgrep SAST, Trivy, and AI Redteam on Pull Requests; `ai-spec-gate` also lacks `security-gate` in `needs:`.
4. **SEC-TH-04 (MEDIUM)** — `schema/repo-registry.json & worker/src/index.js:1259`: `schema/repo-registry.json` lists `audit-engine` (`REPO-040`) with stale `url: https://github.com/WORLD-OF-METARANG/ci-actions` and `ci_profile: github-actions`; `worker/src/index.js:1259` excludes `'all-39-repos'` but NOT `'all-40-repos'` from `repoSet`, skewing multi-repo XP division on 40-repo epics.
5. **SEC-TH-05 (MEDIUM)** — `metarang.dna.json, worker/wrangler.toml:10-12 & .github/workflows/{build-science-resume,sla-watchdog}.yml`: `metarang.dna.json` reports `has_agents_md: false`, `atomic_lock_peers: []`, and `mandatory_verification_commands: []`; `wrangler.toml` comments state 30-minute heartbeat while cron is `*/10 * * * *`; automated workflow commits omit `-s` DCO sign-off.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`13` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-TH-01-FAILCLOSED-WEBHOOK` | `MR-INFRA-04-WORKER` | Fail-closed `verifyGithubSignature()` when `GITHUB_WEBHOOK_SECRET` is empty, switch all secret/HMAC checks to constant-time `crypto.subtle.timingSafeEqual`, and remove or formally gate dead `handleAutoApproveGreenPr()`. | Eliminates critical XP-forgery and unauthenticated webhook takeover vector. |
| **P0** | `MR-TH-02-RESTORE-SEC-GATE` | `MR-INFRA-03-CI` | Add `security-gate` (`reusable-security-gate.yml@v2`) to `.github/workflows/metarang-core.yml` with `ai-spec-gate.needs: [governance, security-gate]` and add `-s` DCO sign-off to automated bot commits. | Restores full 4-gate Zero-Override DevSecOps protection on Tier-0 hub. |
| **P1** | `MR-TH-03-REGISTRY-40-SYNC` | `MR-AUDIT-05-RESUME-CI-FIX` | Correct `audit-engine` URL (`https://github.com/WORLD-OF-METARANG/audit-engine`) and `ci_profile: python` in `schema/repo-registry.json`, and exclude `'all-40-repos'` in `worker/src/index.js:1259`. | Ensures 40/40 repository metadata parity and accurate multi-repo XP math. |
| **P1** | `MR-TH-04-XP-GAMMA-TEST-SUITE` | `MR-INFRA-04-WORKER` | Add deterministic unit tests for `verifyGithubSignature`, `Q_exec` bounds `[0.70, 1.25]`, `multiRepoGamma` ceiling `2.0`, and `task_lifecycle_orchestrator.py` state transitions. | Raises confidence on XP accounting and autonomous issue orchestration. |
| **P2** | `MR-TH-05-DO-LEDGER-SERIALIZER` | `MR-INFRA-04-WORKER` | Introduce a Cloudflare Durable Object write queue for `ledger/*.json` commits and refresh `metarang.dna.json` (`has_agents_md: true`, peers, verify commands). | Eliminates GitHub 409 SHA conflicts under concurrent contributor merges. |

</div>

---

## Forensic Addendum (`AUDIT-v2026.12.19-R3` / `stage5a-portals`) — `MR-XP-BALE-NOTIFY-01`: `task-hub` → `github-bale-router` Per-Repo Bale XP Award Notification Gap & Signed HMAC Specification

### A. Line-Level Forensic Root-Cause Trace (`origin/main`)

1. **`task-hub/worker/src/index.js:1106-1115` (No Issue-Close XP Trigger):** `handleGithubWebhook()` handles `issues` events strictly for `["opened", "edited", "labeled"]` on `env.HUB_REPO`. Direct `issues.closed` completions never invoke XP award or Bale announcement flows.
2. **`task-hub/worker/src/index.js:1325-1382` (Incomplete 2-of-6 Payload & Missing Cumulative Ledger Aggregation):** Although `compData.completions` (`ledger/verified-completions.json`) is loaded and updated in memory at lines `1327-1368`, the notification at lines `1375-1382` only emits `totalXp` (the PR's `xp_awarded` + `base_score × Q_exec`), `repoName`, `task_uid`, `@pr.user.login` (`citizenId`), and `pr.html_url`. It omits **4 of the 6 mandatory fields**: (a) completed activity title (`pr.title` / issue title), (b) cumulative `total_xp` across all completions for `citizenId`, (c) `developer_level` / tier badge, (d) explicit integer `delivered_tasks_count`, and (e) direct bilingual resume URL (`contributors/profiles/<HM-ID>.md`).
3. **`task-hub/worker/src/index.js:265-280` (Silent RPC Error Swallowing & Static Fallback):** `notifyBale()` calls `env.BALE_ROUTER.notifyRepo(repoName, text, meta)`, catches and swallows exceptions at lines `270-272`, and falls back to a single static `env.BALE_CHAT_ID` (ignoring per-repo mapping) or silently returns at line `274` if `BALE_BOT_TOKEN`/`BALE_CHAT_ID` are unset.
4. **`task-hub/scripts/rebuild_ledgers.py:30-38, 167-168, 258-277` & `.github/workflows/build-science-resume.yml:32-65` (Async Profile Rebuild Emits Zero Bale Callback):** `resolve_tier_badge(total_xp)` (`L1_Pioneer` `<1200`, `L2_Senior` `>=1200`, `L3_Principal` `>=4000`, `L4_Grand_Architect` `>=10000`), cumulative `st["total_xp"]`, integer `len(st["completed"])`, and `contributors/profiles/{cid}.md` are computed ONLY asynchronously inside GitHub Actions after `verified-completions.json` is pushed — and neither the script nor workflow sends any signed callback to `github-bale-router`.
5. **`github-bale-router/worker.js:160-206, 350-397, 543-595, 980-1011, 1623-1634` (No Signed XP Callback Endpoint & Generic GitHub Merge Cards):** `fetch()` only serves `/audit/bale-receipts`, `/?test=1`, `/admin/sync-repos`, and GitHub webhooks (`POST /`). Direct `pull_request.closed` (`350-397`) and `issues.closed` (`543-595`) handlers send generic merge/close notices with zero XP data; the only XP regex (`980-1011`) lives inside `metarang-media` discussion briefs (`4320166284`); and `BaleRouterRPC.notifyRepo()` (`1623-1634`) lacks 6-field schema validation and `(repo_slug, task_uid, citizen_id)` idempotency.
6. **`github-bale-router/kv-seed.json:67-84, 1-270` (Verified Target Portal Mappings):** Target working groups are mapped (`repo:web-nextjs` → `5243326621`, `repo:app-reactjs` → `5619503559`, `repo:sso-web` → `5893559597`), while missing keys (such as `repo:audit-engine`) fall back to `FALLBACK_DEV_CHAT_ID` (`4812582801`) at `worker.js:1404,1415-1416`.

### B. Signed HMAC Callback Contract (`POST /api/xp-award` & `BaleRouterRPC.notifyXpAward`)

- **Transport & Auth:** `POST https://<bale-router-host>/api/xp-award` (plus worker-to-worker `BaleRouterRPC.notifyXpAward(payload)`):
  - Headers: `X-MetaRang-Signature-256: sha256=<hex>`, `X-MetaRang-Timestamp: <unix-seconds>` (reject if `|now - ts| > 300s`), `X-MetaRang-Delivery-Id: xp:<repo_slug>:<task_uid>:<citizen_id>`.
  - Signature input: `${timestamp}.${rawBody}` verified with `crypto.subtle.timingSafeEqual` against dedicated `XP_NOTIFY_HMAC_SECRET` (fail-closed HTTP `500`/`401` if unset).
  - Routing: `resolveRepoConfig(payload.repo_slug, env)` → KV key `repo:<target_repo_slug>` (`team_chat_id`), deduplicated in KV via `xp_award:<repo_slug>:<task_uid>:<citizen_id>` (`TTL = 604800s`), sent plain-text via `sendWithThreeBotPool()` (no `parse_mode`), and persisted via `recordVerifiedBaleReceipt()`.
- **Mandatory 6-Field JSON Payload Schema:**
  ```json
  {
    "schema_version": "1.0.0",
    "delivery_id": "xp:web-nextjs:MR-README-02-WAVE2:HM-2000001",
    "repo_slug": "web-nextjs",
    "task_uid": "MR-README-02-WAVE2",
    "citizen_id": "HM-2000001",
    "github_handle": "hosseinqadiri",
    "xp_awarded": 625.0,
    "xp_breakdown": { "base_score": 500.0, "multi_repo_gamma": 1.0, "q_exec": 1.25, "weighted_kpi_100": 100.0 },
    "activity_title": "docs(i18n-readme): author full-depth 7-language README bundle (MR-README-02-WAVE2)",
    "activity_url": "https://github.com/WORLD-OF-METARANG/web-nextjs/pull/246",
    "total_xp": 12450.5,
    "developer_level": "🏛️ Grand Architect / معمار ارشد",
    "developer_tier_slug": "L4_Grand_Architect",
    "delivered_tasks_count": 24,
    "resume_url": "https://github.com/WORLD-OF-METARANG/task-hub/blob/main/contributors/profiles/HM-2000001.md"
  }
  ```
- **Rich Persian Bale Message Format (All 6 Mandatory Fields Rendered Plain-Text):**
  ```text
  🏆 واریز امتیاز تخصصی و ارتقای رزومه بین‌المللی متارنگ ({project_title_fa})
  ━━━━━━━━━━━━━━━━━━━━
  ⚡ امتیاز کسب‌شده این فعالیت: +{xp_awarded} XP (پایه: {base_score} × ضریب Q_exec: {q_exec})
  📌 عنوان فعالیت تکمیل‌شده: {activity_title}
  🆔 شناسه تسک و مخزن: {task_uid} | WORLD-OF-METARANG/{repo_slug}
  👤 متخصص: @{github_handle} ({citizen_id})
  💎 مجموع کل امتیاز (Total XP): {total_xp} XP
  🎖 سطح تخصصی فعلی: {developer_level}
  📦 تعداد کل تسک‌های تحویل‌شده: {delivered_tasks_count} تسک تاییدشده
  📘 رزومه بین‌المللی متن‌باز (دوزبانه): {resume_url}
  🔗 لینک PR/ایشو: {activity_url}
  ```

### C. `task-hub`-Ready Work Package (`MR-XP-BALE-NOTIFY-01`)

| Field | Specification |
| :--- | :--- |
| **Proposed `Task-UID`** | `MR-XP-BALE-NOTIFY-01` (`Priority: P0`) |
| **Target Repos (Atomic Lock)** | `WORLD-OF-METARANG/task-hub` + `WORLD-OF-METARANG/github-bale-router` |
| **Concrete Acceptance Criteria** | 1. Add fail-closed HMAC-SHA256 `POST /api/xp-award` and `BaleRouterRPC.notifyXpAward()` in `github-bale-router/worker.js` enforcing all 6 mandatory fields, `300s` replay guard, KV idempotency, and `repo:<target_repo_slug>` routing via `sendWithThreeBotPool()`.<br>2. Update `task-hub/worker/src/index.js:1325-1389` and `scripts/rebuild_ledgers.py` / `.github/workflows/build-science-resume.yml` to compute cumulative `total_xp`, `developer_level` (shared tier thresholds), integer `delivered_tasks_count`, `activity_title`, and `resume_url`, dispatching signed `POST /api/xp-award` after profile commit (with unit tests verifying all 6 fields, invalid HMAC `401`, replay `409`, and repo-group routing for `web-nextjs`, `app-reactjs`, `sso-web`). |
| **Exact Verification Command** | `npm --prefix worker test && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` (in `task-hub`) AND `npm test` (in `github-bale-router`) |

<div dir="rtl" lang="fa-IR">

### ضمیمه کالبدشکافی فارسی (`MR-XP-BALE-NOTIFY-01`) — رفع شکاف اعلان واریز امتیاز XP در گروه بله هر مخزن

بررسی خط‌به‌خط کد منبع روی `origin/main` نشان داد که در وضعیت فعلی:
1. فایل `task-hub/worker/src/index.js` (خطوط `1375-1382`) هنگام مرج PR فقط امتیاز همان تسک و لینک PR را می‌فرستد و **عنوان فعالیت تکمیل‌شده، مجموع کل XP، سطح تخصصی توسعه‌دهنده (`developer_level`)، عدد صحیح تعداد تسک‌های تحویل‌شده (`delivered_tasks_count`) و لینک مستقیم رزومه دوزبانه در `task-hub`** را ارسال نمی‌کند؛ همچنین خطاهای RPC را در خطوط `270-272` بی‌صدا بلعیده و بسته شدن مستقیم ایشوها (`issues.closed`) را پوشش نمی‌دهد.
2. محاسبه `total_xp`، نشان سطح (`resolve_tier_badge` در `scripts/rebuild_ledgers.py:30-38`)، تعداد تسک‌های تحویل‌شده (`len(st["completed"])`) و ساخت فایل رزومه (`contributors/profiles/<HM-ID>.md`) تنها در ورک‌فلو `build-science-resume.yml` انجام می‌شود که هیچ فراخوانی امضاشده‌ای به `github-bale-router` ارسال نمی‌کند.
3. مخزن `github-bale-router/worker.js` (خطوط `160-206`, `350-397`, `543-595`) فاقد نقطه پایانی HTTP امضاشده با HMAC (`POST /api/xp-award`) و قالب‌ساز ۶-فیلدی `BaleRouterRPC.notifyXpAward()` است. بسته کاری اولویت `P0` با شناسه **`MR-XP-BALE-NOTIFY-01`** قرارداد کامل فراخوانی امضاشده HMAC-SHA256 و پیام فارسی غنی ۶-فیلدی را برای ارسال قطعی به گروه بله متناظر هر مخزن (`repo:<target_repo_slug>`) تعریف می‌کند.

</div>
