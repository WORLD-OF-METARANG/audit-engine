# WORLD-OF-METARANG / `admin-panel` (`REPO-021`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5b-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `3392406d7161df69d310f8b34976adf549310580` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/admin-panel` (`REPO-021`, `AGPL-3.0-only`) is the centralized **Metarang Operations & Microservices Administration Portal** pairing a **Laravel 13 / PHP 8.4** JSON API (`52` API controllers, `83` Eloquent models, `33` domain services, `100` migrations, `17` Spatie RBAC roles, Spatie Activitylog, SQLite-backed game translation studio, and HMAC/secret content-invalidation webhooks documented in `docs/content-webhooks.openapi.json`) with a **Vue 3.5.44 / Vite 8.3.5 / PrimeVue 4 / Tailwind CSS 4** RTL Persian SPA (`52` Vue pages, `53` reusable components, Dark-Mode default via `themeStore.js`). Across **881** tracked files (`67,755` non-test LOC, `44,786` PHPUnit test LOC covering `1,865` test cases, **513** indexed PHP/JS/TS/Vue/workflow symbols), it maintains an exceptional **98%** backend coverage gate while exhibiting specific SPA token storage, CSP, container runtime (`php artisan serve`), and cross-repo alignment debt.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-021` · `WORLD-OF-METARANG/admin-panel` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`laravel13-vue3-spa-docker`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-2-Core-Domain` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`91%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `3392406d7161df69d310f8b34976adf549310580` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **881** tracked files (`0` `.pyc` binaries) · **67,755** non-test code LOC (**112,541** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **148** test file(s) (`44,786` LOC, **1,865** test cases) · 63 Feature + 45 Unit PHPUnit test files (1,865 test cases, 44,786 test LOC, 98% CI coverage gate on app/); Vite 8 frontend build passes in 4.12s (0 frontend Vitest/Playwright specs) | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **513** indexed symbols across **631** non-test source/workflow modules | `code-graph/snapshots/repos/admin-panel.symbols.json` |
| **Atomic-Lock Peers** | `core-microservices`, `web-nextjs`, `app-reactjs`, `sso-core`, `shared-contracts`, `i18n-engine`, `ui-ux`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:admin-panel (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`3392406d7161`) was indexed directly (`631` non-test modules, `513` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `vite.config.js` | 141 | `js` | *(default / entrypoint)* |
| `bootstrap/app.php` | 51 | `php` | *(default / entrypoint)* |
| `routes/api.php` | 455 | `php` | *(default / entrypoint)* |
| `routes/web.php` | 24 | `php` | *(default / entrypoint)* |
| `app/Http/Middleware/EnsureAdminSanctumAuth.php` | 28 | `php` | `EnsureAdminSanctumAuth` |
| `app/Http/Middleware/SecurityHeaders.php` | 29 | `php` | `SecurityHeaders` |
| `app/Http/Middleware/CaptureContentChanges.php` | 51 | `php` | `CaptureContentChanges` |
| `resources/views/app.blade.php` | 27 | `php` | *(default / entrypoint)* |
| `resources/js/app.js` | 38 | `js` | *(default / entrypoint)* |
| `resources/js/router/index.js` | 658 | `js` | *(default / entrypoint)* |
| `resources/js/router/menuConfig.js` | 119 | `js` | `requiredRolesForPath` |
| `resources/js/utils/api.ts` | 288 | `ts` | `ApiResponse`, `getSanctumStatefulHeaders`, `authApi`, `ensureAdminTabSession` |
| `resources/js/store/authStore.js` | 137 | `js` | `useAuthStore` |
| `resources/js/store/themeStore.js` | 30 | `js` | `useThemeStore` |
| `resources/js/pages/videos/Listing.vue` | 1153 | `vue` | `Listing` |
| `resources/js/pages/levels/Gift.vue` | 989 | `vue` | `Gift` |
| `resources/js/components/ui/FileUploadModal.vue` | 966 | `vue` | `FileUploadModal` |
| `resources/js/pages/levels/GeneralInfo.vue` | 936 | `vue` | `GeneralInfo` |
| `resources/js/pages/activity-logs/Listing.vue` | 844 | `vue` | `Listing` |
| `resources/js/pages/levels/Gem.vue` | 817 | `vue` | `Gem` |
| `resources/js/pages/calendar/Listing.vue` | 795 | `vue` | `Listing` |
| `resources/js/pages/levels/Listing.vue` | 787 | `vue` | `Listing` |
| `app/Services/Translations/TranslationService.php` | 772 | `php` | `TranslationService` |
| `resources/js/components/Sidebar.vue` | 771 | `vue` | `Sidebar` |
| `resources/js/pages/videos/SubCategories.vue` | 709 | `vue` | `SubCategories` |
| `resources/js/pages/maps/MapsListing.vue` | 691 | `vue` | `MapsListing` |
| `resources/js/pages/translations/TranslationsIndex.vue` | 669 | `vue` | `TranslationsIndex` |
| `resources/js/pages/profile/Profile.vue` | 631 | `vue` | `Profile` |
| `resources/js/pages/support/SupportTickets.vue` | 605 | `vue` | `SupportTickets` |
| `resources/js/pages/videos/Categories.vue` | 604 | `vue` | `Categories` |
| `resources/js/pages/variables/SystemVariables.vue` | 580 | `vue` | `SystemVariables` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph AdminBrowser["Admin Operator Browser (Vue 3.5 / Vite 8 SPA)"]
        UI["52 Vue Pages + 53 UI Components\nPrimeVue 4 · Tailwind 4 · CKEditor 5 · Dark Default"]
        STORE["Pinia-Lite Stores (authStore, themeStore, phoneVerification)"]
        AXIOS["Central API Client (resources/js/utils/api.ts)\nSanctum XSRF + Bearer Token + Tab Claim"]
    end

    subgraph LaravelAPI["Laravel 13 / PHP 8.4 API Layer (52 Controllers · 33 Services)"]
        MW["Middleware Stack\nSecurityHeaders · EnsureAdminSanctumAuth · CaptureContentChanges"]
        RBAC["Spatie Permission (17 Granular Roles) + Activitylog"]
        SVC["Domain Services (Citizens, Lands, Levels, Dynasty, Sitemaps, Translations)"]
    end

    subgraph DataAndPeers["Persistence & Ecosystem Integration"]
        MYSQL[("MySQL 8 (metarang-mysql)\n100 Migrations · 83 Models")]
        SQLITE[("SQLite Translation Studio\nlocale -> modal -> tab -> field")]
        REDIS[("Redis Cache / Queue / Sessions")]
        WH["Content Webhook Dispatcher\nPOST /api/webhooks/cache-revalidate -> web-nextjs"]
    end

    UI --> STORE --> AXIOS --> MW --> RBAC --> SVC
    SVC --> MYSQL
    SVC --> SQLITE
    SVC --> REDIS
    MW --> WH
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Operator as Admin Operator (Vue 3 SPA)
    participant Router as Vue Router + menuConfig Guard
    participant API as Laravel 13 API (routes/api.php)
    participant MW as EnsureAdminSanctumAuth + Spatie RBAC
    participant Webhook as CaptureContentChanges -> Queue
    participant Next as web-nextjs Cache Revalidator

    Operator->>API: GET /sanctum/csrf-cookie & POST /api/login
    API-->>Operator: Session Cookie + admin_token + role/permission claims
    Operator->>Router: Navigate to /levels or /translations
    Router->>API: PUT /api/levels/{id} (X-XSRF-TOKEN + Bearer + X-Admin-Tab-Id)
    API->>MW: Verify Sanctum auth, phone verification & role:level-management|super-admin
    MW->>API: Execute Service Transaction + Spatie Activitylog
    API->>Webhook: Record entity change batch (content-webhooks.openapi.json)
    Webhook->>Next: POST /api/webhooks/cache-revalidate (x-webhook-secret)
    API-->>Operator: { success: true, data: Resource, message: "..." }
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `backend_api_surface` | `52 Api controllers, 83 Eloquent models, 33 domain services, 100 migrations; routes/api.php (455 LOC) enforces auth:sanctum + EnsureAdminSanctumAuth + CaptureContentChanges + 17 granular Spatie role:* groups` |
| `vue_spa_surface` | `52 Vue 3 pages + 53 components; Vite 8.3.5 build passes in 4.12s (ckeditor chunk 1,009 kB, legacy jquery/select2 chunk 161 kB); pinia aliased to resources/js/utils/pinia-lite.js in vite.config.js:107-109` |
| `webhook_openapi_contract` | `docs/content-webhooks.openapi.json (OpenAPI 3.0.3 POST /api/webhooks/cache-revalidate via x-webhook-secret) synchronized with shared-contracts/openapi/admin-panel/content-webhooks.openapi.json and web-nextjs cache invalidation` |
| `rbac_and_xss_controls` | `DOMPurify 3.4.17 sanitizes the sole v-html sink in DynastyMessages.vue:141 via resources/js/utils/sanitize.js; menuConfig.js:34 omits super-admin on admins item while routes/api.php:296 allows access-management|super-admin` |
| `security_headers_csp` | `app/Http/Middleware/SecurityHeaders.php:21-26 sets HSTS, X-Frame-Options: SAMEORIGIN, X-Content-Type-Options: nosniff, Referrer-Policy: same-origin, Permissions-Policy — omits Content-Security-Policy` |
| `i18n_and_theme` | `Compliant with MetaRang Dark-Mode default (themeStore.js:8 defaults to 'dark' via data-theme); hardcoded dir='rtl' in app.blade.php:2; SQLite translation studio manages game/client strings, but Admin SPA UI itself is Persian-only (0/7 i18n-engine integration)` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed; 0/7 i18n-engine imports)` |
| `production_container_runtime` | `docker/php/Dockerfile:177 launches single-threaded `php artisan serve --host=0.0.0.0 --port=8080 --no-reload` as root (no USER directive) and relies on regional mirror liara.ir during Composer/npm image builds` |
| `bale_working_group` | `repo:admin-panel (github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-AP-01** | **HIGH** | `resources/js/utils/api.ts:45-47, 123; resources/js/store/authStore.js:46-48; resources/js/router/index.js:541-563` | Stores privileged admin bearer token (`admin_token`) in `localStorage` (`57` references across the SPA) and injects `Authorization: Bearer` alongside Sanctum cookies/XSRF headers; any XSS or compromised third-party dependency (e.g. legacy jQuery/Select2 or CKEditor plugin) can exfiltrate `super-admin` tokens. |
| **SEC-AP-02** | **HIGH** | `app/Http/Middleware/SecurityHeaders.php:21-26` | Sets HSTS, `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy`, but emits **no `Content-Security-Policy` header** on the high-privilege administrative portal (`frame-ancestors 'none'`, `script-src`, `object-src 'none'`, `base-uri 'self'` all missing). |
| **SEC-AP-03** | **HIGH** | `docker/php/Dockerfile:76-177` | Production container executes Laravel's single-threaded development server (`php artisan serve --host=0.0.0.0 --port=8080 --no-reload`) as `root` (no `USER www-data`), causing head-of-line blocking under concurrent admin/webhook traffic and elevated container privilege. |
| **SEC-AP-04** | **MEDIUM** | `.env.example:91; resources/views/app.blade.php:18; composer.json:2,6` | `.env.example:91` commits a live self-hosted Sentry DSN (`https://<redacted-dsn>@sentry.irpsc.com/11`); `app.blade.php:18` calls `env('FRONT_END_URL')` directly (returns empty under `php artisan config:cache`); `composer.json:2,6` still declares placeholder `laravel/laravel` and `MIT` license despite repository `LICENSE` being `GNU AGPL-3.0-only`. |
| **SEC-AP-05** | **MEDIUM** | `.github/workflows/metarang-core.yml:37; resources/js/router/menuConfig.js:34,38` | `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; `menuConfig.js:34` omits `super-admin` from the `admins` menu roles (drifting from `routes/api.php:296`), and line 38 has a permission typo (`respond-to-citziens-safety-tickets`). |

**Governance & Zero-Override Posture:** Stage `stage5b-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-AP-01 (MEDIUM)** — `vite.config.js:51-53,107-120; package.json:29,32,38`: Bundles legacy `jquery@3.7.1` + `select2` (`161.39 kB` chunk) and `ckeditor5@47.6.2` (`1,009.20 kB` chunk, conflicting with the comment in `vite.config.js:117-120` warning that CKEditor 47.x rejects GPL licenseKey); aliases `pinia` to a custom `pinia-lite.js` wrapper despite `pinia@^3.0.4` being installed.
- **TEST-AP-01 (MEDIUM)** — `tests/ & package.json`: Outstanding PHPUnit coverage (`1,865` cases across `108` Feature/Unit test files, `98%` CI coverage gate), but `0` automated frontend Vitest/Playwright tests and no `lint`/`typecheck` npm scripts for the 105-component Vue 3 SPA.
- **I18N-AP-01 (LOW)** — `resources/views/app.blade.php:2 & resources/js/`: Admin SPA UI is monolingual Persian-only (`0/7` `i18n-engine` integration, `0` `@world-of-metarang/shared-sdk` imports), limiting international open-source maintainers from operating the portal in English or other official locales.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AP-01-COOKIE-ONLY-AUTH-AND-CSP` | `WORLD-OF-METARANG/admin-panel` | Eliminate `localStorage['admin_token']` in `resources/js/utils/api.ts` and `authStore.js` in favor of strict HttpOnly Sanctum SPA session cookies + CSRF; add strict `Content-Security-Policy` (nonce `script-src`, `frame-ancestors 'none'`, `object-src 'none'`) in `SecurityHeaders.php`. | `composer test && npm run build` |
| **P0** | `MR-AP-02-PRODUCTION-PHP-FPM-NONROOT` | `WORLD-OF-METARANG/admin-panel` | Replace `php artisan serve` in `docker/php/Dockerfile:177` with PHP-FPM + Nginx (or FrankenPHP/Octane) running under non-root `USER www-data`; replace `env('FRONT_END_URL')` in `app.blade.php:18` with `config('app.frontend_url')`; redact `.env.example:91` Sentry DSN and sync `composer.json` license to `AGPL-3.0-only`. | `docker build -f docker/php/Dockerfile . && composer test:coverage` |
| **P1** | `MR-AP-03-FRONTEND-TESTS-CI-QUEUE-AND-RBAC-SYNC` | `WORLD-OF-METARANG/admin-panel` | Add Vitest + ESLint (`npm run lint`, `npm run typecheck`, `npm test`) for `resources/js/`; fix `menuConfig.js:34,38` (`super-admin` inclusion & permission typo); update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npm run build && composer test` |
| **P2** | `MR-AP-04-DROP-JQUERY-AND-7LANG-ADMIN-UI` | `WORLD-OF-METARANG/admin-panel + i18n-engine + ui-ux` | Remove legacy `jquery`/`select2` (`161 kB`) in favor of PrimeVue 4, resolve `ckeditor5` 46.x/47.x license alignment, and wire `i18n-engine` 7-locale switching into the Admin SPA shell. | `npm run build && composer test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/admin-panel`** (`REPO-021` با مجوز `GNU AGPL-3.0-only`) **پرتال مرکزی مدیریت عملیات و میکروسرویس‌های متارنگ** است که یک API مبتنی بر **Laravel 13 / PHP 8.4** (`۵۲` کنترلر API، `۸۳` مدل Eloquent، `۳۳` سرویس دامنه، `۱۰۰` مایگریشن، `۱۷` نقش Spatie RBAC، ثبت وقایع Spatie Activitylog، استودیوی ترجمه مبتنی بر SQLite و وب‌هوک‌های بازسازی کش مستندشده در `docs/content-webhooks.openapi.json`) را با یک SPA راست‌به‌چپ فارسی بر پایه **Vue 3.5.44 / Vite 8.3.5 / PrimeVue 4 / Tailwind CSS 4** (`۵۲` صفحه Vue، `۵۳` کامپوننت، پیش‌فرض حالت تاریک در `themeStore.js`) ترکیب می‌کند. این مخزن در **۸۸۱** فایل ثبت‌شده (`۶۷٬۷۵۵` خط کد عملیاتی، `۴۴٬۷۸۶` خط کد تست PHPUnit شامل `۱٬۸۶۵` سناریوی آزمون، **۵۱۳** نماد نمایه‌سازی‌شده) از پوشش تست بک‌اند کم‌نظیر ۹۸٪ برخوردار است و بدهی‌های مشخصی در ذخیره توکن SPA، هدر CSP، سرور کانتینری تولید و هم‌ترازی بین‌مخزنی دارد.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-021` · `WORLD-OF-METARANG/admin-panel` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`laravel13-vue3-spa-docker`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-2-Core-Domain` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`91%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `3392406d7161df69d310f8b34976adf549310580` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **881** فایل (`67,755` خط کد عملیاتی، `1,865` آزمون خودکار، `513` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:admin-panel (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `core-microservices`, `web-nextjs`, `app-reactjs`, `sso-core`, `shared-contracts`, `i18n-engine`, `ui-ux`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای وب/API، استورها، لایه‌های امنیتی و ورک‌فلوهای مخزن `admin-panel` روی کامیت `3392406d7161` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/admin-panel.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-AP-01 (HIGH)** — `resources/js/utils/api.ts:45-47, 123; resources/js/store/authStore.js:46-48; resources/js/router/index.js:541-563`: Stores privileged admin bearer token (`admin_token`) in `localStorage` (`57` references across the SPA) and injects `Authorization: Bearer` alongside Sanctum cookies/XSRF headers; any XSS or compromised third-party dependency (e.g. legacy jQuery/Select2 or CKEditor plugin) can exfiltrate `super-admin` tokens.
2. **SEC-AP-02 (HIGH)** — `app/Http/Middleware/SecurityHeaders.php:21-26`: Sets HSTS, `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy`, but emits **no `Content-Security-Policy` header** on the high-privilege administrative portal (`frame-ancestors 'none'`, `script-src`, `object-src 'none'`, `base-uri 'self'` all missing).
3. **SEC-AP-03 (HIGH)** — `docker/php/Dockerfile:76-177`: Production container executes Laravel's single-threaded development server (`php artisan serve --host=0.0.0.0 --port=8080 --no-reload`) as `root` (no `USER www-data`), causing head-of-line blocking under concurrent admin/webhook traffic and elevated container privilege.
4. **SEC-AP-04 (MEDIUM)** — `.env.example:91; resources/views/app.blade.php:18; composer.json:2,6`: `.env.example:91` commits a live self-hosted Sentry DSN (`https://<redacted-dsn>@sentry.irpsc.com/11`); `app.blade.php:18` calls `env('FRONT_END_URL')` directly (returns empty under `php artisan config:cache`); `composer.json:2,6` still declares placeholder `laravel/laravel` and `MIT` license despite repository `LICENSE` being `GNU AGPL-3.0-only`.
5. **SEC-AP-05 (MEDIUM)** — `.github/workflows/metarang-core.yml:37; resources/js/router/menuConfig.js:34,38`: `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; `menuConfig.js:34` omits `super-admin` from the `admins` menu roles (drifting from `routes/api.php:296`), and line 38 has a permission typo (`respond-to-citziens-safety-tickets`).

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۶۳ فایل تست Feature و ۴۵ فایل تست Unit در PHPUnit (۱٬۸۶۵ سناریوی آزمون، ۴۴٬۷۸۶ خط کد تست با آستانه ۹۸٪ پوشش روی app/)؛ بیلد Vite 8 فرانت‌اند در ۴.۱۲ ثانیه بدون خطا انجام شد (۰ تست واحد/E2E فرانت‌اند).
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AP-01-COOKIE-ONLY-AUTH-AND-CSP` | `MR-ALN-08-ADMIN` | Eliminate `localStorage['admin_token']` in `resources/js/utils/api.ts` and `authStore.js` in favor of strict HttpOnly Sanctum SPA session cookies + CSRF; add strict `Content-Security-Policy` (nonce `script-src`, `frame-ancestors 'none'`, `object-src 'none'`) in `SecurityHeaders.php`. | `composer test && npm run build` |
| **P0** | `MR-AP-02-PRODUCTION-PHP-FPM-NONROOT` | `MR-ALN-08-ADMIN` | Replace `php artisan serve` in `docker/php/Dockerfile:177` with PHP-FPM + Nginx (or FrankenPHP/Octane) running under non-root `USER www-data`; replace `env('FRONT_END_URL')` in `app.blade.php:18` with `config('app.frontend_url')`; redact `.env.example:91` Sentry DSN and sync `composer.json` license to `AGPL-3.0-only`. | `docker build -f docker/php/Dockerfile . && composer test:coverage` |
| **P1** | `MR-AP-03-FRONTEND-TESTS-CI-QUEUE-AND-RBAC-SYNC` | `MR-ALN-08-ADMIN` | Add Vitest + ESLint (`npm run lint`, `npm run typecheck`, `npm test`) for `resources/js/`; fix `menuConfig.js:34,38` (`super-admin` inclusion & permission typo); update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npm run build && composer test` |
| **P2** | `MR-AP-04-DROP-JQUERY-AND-7LANG-ADMIN-UI` | `MR-ALN-08-ADMIN` | Remove legacy `jquery`/`select2` (`161 kB`) in favor of PrimeVue 4, resolve `ckeditor5` 46.x/47.x license alignment, and wire `i18n-engine` 7-locale switching into the Admin SPA shell. | `npm run build && composer test` |

</div>
