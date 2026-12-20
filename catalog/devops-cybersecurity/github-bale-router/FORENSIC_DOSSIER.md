# WORLD-OF-METARANG / `github-bale-router` (`REPO-010`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage1-devops` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `2cd784babb29c0be93b1f4ed50aaa70128201673` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/github-bale-router` (`REPO-010` / operational alias `REPO-039`, `v2.2.0`, `AGPL-3.0-only`) is the centralized Cloudflare Edge Worker (`metarang-github-bale-router`) routing GitHub Organization webhooks and internal `BaleRouterRPC` (`WorkerEntrypoint`) fan-out calls across **WORLD-OF-METARANG** to Bale Messenger groups (`tapi.bale.ai`). Engineered in a `1,702`-LOC Worker (`worker.js`), it implements a 3-Bot failover pool (`BALE_BOT_TOKEN_1..3`) with plain-text payloads (zero `parse_mode: 'Markdown'` 400 errors), dual-layer semantic deduplication (`180s` isolate + KV content-hash lock), 2-stage English-to-Persian glossary-masked translation (Gemini -> Workers AI `@cf/meta/m2m100-1.2b`), KV-persisted Bale delivery receipts (`GET /audit/bale-receipts`, 7-day TTL), 22-column Media Brief formatting, and dedicated Infrastructure Audit Group (`6129972728`) routing.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-010` (Operational alias `REPO-039`) · `WORLD-OF-METARANG/github-bale-router` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Edge-Worker` (`cloudflare-workers-kv-ai`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`90%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `2cd784babb29c0be93b1f4ed50aaa70128201673` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **21** tracked files (`0` `.pyc` binaries) · **1,827** source/workflow LOC (`2,218` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **2** test file(s) (`391` LOC, **8** test cases) · `npm test` | Local verification run |
| **Extracted AST / Workflow Symbols** | **35** indexed symbols, workflows & composite actions | `code-graph/snapshots/repos/github-bale-router.symbols.json` |
| **Atomic-Lock Peers** | `task-hub`, `ci-actions`, `audit-engine`, `metarang-media` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, workflow YAML, composite action, and policy artifact on `origin/main` (`2cd784babb29`) was parsed directly via Python AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `deploy.sh` | 65 | `config_or_script` | `deploy.sh` |
| `worker.js` | 1702 | `javascript` | `PROD_ISOLATE_SEMANTIC_LOCKS`, `ENV_KV_SEMANTIC_LOCKS`, `SEMANTIC_DEDUP_WINDOW_MS`, `computeSemanticBaleHash`, `getSynchronousLockMap`, `shouldSuppressDuplicateBaleMessage`, `INFRA_AUDIT_GROUP_ID`, `recordVerifiedBaleReceipt`, `isAuthorizedAuditRequest`, `ALLOWED_ORG` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Producers["Upstream Event & RPC Producers"]
        GH["GitHub Org Webhooks\n(40 WORLD-OF-METARANG Repos)"]
        TH["task-hub Worker\n(Service Binding -> BaleRouterRPC)"]
        AE["audit-engine\n(Plane B Probes & Escalations)"]
    end

    subgraph EdgeWorker["github-bale-router v2.2.0 (Tier-1 · REPO-010)"]
        ING["fetch() Ingress\nHMAC-SHA256 · /admin/sync-repos · /audit/bale-receipts"]
        DEDUP["2-Layer Semantic Dedup\n180s Isolate Map + KV Hash Lock"]
        TR["2-Stage Translator\nGlossary Mask -> Gemini -> Workers AI m2m100"]
        POOL["3-Bot Failover Pool\nBALE_BOT_TOKEN_1..3 (Plain Text)"]
        RPC["BaleRouterRPC (WorkerEntrypoint)\nnotifyRepo · notifySubIssueFanout · notifyInfraAudit"]
        KV[("Cloudflare KV\nREPO_REGISTRY_KV")]
    end

    subgraph Destinations["Bale Messenger Groups (tapi.bale.ai)"]
        TEAM["Team Working Groups\n(Per-Repo Routing)"]
        MEDIA["Media & Central Channels\n(22-Column News Cards)"]
        INFRA["Infra Audit Group\n(6129972728)"]
    end

    GH -->|"POST / + X-Hub-Signature-256"| ING
    TH -->|"Cloudflare RPC"| RPC
    AE -->|"GET /audit/bale-receipts"| ING
    ING --> DEDUP --> TR --> POOL
    RPC --> POOL
    ING <--> KV
    POOL <--> KV
    POOL --> TEAM
    POOL --> MEDIA
    POOL --> INFRA
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant GH as GitHub Org Webhook
    participant W as worker.js (Cloudflare Edge)
    participant KV as REPO_REGISTRY_KV
    participant AI as Gemini / Workers AI (m2m100)
    participant Bale as Bale Bot API (3-Bot Pool)

    GH->>W: POST / (X-GitHub-Event, X-Hub-Signature-256)
    W->>W: verifyGitHubSignature() (HMAC-SHA256 constant-time XOR)
    W-->>GH: 200 OK { accepted: true } (<100ms, ctx.waitUntil)
    W->>KV: resolveRepoConfig(repoName) & check semantic dedup lock (180s)
    W->>AI: translateTitle() with pre-masked glossary tokens
    AI-->>W: Normalized Persian technical summary
    W->>Bale: sendWithThreeBotPool() (Bot 1 -> Bot 2 -> Bot 3, no parse_mode)
    Bale-->>W: HTTP 200 { ok: true, result.message_id }
    W->>KV: recordVerifiedBaleReceipt() (7-day TTL)
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `kv_seed_total_entries` | `41` |
| `kv_seed_repo_keys` | `40` |
| `kv_seed_has_audit_engine` | `False` |
| `kv_seed_has_legacy_security_gate` | `True` |
| `rpc_methods_exported` | `["notifyInfraAudit", "getAuditReceipts", "notifyRepo", "notifySubIssueFanout"]` |
| `named_exports` | `["BaleRouterRPC", "resolveRepoConfig", "translateTitle", "cleanSnippet", "verifyGitHubSignature", "CENTRAL_CHANNELS"]` |
| `http_endpoints` | `["GET /audit/bale-receipts", "GET /?test=1", "POST /admin/sync-repos", "POST /"]` |
| `registry_drift` | `kv-seed.json omits repo:audit-engine (relying on hardcoded fallback in worker.js:1402) and retains legacy repo:security-gate` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-BR-01** | **CRITICAL** | `worker.js:193-195,1472-1519` | Unauthenticated diagnostic endpoint `GET /?test=1&chat_id=<id>&bot=<1|2|3>` allows any anonymous caller to send arbitrary Bale messages via the production 3-bot pool, invoke Gemini/Workers AI translation, and disclose KV repo configs (`sample_kv_lookup`). |
| **SEC-BR-02** | **HIGH** | `worker.js:223-228` | Fail-open HMAC verification: `if (env.GITHUB_WEBHOOK_SECRET)` skips webhook signature verification completely when `GITHUB_WEBHOOK_SECRET` is unset or empty instead of failing closed with HTTP 500/401. |
| **SEC-BR-03** | **HIGH** | `worker.js:82-89,1433-1436` | `isAuthorizedAuditRequest()` uses non-constant-time `Array.includes()` and accepts `GITHUB_WEBHOOK_SECRET` as an audit read key (violating secret domain separation); `handleAdminSync()` uses non-constant-time `!==` against `ADMIN_API_SECRET`. |
| **SEC-BR-04** | **HIGH** | `kv-seed.json` | `kv-seed.json` omits `repo:audit-engine` (`REPO-040`) while keeping legacy `repo:security-gate`, violating the 100% active-repository KV coverage invariant in `AGENTS.md`. |
| **SEC-BR-05** | **MEDIUM** | `worker.js:161-251` | No inbound rate-limiting or payload-size ceiling before `await request.text()` / `JSON.parse()` on webhook and diagnostic routes. |

**Governance & Zero-Override Posture:** Every repository in `devops-cybersecurity` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-BR-01 (MEDIUM)** — `worker.js:1-1702`: Monolithic 1,702-LOC single file mixes HTTP ingress, crypto verification, 3-bot failover, dedup, translation, event formatters, media sheet parsers, and RPC entrypoint, increasing maintenance and regression blast radius.
- **PERF-BR-02 (MEDIUM)** — `worker.js:66-80`: `recordVerifiedBaleReceipt()` performs read-modify-write on a single KV key (`bale_recent_receipts`) per delivery, creating lost-update races and hitting Cloudflare KV 1-write/sec/key limits under bursty multi-repo CI waves.
- **DEBT-BR-01 (LOW)** — `wrangler.toml & worker.js`: No `package.json` `wrangler` devDependency pinned for reproducible deployments; `deploy.sh` invokes unpinned `npx -y wrangler`.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-BR-01-LOCK-TEST-ENDPOINT` | `MR-AUDIT-03-BALE-RECEIPTS` | Require authenticated `ADMIN_API_SECRET` bearer token (constant-time) on `GET /?test=1` and restrict `chat_id` to allowlisted MetaRang group IDs. | Closes critical unauthenticated Bale spam & AI quota-drain vector. |
| **P0** | `MR-BR-02-FAIL-CLOSED-HMAC` | `MR-AUDIT-03-BALE-RECEIPTS` | Fail closed (HTTP 500/401) when `GITHUB_WEBHOOK_SECRET` is absent, separate `AUDIT_API_KEY` from webhook secret, and use Web Crypto constant-time comparison for all admin/audit tokens. | Hardens webhook and admin authentication boundaries. |
| **P1** | `MR-BR-03-KV-40REPO-PARITY` | `MR-INFRA-04-WORKER` | Add `repo:audit-engine` (`6129972728`) to `kv-seed.json`, mark `repo:security-gate` explicitly as legacy alias, and update `tests/router.test.mjs` to assert 40/40 coverage. | Restores 100% KV parity with `repo-topology/topology/repos.json`. |
| **P1** | `MR-BR-04-MODULARIZE-WORKER` | `MR-INFRA-18-BALE-DEDUP` | Refactor `worker.js` (1,702 LOC) into focused ES modules (`src/auth.js`, `src/bale-pool.js`, `src/dedup.js`, `src/translator.js`, `src/formatters/*`, `src/rpc.js`) and add negative-path security tests. | Reduces regression blast radius and improves maintainability. |
| **P2** | `MR-BR-05-RECEIPT-SHARDING` | `MR-AUDIT-03-BALE-RECEIPTS` | Replace single-key `bale_recent_receipts` RMW with Durable Object or KV list prefix pagination (`bale_receipt:<ts>:<id>`) to eliminate KV 1-write/sec contention. | Supports bursty 40-repo parallel release waves without lost receipts. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/github-bale-router`** (`REPO-010` / شناسه عملیاتی `REPO-039`، نسخه `2.2.0` با مجوز `GNU AGPL-3.0`) ورکر متمرکز کلودفلر (`metarang-github-bale-router`) برای مسیردهی وب‌هوک‌های گیت‌هاب و فراخوانی‌های داخلی `BaleRouterRPC` (`WorkerEntrypoint`) به گروه‌های پیام‌رسان بله (`tapi.bale.ai`) در کل سازمان **متاورس رنگ (متارنگ)** است. فایل `worker.js` (`۱٬۷۰۲` خط) شامل استخر ۳ رباته با تحمل خطا (`BALE_BOT_TOKEN_1..3`) و ارسال متن ساده بدون `parse_mode: 'Markdown'`، قفل حذف تکرار معنایی دولایه (`۱۸۰` ثانیه در ایزوله + KV)، موتور ترجمه دوزبانه با واژه‌نامه اختصاصی (Gemini -> Workers AI)، ثبت رسید تحویل قطعی در KV (`GET /audit/bale-receipts`)، قالب‌بندی ۲۲ ستونی اخبار رسانه و مسیردهی اختصاصی گروه بازرسی زیرساخت (`6129972728`) است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-010` (شناسه عملیاتی `REPO-039`) · `WORLD-OF-METARANG/github-bale-router` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Edge-Worker` (`cloudflare-workers-kv-ai`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`90%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `2cd784babb29c0be93b1f4ed50aaa70128201673` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **21** فایل (`1,827` خط کد/ورک‌فلو، `8` آزمون خودکار، `35` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `task-hub`, `ci-actions`, `audit-engine`, `metarang-media` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی و ورک‌فلوهای مخزن `github-bale-router` روی کامیت `2cd784babb29` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/github-bale-router.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`task-hub`, `ci-actions`, `audit-engine`, `metarang-media`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-BR-01 (CRITICAL)** — `worker.js:193-195,1472-1519`: Unauthenticated diagnostic endpoint `GET /?test=1&chat_id=<id>&bot=<1|2|3>` allows any anonymous caller to send arbitrary Bale messages via the production 3-bot pool, invoke Gemini/Workers AI translation, and disclose KV repo configs (`sample_kv_lookup`).
2. **SEC-BR-02 (HIGH)** — `worker.js:223-228`: Fail-open HMAC verification: `if (env.GITHUB_WEBHOOK_SECRET)` skips webhook signature verification completely when `GITHUB_WEBHOOK_SECRET` is unset or empty instead of failing closed with HTTP 500/401.
3. **SEC-BR-03 (HIGH)** — `worker.js:82-89,1433-1436`: `isAuthorizedAuditRequest()` uses non-constant-time `Array.includes()` and accepts `GITHUB_WEBHOOK_SECRET` as an audit read key (violating secret domain separation); `handleAdminSync()` uses non-constant-time `!==` against `ADMIN_API_SECRET`.
4. **SEC-BR-04 (HIGH)** — `kv-seed.json`: `kv-seed.json` omits `repo:audit-engine` (`REPO-040`) while keeping legacy `repo:security-gate`, violating the 100% active-repository KV coverage invariant in `AGENTS.md`.
5. **SEC-BR-05 (MEDIUM)** — `worker.js:161-251`: No inbound rate-limiting or payload-size ceiling before `await request.text()` / `JSON.parse()` on webhook and diagnostic routes.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`8` آزمون فعلی در برابر سطح بحرانیت `Tier-1-Mission-Critical`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-BR-01-LOCK-TEST-ENDPOINT` | `MR-AUDIT-03-BALE-RECEIPTS` | Require authenticated `ADMIN_API_SECRET` bearer token (constant-time) on `GET /?test=1` and restrict `chat_id` to allowlisted MetaRang group IDs. | Closes critical unauthenticated Bale spam & AI quota-drain vector. |
| **P0** | `MR-BR-02-FAIL-CLOSED-HMAC` | `MR-AUDIT-03-BALE-RECEIPTS` | Fail closed (HTTP 500/401) when `GITHUB_WEBHOOK_SECRET` is absent, separate `AUDIT_API_KEY` from webhook secret, and use Web Crypto constant-time comparison for all admin/audit tokens. | Hardens webhook and admin authentication boundaries. |
| **P1** | `MR-BR-03-KV-40REPO-PARITY` | `MR-INFRA-04-WORKER` | Add `repo:audit-engine` (`6129972728`) to `kv-seed.json`, mark `repo:security-gate` explicitly as legacy alias, and update `tests/router.test.mjs` to assert 40/40 coverage. | Restores 100% KV parity with `repo-topology/topology/repos.json`. |
| **P1** | `MR-BR-04-MODULARIZE-WORKER` | `MR-INFRA-18-BALE-DEDUP` | Refactor `worker.js` (1,702 LOC) into focused ES modules (`src/auth.js`, `src/bale-pool.js`, `src/dedup.js`, `src/translator.js`, `src/formatters/*`, `src/rpc.js`) and add negative-path security tests. | Reduces regression blast radius and improves maintainability. |
| **P2** | `MR-BR-05-RECEIPT-SHARDING` | `MR-AUDIT-03-BALE-RECEIPTS` | Replace single-key `bale_recent_receipts` RMW with Durable Object or KV list prefix pagination (`bale_receipt:<ts>:<id>`) to eliminate KV 1-write/sec contention. | Supports bursty 40-repo parallel release waves without lost receipts. |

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
