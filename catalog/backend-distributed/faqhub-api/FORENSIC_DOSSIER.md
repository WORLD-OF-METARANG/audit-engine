# WORLD-OF-METARANG / `faqhub-api` (`REPO-023`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage6-backend` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `d897e832ee15686ece2f82cecc74155de9f4f557` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/faqhub-api` (`REPO-023`, `AGPL-3.0-only`) is the **MetaRang / Anjoman-Ham (`انجمن حم`) Community Q&A & Knowledge Base REST API** (`api.faqhub.ir`) built on **PHP 8.4**, **Laravel 13**, **Laravel Sanctum 4.3**, **Spatie Activitylog 5.0**, and **13-tier MetaRang citizen level moderation** serving `faqhub-web` (`faqhub.ir`). Across **365** tracked files (`13,475` non-test LOC across `141` modules, **373** indexed symbols, **97** test files / `897` test methods / `923` cases / `16,608` test LOC), all raw SQL clauses are static literals (zero direct SQLi) and `/api/auth/me` is properly guarded by `auth:sanctum` — **yet deep forensic audit revealed critical server-side security & contract defects**: (1) global non-session-bound `oauth_state` cache key (OAuth Login CSRF + 2-user race), missing PKCE (`S256`), and `#token=` fragment delivery directly causing `faqhub-web` `SEC-FHW-01`; (2) complete server-side XSS sanitization bypass on Question store/update and Answer store because controllers read raw `$request->content` instead of `$request->validated()`, plus `HtmlSanitizer::unwrapNode()` & `div#sanitizer-wrapper` bypasses; (3) complete removal of API rate limiting on `origin/main` (commit `d43115aa`); (4) `OptionalAuthSanctum` ignoring `expires_at` (expired 1h tokens work forever); (5) unpublished-content IDOR disclosure chain (`QuestionController::show`, `CategoryController::questions`, `ActivityService`), dead-code bypass in `CommentPolicy::publish`, and public email enumeration in `AuthorController::index`; (6) production `docker-compose.yml` running `php artisan serve`; and (7) 8 concrete API contract mismatches with `faqhub-web` plus `0` live calls from `ai-mcp-server`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-023` · `WORLD-OF-METARANG/faqhub-api` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `backend-distributed` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Backend-Go-Laravel` (`laravel13-php84-qa-knowledge-api`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-3-Experience-Edge` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`89%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `d897e832ee15686ece2f82cecc74155de9f4f557` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **365** tracked files (`0` `.pyc` binaries) · **13,475** non-test code LOC (**30,083** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **97** test file(s) (`16,608` LOC, **897** test cases) · 97 test files (60 Feature + 28 Unit = 88 classes, 897 test methods / 923 DataProvider cases, 16,608 test LOC); host PHP is 8.3.6 vs required php ^8.4 and vendor/ is not installed in read-only sandbox; QuestionSecurityTest:99 & AnswerSecurityTest:84 actively assert unstripped <script> persistence and ApiRateLimiterTest was deleted in d43115aa | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **373** indexed symbols across **141** non-test source/workflow modules | `code-graph/snapshots/repos/faqhub-api.symbols.json` |
| **Atomic-Lock Peers** | `faqhub-web`, `sso-core`, `ai-mcp-server`, `shared-contracts`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:faqhub-api (team_chat_id: 5592462467, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`d897e832ee15`) was indexed directly (`141` non-test modules, `373` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `database/seeders/MigrateDatabaseSeeder.php` | 657 | `php` | `MigrateDatabaseSeeder`, `run` |
| `database/seeders/PersianDataSeeder.php` | 440 | `php` | `PersianDataSeeder`, `run` |
| `app/Http/Controllers/Api/QuestionController.php` | 438 | `php` | `QuestionController`, `index`, `search`, `store`, `show`, `update` |
| `app/Services/HtmlSanitizer.php` | 393 | `php` | `HtmlSanitizer`, `sanitize`, `escape` |
| `app/Rules/SecureImage.php` | 387 | `php` | `SecureImage`, `validate` |
| `app/Models/Question.php` | 337 | `php` | `Question`, `category`, `user`, `publisher`, `tags`, `answers` |
| `resources/views/emails/login-notification.blade.php` | 334 | `php` | *(entrypoint / config)* |
| `app/Http/Controllers/AuthController.php` | 331 | `php` | `AuthController`, `redirect`, `callback`, `me`, `logout` |
| `app/Services/ActivityService.php` | 316 | `php` | `ActivityService`, `getActivities`, `hasMoreActivities`, `getActivityStats` |
| `app/Http/Controllers/Api/DashboardController.php` | 295 | `php` | `DashboardController`, `stats`, `recommendedQuestions`, `popularQuestions`, `activeUsers`, `activity` |
| `app/Models/User.php` | 286 | `php` | `User`, `getImageUrlAttribute`, `getLevelNameAttribute`, `isAdmin`, `questions`, `publishedQuestions` |
| `app/Jobs/GenerateSitemaps.php` | 266 | `php` | `GenerateSitemaps`, `handle` |
| `app/Http/Controllers/Api/AnswerController.php` | 251 | `php` | `AnswerController`, `index`, `store`, `update`, `destroy`, `publish` |
| `app/Services/ActivityLogger.php` | 247 | `php` | `ActivityLogger`, `logQuestionCreated`, `logAnswerCreated`, `logCommentCreated`, `logVote`, `logPublishing` |
| `app/Http/Controllers/Api/CommentController.php` | 234 | `php` | `CommentController`, `index`, `store`, `update`, `destroy`, `publish` |
| `app/Http/Controllers/Api/AuthorController.php` | 224 | `php` | `AuthorController`, `index`, `show`, `questions` |
| `docker-compose.dev.yml` | 219 | `yml` | *(entrypoint / config)* |
| `app/Http/Controllers/Api/UserController.php` | 218 | `php` | `UserController`, `stats`, `activity`, `updateImage`, `profile`, `updateSettings` |
| `config/session.php` | 217 | `php` | *(entrypoint / config)* |
| `docker-compose.yml` | 201 | `yml` | *(entrypoint / config)* |
| `lang/en/validation.php` | 198 | `php` | *(entrypoint / config)* |
| `Dockerfile` | 196 | `(noext)` | *(entrypoint / config)* |
| `config/database.php` | 196 | `php` | *(entrypoint / config)* |
| `app/Services/QuestionFilterService.php` | 181 | `php` | `QuestionFilterService`, `filter`, `getPaginatedQuestions` |
| `app/Models/Answer.php` | 175 | `php` | `Answer`, `question`, `user`, `publisher`, `comments`, `votes` |
| `app/Policies/QuestionPolicy.php` | 172 | `php` | `QuestionPolicy`, `viewAny`, `view`, `create`, `update`, `delete` |
| `database/migrations/2026_01_05_000001_add_performance_indexes.php` | 165 | `php` | `up`, `down` |
| `config/sentry.php` | 144 | `php` | *(entrypoint / config)* |
| `config/logging.php` | 143 | `php` | *(entrypoint / config)* |
| `app/Models/Comment.php` | 142 | `php` | `Comment`, `user`, `publisher`, `commentable`, `votes`, `upVotes` |
| `app/Http/Controllers/Api/CategoryController.php` | 134 | `php` | `CategoryController`, `index`, `popular`, `store`, `show`, `questions` |
| `config/app.php` | 127 | `php` | *(entrypoint / config)* |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Consumers["Frontend & AI Consumers"]
        WEB["faqhub-web (Next.js 15)
8 Contract Mismatches + SEC-FHW-01"]
        MCP["ai-mcp-server (Edge Worker)
Atomic Peer (0 Live API Calls)"]
    end

    subgraph FAQAPI["faqhub-api (Laravel 13 · PHP 8.4 · REPO-023)"]
        AUTH["AuthController (/api/auth/*)
Global oauth_state · No PKCE · #token="]
        OPT["OptionalAuthSanctum
Ignores expires_at!"]
        QA["Questions · Answers · Comments · Votes
Bypasses validated() XSS Sanitization"]
        POL["13-Level Citizen Policies
CommentPolicy Dead Code · IDOR Leaks"]
        DASH["Categories · Tags · Authors · Dashboard
0 Rate Limiting · Unbounded Pagination"]
    end

    subgraph Infra["Upstream & Storage"]
        SSO["sso-core (Time-Tunnel OAuth)"]
        META["api.metarang.com
FetchUserLevel Job"]
        DB["MySQL 8.4 + Redis 7
Global StartSession Overhead"]
        REV["Reverb :8080 (Unused)
allowed_origins: ['*']"]
    end

    WEB --> AUTH & OPT & QA & DASH
    MCP -. "Static /?s= Link (No Live Call)" .-> FAQAPI
    AUTH --> SSO
    QA --> POL
    QA & DASH --> DB
    FAQAPI --> META
    FAQAPI -. "0 Broadcast Events" .-> REV
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Citizen as Citizen Browser (faqhub-web)
    participant Web as faqhub-web (Next.js BFF/SSR)
    participant API as faqhub-api (Laravel 13)
    participant SSO as sso-core (Time-Tunnel OAuth)
    participant DB as MySQL 8.4

    Citizen->>API: POST /api/auth/redirect
    API->>DB: cache()->put('oauth_state', random) (Global Key! No PKCE)
    API-->>Citizen: Redirect URL -> sso-core /oauth/authorize
    Citizen->>SSO: Approve Login
    SSO-->>API: GET /auth/callback?code=...&state=...
    API->>SSO: Exchange code -> /oauth/token & /api/user
    API->>DB: Create 1h Sanctum Token + Store Plaintext OAuth Tokens
    API-->>Web: 302 Redirect -> FRONTEND_URL#token=<plainTextToken> (Drives SEC-FHW-01)
    Web->>API: GET /api/auth/me (auth:sanctum -> Enforces Expiry)
    Web->>API: GET /api/questions/{slug} (OptionalAuthSanctum -> Ignores Expiry!)
    API-->>Web: Question + Unpublished Comments JSON
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `sec_fhw_01_root_cause_cross_check` | `AuthController::callback() (L138-166) redirects with raw Sanctum token in URL fragment (#token=), forcing faqhub-web AuthContext to copy it to localStorage['auth_token'] & POST unvalidated to /api/auth/session (SEC-FHW-01). Meanwhile, /api/auth/me enforces 1h expiry, sanctum.php configures 30d expiry, and OptionalAuthSanctum ignores expires_at completely.` |
| `faqhub_web_api_parity` | `8 CONCRETE MISMATCHES with faqhub-web/src/services/api.ts: (1) GET /users/{id} 404 dead route; (2) GET /questions/{id} vs {question:slug} + {data} wrapper; (3) vote() returns top-level {upvotes,downvotes,user_vote} while web reads response.data; (4) getTag(slug) misses .data unwrap; (5) getCategoryServer misses .data unwrap; (6) getCategoryQuestionsServer expects category key; (7) getAuthorQuestionsServer expects author key; (8) 1h token vs 30d cookie TTL desync.` |
| `ai_mcp_server_parity` | `ai-mcp-server lists faqhub-api as an atomic-lock peer, but search_metarang_docs (ai-mcp-server/src/tools/index.ts:281-295) makes 0 HTTP calls to faqhub-api and returns a broken static WordPress-style link (${faqhubUrl}/?s=...).` |
| `sql_and_query_security` | `Zero direct SQL injection (all raw SQL clauses are static literals). However: public email enumeration oracle in AuthorController::index (orWhere('email','like',...)), unescaped LIKE '%...%' full-table scans, unbounded per_page/limit DoS, raw $e->getMessage() disclosure in Author/Dashboard controllers, and heavy N+1 policy/vote queries.` |
| `rate_limiting_status` | `COMPLETELY REMOVED ON origin/main: ApiRateLimiter middleware and tests were deleted in commit d43115aa (PR #35); 0 throttle:* middleware or RateLimiter::for definitions exist on any route.` |
| `xss_sanitization_status` | `CRITICAL BYPASS: StoreQuestionRequest/UpdateQuestionRequest/StoreAnswerRequest sanitize inside validated(), but QuestionController::{store,update}, AnswerController::store, and CommentController::store read raw $request->content directly; HtmlSanitizer also has unwrapNode() child-skip, div#sanitizer-wrapper, and data:image/svg+xml bypasses.` |
| `reverb_and_prod_runtime` | `Zero ShouldBroadcast events exist, yet docker-compose.yml exposes reverb:8080 with allowed_origins:['*'] & weak fallback secrets, and overrides prod app command with 'php artisan serve' instead of PHP-FPM+Nginx; routes/web.php:9 exposes app()->version().` |
| `bale_working_group` | `repo:faqhub-api (team_chat_id: 5592462467, github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-FHA-01** | **CRITICAL** | `app/Http/Controllers/AuthController.php:33, 68-73, 105-110, 158-166; app/Models/User.php:55-72` | Global non-session-bound oauth_state cache key (OAuth Login CSRF + 2-user login race condition), non-constant-time check, missing PKCE (S256), raw bearer token in URL fragment #token= (root cause of faqhub-web SEC-FHW-01), plaintext OAuth tokens in DB, and access_token omitted from User::$hidden. |
| **SEC-FHA-02** | **CRITICAL** | `app/Http/Controllers/Api/{QuestionController:92,196; AnswerController:83; CommentController:62}; app/Services/HtmlSanitizer.php:202-207, 226-237, 247-249, 323-336` | Server-side XSS sanitization completely bypassed on Question store/update and Answer store because controllers read raw $request->content instead of $request->validated() (codified in QuestionSecurityTest.php:99 & AnswerSecurityTest.php:84); HtmlSanitizer also contains unwrapNode() child-skip, div#sanitizer-wrapper, and data:image/svg+xml bypasses. |
| **SEC-FHA-03** | **HIGH** | `bootstrap/app.php:19-25; routes/api.php:1-95 (commit d43115aa); app/Http/Controllers/Api/{AuthorController,TagController,CategoryController}.php` | Complete absence of API rate limiting on origin/main after ApiRateLimiter was deleted in commit d43115aa; combined with 5 MB content limits, unescaped LIKE '%...%' full-table scans, and unbounded per_page/limit parameters, enables trivial DoS. |
| **SEC-FHA-04** | **HIGH** | `app/Http/Middleware/OptionalAuthSanctum.php:26-52; app/Http/Controllers/AuthController.php:138-140; config/sanctum.php:55` | OptionalAuthSanctum never checks $accessToken->expires_at or config('sanctum.expiration'), allowing expired 1-hour Sanctum tokens to authenticate indefinitely on all auth.optional endpoints and view moderation-pending items, while conflicting with 30-day sanctum.php & faqhub-web cookie TTLs. |
| **SEC-FHA-05** | **HIGH** | `app/Http/Controllers/Api/QuestionController.php:24-26, 119-130, 172; app/Http/Controllers/Api/CategoryController.php:95-104; app/Services/ActivityService.php:33-37` | Unpublished content disclosure IDOR chain: QuestionController::show skips QuestionPolicy::view and eager-loads unpublished comments; CategoryController::questions omits ->published(); /api/dashboard/activity publicly exposes slugs of newly created unpublished items. |
| **SEC-FHA-06** | **HIGH** | `app/Policies/CommentPolicy.php:77-96; app/Http/Controllers/Api/QuestionController.php:414-437; app/Http/Controllers/Api/AuthorController.php:36-42, 114-120; app/Http/Controllers/Api/DashboardController.php:47,110,189,255,291` | Dead-code authorization bypass in CommentPolicy::publish allows any Level-2 user to publish own/higher-level comments; QuestionController::processTags bypasses admin-only TagPolicy::create; AuthorController::index exposes public email enumeration via orWhere('email','like',...) and leaks raw $e->getMessage(). |
| **SEC-FHA-07** | **MEDIUM** | `docker-compose.yml:33,47-48,81,112-144; config/reverb.php:85; routes/web.php:8-10; bootstrap/app.php:20; .github/workflows/metarang-core.yml:37; composer.json:3-7,20` | Production docker-compose runs 'php artisan serve' with weak fallback secrets and exposes unused Reverb (allowed_origins:['*']); routes/web.php:9 discloses Laravel version; global StartSession allocates sessions on stateless API calls; ai-spec-gate missing security-gate dependency; composer.json claims MIT (vs AGPL-3.0) and puts ybazli/faker in prod require; tracked build/junit.xml. |

**Governance & Zero-Override Posture:** Stage `stage6-backend` enforces strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline static-analysis suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **TEST-FHA-01 (HIGH)** — `tests/Feature/Question/QuestionSecurityTest.php:99-110; tests/Feature/Answer/AnswerSecurityTest.php:84; build/junit.xml`: Security tests actively assert unstripped <script> tag persistence on store(); ApiRateLimiterTest was deleted in d43115aa; OptionalAuthSanctumTest lacks expired-token rejection coverage; CommentPolicyTest misses dead-code bypass; local XAMPP build/junit.xml is tracked in git.
- **PERF-FHA-01 (HIGH)** — `app/Http/Resources/{QuestionResource:58-101, AnswerResource:34}; app/Http/Controllers/Api/QuestionController.php:125-172; app/Http/Middleware/OptionalAuthSanctum.php:51; bootstrap/app.php:20; docker-compose.yml:81`: Severe N+1 policy and vote queries (2-6 extra SQL queries per row), synchronous last_used_at DB write on every auth.optional GET, global StartSession allocation on stateless API traffic, and single-process 'php artisan serve' in production compose.
- **DEBT-FHA-01 (MEDIUM)** — `faqhub-api <-> faqhub-web / ai-mcp-server; README.md; .env.example; GEMINI.md (missing); AGENTS.md (missing)`: 8 concrete API contract mismatches with faqhub-web, zero OpenAPI 3.1 contract in shared-contracts, zero live calls from ai-mcp-server, missing OAuth/FTP/Reverb vars in .env.example (FQHUB_FRONTEND_URL vs FRONTEND_APP_URL split), and severely stale README describing Laravel 12 + Vue 3 + MIT.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-FHA-01-OAUTH-PKCE-STATE-AND-BFF-SESSION-EXCHANGE` | `WORLD-OF-METARANG/faqhub-api + faqhub-web` | Bind OAuth state + PKCE (S256) to session/short-TTL nonce with hash_equals; replace #token= fragment redirect with one-time auth code exchanged server-to-server by faqhub-web BFF; enforce expires_at & sanctum.expiration in OptionalAuthSanctum; align token TTL; encrypt OAuth tokens at rest and add access_token to User::$hidden. | `php artisan test tests/Feature/Auth tests/Unit/Middleware/OptionalAuthSanctumTest.php` |
| **P0** | `MR-FHA-02-SERVER-XSS-SANITIZATION-AND-HTML-PURIFIER` | `WORLD-OF-METARANG/faqhub-api` | Switch QuestionController::{store,update}, AnswerController::store, and CommentController::store to $request->validated(); replace custom HtmlSanitizer with HTML Purifier (fixing unwrapNode() child-skip, div#sanitizer-wrapper, data:image/svg+xml); reduce max content size; flip QuestionSecurityTest & AnswerSecurityTest to assert strict XSS stripping. | `php artisan test tests/Unit/Services/HtmlSanitizerTest.php tests/Feature/Question tests/Feature/Answer` |
| **P0** | `MR-FHA-03-RATE-LIMITING-RBAC-IDOR-AND-QUERY-HARDENING` | `WORLD-OF-METARANG/faqhub-api` | Restore named Laravel RateLimiter tiers (api, auth, search, write, upload); enforce QuestionPolicy::view in show(), ->visible($user) on comments, and ->published() in CategoryController::questions & ActivityService; fix CommentPolicy::publish dead code & processTags admin guard; remove email from AuthorController search, escape LIKE wildcards, bound per_page/limit, and hide raw $e->getMessage(). | `php artisan test tests/Feature tests/Unit/Policies` |
| **P1** | `MR-FHA-04-PROD-FPM-NGINX-N1-PERF-AND-REVERB-CLEANUP` | `WORLD-OF-METARANG/faqhub-api` | Switch docker-compose.yml from php artisan serve to PHP-FPM + Nginx; remove weak default secrets; disable/restrict unused Reverb; remove global StartSession from stateless /api/*; remove routes/web.php app()->version() catch-all; batch-preload policy quotas & is_solved/user_vote to eliminate N+1 queries. | `docker compose config && php artisan test` |
| **P2** | `MR-FHA-05-CONTRACT-PARITY-OPENAPI-MCP-AND-CI-SYNC` | `WORLD-OF-METARANG/faqhub-api + faqhub-web + ai-mcp-server + shared-contracts` | Resolve all 8 faqhub-web API contract mismatches; publish OpenAPI 3.1 contract in shared-contracts; wire ai-mcp-server search_metarang_docs to faqhub-api /api/questions/search; fix metarang-core.yml:37 (needs: [governance, security-gate]), composer.json AGPL-3.0 metadata & ybazli/faker, .env.example, and remove tracked build/junit.xml. | `vendor/bin/pint --test && composer test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/faqhub-api`** (`REPO-023` با مجوز `GNU AGPL-3.0-only`) **بک‌اند API سامانه پرسش‌وپاسخ و پایگاه دانش متارنگ (`انجمن حم` / `api.faqhub.ir`)** بر پایه **PHP 8.4**، **Laravel 13**، **Laravel Sanctum 4.3**، Spatie Activitylog 5 و سیستم نظارت ۱۳ سطحی شهروندی متارنگ است که به `faqhub-web` سرویس می‌دهد. در **۳۶۵** فایل ثبت‌شده (`۱۳٬۴۷۵` خط کد غیرآزمونی در `۱۴۱` ماژول، **۳۷۳** نماد و **۹۷** فایل آزمون با `۸۹۷` متد تست و `۹۲۳` سناریوی آزمون)، اگرچه تزریق مستقیم SQL وجود ندارد و `/api/auth/me` به درستی با `auth:sanctum` محافظت شده است، اما یافته‌های بحرانی زیر کشف شدند: (۱) ذخیره کلید سراسری و غیرمقید به نشست `oauth_state` (آسیب‌پذیری OAuth Login CSRF و تداخل ورود همزمان)، نبود PKCE (`S256`) و ارسال توکن در فرگمنت `#token=` که ریشه مستقیم آسیب‌پذیری `SEC-FHW-01` در `faqhub-web` است؛ (۲) دور زده شدن کامل پاکسازی XSS سمت سرور در ایجاد/ویرایش پرسش و ایجاد پاسخ به‌دلیل خواندن `$request->content` به‌جای `$request->validated()` به همراه حفره `unwrapNode()` در `HtmlSanitizer`؛ (۳) حذف کامل محدودکننده نرخ API روی `origin/main` در کامیت `d43115aa`؛ (۴) بی‌توجهی `OptionalAuthSanctum` به انقضای توکن (`expires_at`)؛ (۵) زنجیره افشای محتوای منتشرنشده (IDOR)، کد مرده در `CommentPolicy::publish` و افشای ایمیل در جستجوی نویسندگان؛ (۶) اجرای `php artisan serve` در `docker-compose.yml` تولیدی؛ و (۷) ۸ عدم تطابق قراردادی با `faqhub-web` و صفر فراخوانی زنده از `ai-mcp-server`.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-023` · `WORLD-OF-METARANG/faqhub-api` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `backend-distributed` (معماری بک‌اند و سیستم‌های توزیع‌شده) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Backend-Go-Laravel` (`laravel13-php84-qa-knowledge-api`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-3-Experience-Edge` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`89%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `d897e832ee15686ece2f82cecc74155de9f4f557` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **365** فایل (`13,475` خط کد عملیاتی، `897` آزمون خودکار، `373` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:faqhub-api (team_chat_id: 5592462467, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `faqhub-web`, `sso-core`, `ai-mcp-server`, `shared-contracts`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای HTTP/gRPC، لایه‌های احراز هویت/پایگاه‌داده و ورک‌فلوهای مخزن `faqhub-api` روی کامیت `d897e832ee15` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/faqhub-api.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها، تعامل با `shared-contracts` و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-FHA-01 (CRITICAL)** — `app/Http/Controllers/AuthController.php:33, 68-73, 105-110, 158-166; app/Models/User.php:55-72`: Global non-session-bound oauth_state cache key (OAuth Login CSRF + 2-user login race condition), non-constant-time check, missing PKCE (S256), raw bearer token in URL fragment #token= (root cause of faqhub-web SEC-FHW-01), plaintext OAuth tokens in DB, and access_token omitted from User::$hidden.
2. **SEC-FHA-02 (CRITICAL)** — `app/Http/Controllers/Api/{QuestionController:92,196; AnswerController:83; CommentController:62}; app/Services/HtmlSanitizer.php:202-207, 226-237, 247-249, 323-336`: Server-side XSS sanitization completely bypassed on Question store/update and Answer store because controllers read raw $request->content instead of $request->validated() (codified in QuestionSecurityTest.php:99 & AnswerSecurityTest.php:84); HtmlSanitizer also contains unwrapNode() child-skip, div#sanitizer-wrapper, and data:image/svg+xml bypasses.
3. **SEC-FHA-03 (HIGH)** — `bootstrap/app.php:19-25; routes/api.php:1-95 (commit d43115aa); app/Http/Controllers/Api/{AuthorController,TagController,CategoryController}.php`: Complete absence of API rate limiting on origin/main after ApiRateLimiter was deleted in commit d43115aa; combined with 5 MB content limits, unescaped LIKE '%...%' full-table scans, and unbounded per_page/limit parameters, enables trivial DoS.
4. **SEC-FHA-04 (HIGH)** — `app/Http/Middleware/OptionalAuthSanctum.php:26-52; app/Http/Controllers/AuthController.php:138-140; config/sanctum.php:55`: OptionalAuthSanctum never checks $accessToken->expires_at or config('sanctum.expiration'), allowing expired 1-hour Sanctum tokens to authenticate indefinitely on all auth.optional endpoints and view moderation-pending items, while conflicting with 30-day sanctum.php & faqhub-web cookie TTLs.
5. **SEC-FHA-05 (HIGH)** — `app/Http/Controllers/Api/QuestionController.php:24-26, 119-130, 172; app/Http/Controllers/Api/CategoryController.php:95-104; app/Services/ActivityService.php:33-37`: Unpublished content disclosure IDOR chain: QuestionController::show skips QuestionPolicy::view and eager-loads unpublished comments; CategoryController::questions omits ->published(); /api/dashboard/activity publicly exposes slugs of newly created unpublished items.
6. **SEC-FHA-06 (HIGH)** — `app/Policies/CommentPolicy.php:77-96; app/Http/Controllers/Api/QuestionController.php:414-437; app/Http/Controllers/Api/AuthorController.php:36-42, 114-120; app/Http/Controllers/Api/DashboardController.php:47,110,189,255,291`: Dead-code authorization bypass in CommentPolicy::publish allows any Level-2 user to publish own/higher-level comments; QuestionController::processTags bypasses admin-only TagPolicy::create; AuthorController::index exposes public email enumeration via orWhere('email','like',...) and leaks raw $e->getMessage().
7. **SEC-FHA-07 (MEDIUM)** — `docker-compose.yml:33,47-48,81,112-144; config/reverb.php:85; routes/web.php:8-10; bootstrap/app.php:20; .github/workflows/metarang-core.yml:37; composer.json:3-7,20`: Production docker-compose runs 'php artisan serve' with weak fallback secrets and exposes unused Reverb (allowed_origins:['*']); routes/web.php:9 discloses Laravel version; global StartSession allocates sessions on stateless API calls; ai-spec-gate missing security-gate dependency; composer.json claims MIT (vs AGPL-3.0) and puts ybazli/faker in prod require; tracked build/junit.xml.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۹۷ فایل آزمون (۸۸ کلاس تست، ۸۹۷ متد و ۹۲۳ سناریو با ۱۶٬۶۰۸ خط کد آزمون)؛ نیازمند PHP 8.4 برای اجرا؛ تست‌های QuestionSecurityTest:99 و AnswerSecurityTest:84 عملاً ذخیره تگ script بدون پاکسازی را تایید می‌کنند و ApiRateLimiterTest در کامیت d43115aa حذف شده است.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-contracts`، `security-http3-api` و کلاینت‌های همتا به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-FHA-01-OAUTH-PKCE-STATE-AND-BFF-SESSION-EXCHANGE` | `MR-ALN-13-KNOWLEDGE` | Bind OAuth state + PKCE (S256) to session/short-TTL nonce with hash_equals; replace #token= fragment redirect with one-time auth code exchanged server-to-server by faqhub-web BFF; enforce expires_at & sanctum.expiration in OptionalAuthSanctum; align token TTL; encrypt OAuth tokens at rest and add access_token to User::$hidden. | `php artisan test tests/Feature/Auth tests/Unit/Middleware/OptionalAuthSanctumTest.php` |
| **P0** | `MR-FHA-02-SERVER-XSS-SANITIZATION-AND-HTML-PURIFIER` | `MR-ALN-13-KNOWLEDGE` | Switch QuestionController::{store,update}, AnswerController::store, and CommentController::store to $request->validated(); replace custom HtmlSanitizer with HTML Purifier (fixing unwrapNode() child-skip, div#sanitizer-wrapper, data:image/svg+xml); reduce max content size; flip QuestionSecurityTest & AnswerSecurityTest to assert strict XSS stripping. | `php artisan test tests/Unit/Services/HtmlSanitizerTest.php tests/Feature/Question tests/Feature/Answer` |
| **P0** | `MR-FHA-03-RATE-LIMITING-RBAC-IDOR-AND-QUERY-HARDENING` | `MR-ALN-13-KNOWLEDGE` | Restore named Laravel RateLimiter tiers (api, auth, search, write, upload); enforce QuestionPolicy::view in show(), ->visible($user) on comments, and ->published() in CategoryController::questions & ActivityService; fix CommentPolicy::publish dead code & processTags admin guard; remove email from AuthorController search, escape LIKE wildcards, bound per_page/limit, and hide raw $e->getMessage(). | `php artisan test tests/Feature tests/Unit/Policies` |
| **P1** | `MR-FHA-04-PROD-FPM-NGINX-N1-PERF-AND-REVERB-CLEANUP` | `MR-ALN-13-KNOWLEDGE` | Switch docker-compose.yml from php artisan serve to PHP-FPM + Nginx; remove weak default secrets; disable/restrict unused Reverb; remove global StartSession from stateless /api/*; remove routes/web.php app()->version() catch-all; batch-preload policy quotas & is_solved/user_vote to eliminate N+1 queries. | `docker compose config && php artisan test` |
| **P2** | `MR-FHA-05-CONTRACT-PARITY-OPENAPI-MCP-AND-CI-SYNC` | `MR-ALN-13-KNOWLEDGE` | Resolve all 8 faqhub-web API contract mismatches; publish OpenAPI 3.1 contract in shared-contracts; wire ai-mcp-server search_metarang_docs to faqhub-api /api/questions/search; fix metarang-core.yml:37 (needs: [governance, security-gate]), composer.json AGPL-3.0 metadata & ybazli/faker, .env.example, and remove tracked build/junit.xml. | `vendor/bin/pint --test && composer test` |

</div>
