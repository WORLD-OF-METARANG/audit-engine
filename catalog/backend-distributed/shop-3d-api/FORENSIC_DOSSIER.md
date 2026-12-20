# WORLD-OF-METARANG / `shop-3d-api` (`REPO-022`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage6-backend` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `8e83d14a7d6f2c019af4a55c3e550b5ac6caeab1` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/shop-3d-api` (`REPO-022`, `AGPL-3.0-only`) is the **MetaRang 3D Digital Asset Marketplace Backend** (`model3d.ir` / 3D RGB) built on **Laravel 13.46**, **PHP 8.4-FPM + Nginx**, **Laravel Sanctum 4.3**, **Pion Chunk Upload**, and **Parsian IPG SOAP** serving `shop-3d-web` and 3D world asset clients across **69 OpenAPI 3.1.0 paths / 91 operations**. Across **330** tracked files (`15,791` non-test LOC across `234` modules, **653** indexed symbols, **49** test files / `290` test cases / `6,922` test LOC), `routes/api.php` achieves 100% path alignment with local `openapi.yaml` and `shop-3d-web`, **yet deep forensic inspection uncovered 4 CRITICAL production security flaws masked by mock-heavy '100% statement coverage'**: (1) zero-cost payment bypass in `CheckoutService::verify()` writing untrusted query param `status=0` on failed Parsian SOAP verification to mark orders paid; (2) zero-cost paid 3D download bypass in `ProductPolicy::download()` failing to check `orders.status = 0`; (3) unauthenticated arbitrary file upload on `POST /api/v1/submit-order` stored on the public webroot while Nginx executes `*.php` under `/storage/` (RCE / Stored XSS); and (4) IDOR in `UserAssetController::getProduct()` returning permanent non-expiring signed URLs for any paid 3D asset — alongside SSRF in `DownloadFileJob`, a hardcoded Parsian merchant ID fallback, zero database transactions or enforced rate limiting, `0` PSC/PSD wallet rails, and `shared-contracts/openapi/shop-3d-api/openapi.yaml` security-scheme drift.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-022` · `WORLD-OF-METARANG/shop-3d-api` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `backend-distributed` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Backend-Go-Laravel` (`laravel13-php84-3d-marketplace-api`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-2-Core-Domain` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`89%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `8e83d14a7d6f2c019af4a55c3e550b5ac6caeab1` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **330** tracked files (`0` `.pyc` binaries) · **15,791** non-test code LOC (**22,713** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **49** test file(s) (`6,922` LOC, **290** test cases) · 49 PHPUnit test files (290 test cases, 6,922 test LOC); committed coverage.xml claims 100% statement coverage (2935/2935) via mock-heavy tests that missed 4 CRITICAL payment/download/RCE/IDOR bypasses; vendor/ not installed in read-only host sandbox (PHP 8.3.6 vs Dockerfile 8.4) | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **653** indexed symbols across **234** non-test source/workflow modules | `code-graph/snapshots/repos/shop-3d-api.symbols.json` |
| **Atomic-Lock Peers** | `shop-3d-web`, `sso-core`, `shared-contracts`, `world-3d-client`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:shop-3d-api (team_chat_id: 5336516852, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`8e83d14a7d6f`) was indexed directly (`234` non-test modules, `653` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `openapi.yaml` | 1822 | `yaml` | *(entrypoint / config)* |
| `config/excel.php` | 365 | `php` | *(entrypoint / config)* |
| `app/Models/Product.php` | 329 | `php` | `Product`, `setDelevileryTimeAttribute`, `setSlugAttribute`, `getIsFreeAttribute`, `getUrlAttribute`, `toSitemapTag` |
| `app/Services/CheckoutService.php` | 278 | `php` | `CheckoutService`, `state`, `accountRedirect`, `initiatePayment`, `verify`, `initiateOrderRepayment` |
| `app/Services/AdminProductService.php` | 268 | `php` | `AdminProductService`, `paginate`, `find`, `nextSku`, `formData`, `store` |
| `app/Http/Controllers/Api/V1/UserAssetController.php` | 255 | `php` | `UserAssetController`, `getCategories`, `getCategoryProducts`, `getProduct`, `search`, `getAvatars` |
| `lang/fa/validation.php` | 229 | `php` | *(entrypoint / config)* |
| `app/Imports/ProductImport.php` | 225 | `php` | `ProductImport`, `array`, `chunkSize` |
| `app/Services/ProductService.php` | 212 | `php` | `ProductService`, `list`, `latestProducts`, `findBySku`, `similarProducts`, `paginateForCategory` |
| `config/session.php` | 201 | `php` | *(entrypoint / config)* |
| `lang/en/validation.php` | 189 | `php` | *(entrypoint / config)* |
| `docker-compose.yml` | 174 | `yml` | *(entrypoint / config)* |
| `app/Http/Controllers/Api/V1/ProductController.php` | 168 | `php` | `ProductController`, `index`, `show`, `reviews`, `storeReview`, `updateReview` |
| `config/sentry.php` | 162 | `php` | *(entrypoint / config)* |
| `app/Models/Category.php` | 160 | `php` | `Category`, `getUrlAttribute`, `getBreadcrumbAttribute`, `toSitemapTag`, `parent`, `children` |
| `routes/api.php` | 160 | `php` | *(entrypoint / config)* |
| `app/Models/User.php` | 156 | `php` | `User`, `role`, `hasRole`, `orders`, `transactions`, `products` |
| `Dockerfile` | 153 | `(noext)` | *(entrypoint / config)* |
| `app/Services/CartService.php` | 151 | `php` | `CartService`, `items`, `snapshot`, `add`, `update`, `remove` |
| `config/database.php` | 151 | `php` | *(entrypoint / config)* |
| `app/Http/Controllers/FileUploadController.php` | 148 | `php` | `FileUploadController`, `upload` |
| `config/websockets.php` | 145 | `php` | *(entrypoint / config)* |
| `app/Http/Controllers/Api/V1/AdminProductController.php` | 144 | `php` | `AdminProductController`, `index`, `formData`, `store`, `show`, `update` |
| `config/app.php` | 144 | `php` | *(entrypoint / config)* |
| `app/Rules/SecureFile.php` | 136 | `php` | `SecureFile`, `validate` |
| `config/logging.php` | 131 | `php` | *(entrypoint / config)* |
| `app/Services/TicketService.php` | 126 | `php` | `TicketService`, `paginateForUser`, `store`, `show`, `update`, `delete` |
| `config/mail.php` | 126 | `php` | *(entrypoint / config)* |
| `config/cache.php` | 124 | `php` | *(entrypoint / config)* |
| `app/Http/Controllers/Auth/LoginController.php` | 120 | `php` | `LoginController`, `redirect`, `callback`, `logout` |
| `config/auth.php` | 117 | `php` | *(entrypoint / config)* |
| `app/Services/ReviewService.php` | 116 | `php` | `ReviewService`, `forProduct`, `store`, `storeReply`, `update`, `updateReply` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Consumers["Storefront & 3D World Clients"]
        WEB["shop-3d-web (Next.js 16)
72 API Calls (4 Raw PUT+FormData)"]
        W3D["world-3d-client / External
/api/v1/user/assets/* · /build-package"]
    end

    subgraph ShopAPI["shop-3d-api (Laravel 13 · PHP 8.4 · REPO-022)"]
        ROUTES["routes/api.php (/api/v1)
69 Paths · 91 Operations (0 Throttle)"]
        CHK["CheckoutService (No DB::transaction)
Parsian IPG SOAP · 0 PSC/PSD Rail"]
        UPL["FileUploadController + SecureFile
SubmitOrderService + DownloadFileJob"]
        DL["File::getUrlAttribute()
Permanent Signed URLs (/download/{file})"]
    end

    subgraph Upstream["Auth, Storage & Gateway"]
        SSO["sso-core (OAuth + /api/user)"]
        MYSQL["MySQL 8.0 + Redis 7.4"]
        DISK["Local Disk + Public /storage
(Nginx *.php Exposed!)"]
        PARS["Parsian IPG (pec.shaparak.ir)"]
        SC["shared-contracts
openapi/shop-3d-api (36B Drift)"]
    end

    WEB --> ROUTES
    W3D --> ROUTES
    ROUTES --> CHK & UPL & DL
    ROUTES --> SSO
    CHK --> PARS
    CHK & UPL --> MYSQL
    UPL --> DISK
    SC -. "basicAuth vs assetBearerAuth" .-> ROUTES
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Buyer as Citizen Buyer (shop-3d-web)
    participant API as shop-3d-api (Laravel 13)
    participant DB as MySQL 8.0
    participant Parsian as Parsian IPG SOAP (pec.shaparak.ir)

    Buyer->>API: POST /api/v1/checkout/payment (auth:sanctum)
    API->>DB: Create Order (status=-1) + Transaction (No TX Lock)
    API->>Parsian: SalePaymentRequest (SOAP)
    Parsian-->>API: Payment Token
    API-->>Buyer: Redirect to Parsian Gateway
    Parsian->>API: POST /callback (unverified params) -> 302 FRONTEND_URL/verify
    Buyer->>API: GET /api/v1/checkout/verify?Token=...&status=...
    API->>Parsian: ConfirmPayment (SOAP)
    Note over API,DB: CRITICAL SEC-S3A-01: On failure, writes untrusted query status (e.g. 0) to Order/Transaction!
    API->>DB: Update Order & Transaction + Fulfill product_user (No lockForUpdate)
    API-->>Buyer: Order JSON + Permanent Signed Download URLs (/download/{file})
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `shop_3d_web_parity` | `All 72 storefront/auth/cart/checkout/user/ticket/admin calls in shop-3d-web/lib/* match routes/api.php; PORTABILITY HAZARD: shop-3d-web sends raw HTTP PUT with multipart/form-data on 4 endpoints (admin products/categories, user profile, tickets), which requires PHP 8.4 request_parse_body() despite composer.json allowing php ^8.3` |
| `openapi_shared_contracts_drift` | `DRIFT (36B across 8 hunks): local openapi.yaml (OpenAPI 3.1.0, 69 paths / 91 ops) uses assetBearerAuth on /user/assets/*, while shared-contracts/openapi/shop-3d-api/openapi.yaml still declares stale basicAuth with contradictory bearer/JWT metadata` |
| `3d_asset_upload_security` | `CRITICAL: POST /api/v1/submit-order accepts unauthenticated arbitrary files stored on public disk while docker/nginx/default.conf executes *.php under /storage/; SecureFile uses extension-only checks for .glb/.gltf/.fbx/.bin and skips content scan >=10MB; DownloadFileJob executes unguarded file_get_contents() SSRF; unused POST /upload lacks admin check` |
| `payment_and_psc_psd_integrity` | `CRITICAL: 0 PSC/PSD/wallet rails (fiat Parsian SOAP only); CheckoutService::verify() writes untrusted client status=0 on SOAP failure (zero-cost bypass), 0 DB::transaction/lockForUpdate calls, unauthenticated GET /checkout/verify mutates state, and config/payment-gateway.php:4 commits a hardcoded default Parsian merchant ID` |
| `paid_asset_download_controls` | `CRITICAL: 4 bypasses — ProductPolicy::download() omits where('status', 0) (unpaid orders unlock downloads); UserAssetController::getProduct() IDOR lacks user ownership check; AvatarController::download() serves unpublished/unpurchased paid avatars; File::getUrlAttribute() mints permanent non-expiring signed URLs` |
| `rbac_cors_and_throttle` | `spatie/laravel-permission 6.25 installed but completely unused (string User::$role instead); RateLimiter::for('api') is dead code (0 routes throttled); config/cors.php hardcodes localhost/dev origins with supports_credentials:true; trustProxies('*'); User::$hidden omits plaintext access_token/refresh_token` |
| `bale_working_group` | `repo:shop-3d-api (team_chat_id: 5336516852, github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-S3A-01** | **CRITICAL** | `app/Services/CheckoutService.php:135, 157-164; app/Models/Order.php:104-107` | Zero-cost payment bypass: on failed Parsian SOAP verification, CheckoutService::verify() writes client-controlled query parameter status (e.g. status=0) to transactions.status and orders.status, marking unpaid orders as paid (Order::isPaid() === true) and unlocking permanent paid 3D asset downloads. |
| **SEC-S3A-02** | **CRITICAL** | `app/Policies/ProductPolicy.php:39-44; app/Http/Resources/ProductResource.php:15, 67` | Zero-cost paid 3D asset download bypass: ProductPolicy::download() checks $user->orders()->whereHas('products', ...)->exists() without filtering where('status', 0), so creating an unpaid checkout order immediately unlocks permanent signed download URLs on GET /api/v1/products/{sku}. |
| **SEC-S3A-03** | **CRITICAL** | `app/Http/Requests/Api/StoreSubmitOrderRequest.php:44; app/Services/SubmitOrderService.php:24; docker/nginx/default.conf:23-34` | Unauthenticated arbitrary file upload to public webroot RCE/Stored XSS: POST /api/v1/submit-order lacks MIME/extension validation and stores files on the public disk (/storage/attachments/), while Nginx executes *.php under /var/www/html/public without denying /storage/. |
| **SEC-S3A-04** | **CRITICAL** | `app/Http/Controllers/Api/V1/UserAssetController.php:100-121` | IDOR exposing paid 3D assets: GET /api/v1/user/assets/products/{product} returns permanent signed $file->url download links for any product ID without verifying user ownership. |
| **SEC-S3A-05** | **HIGH** | `app/Http/Requests/Api/StoreAvatarRequest.php:21-22; app/Jobs/DownloadFileJob.php:37-38; app/Models/File.php:48-51; app/Http/Controllers/Api/V1/{AvatarController,BuildPackageController}.php` | SSRF via raw file_get_contents($this->url) in DownloadFileJob writing arbitrary responses to public/avatars/*.png and products/*.glb; permanent non-expiring signed URLs (URL::signedRoute); unauthenticated AvatarController::download() serving unpublished/paid avatars and unauthenticated BuildPackageController exposing signed URLs. |
| **SEC-S3A-06** | **HIGH** | `app/Services/CheckoutService.php:84-232; config/payment-gateway.php:4; routes/web.php:42-44; app/Rules/SecureFile.php:79-104; app/Services/AdminProductService.php:209,245-266` | Zero DB::transaction/lockForUpdate (double-fulfillment races), unauthenticated state-mutating GET /checkout/verify, hardcoded default Parsian merchant ID in config/payment-gateway.php:4, unused non-admin 100 MB POST /upload endpoint, extension-only 3D file checks + >=10MB scan skip in SecureFile, and 0777 upload directory creation. |
| **SEC-S3A-07** | **MEDIUM** | `app/Providers/AppServiceProvider.php:31-33; app/Support/IntendedUrl.php:17; app/Services/ProductService.php:170-174; config/cors.php:22-43; bootstrap/app.php:20-27; app/Models/User.php:23-46; .github/workflows/metarang-core.yml:37` | Dead rate limiter (0 routes throttled); open redirect prefix bypass (str_starts_with); ungrouped orWhere in ProductService leaking draft products & private avatars; hardcoded localhost/dev CORS origins with credentials:true and trustProxies('*'); plaintext OAuth tokens omitted from User::$hidden; ephemeral APP_KEY fallback in docker/entrypoint.sh; ai-spec-gate missing security-gate dependency. |

**Governance & Zero-Override Posture:** Stage `stage6-backend` enforces strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline static-analysis suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **TEST-S3A-01 (HIGH)** — `coverage.xml (270 KB tracked); tests/Feature/CheckoutTest.php; tests/Unit/Services/CheckoutServiceTest.php; tests/Unit/Policies/PolicyCoverageTest.php`: Coverage theater: tracked coverage.xml reports 100% (2935/2935) statements while missing 4 CRITICAL bypasses due to mocked CheckoutService in feature tests and missing negative-path security assertions; spatie/laravel-permission 6.25 is installed but unused.
- **PERF-S3A-01 (HIGH)** — `app/Http/Controllers/Api/V1/{ProductController,CategoryController}.php; app/Services/{ProductService,AvatarService,ReviewService}.php; app/Http/Middleware/AuthenticateWithOnceBasic.php; app/Parsian/{Request,Verification}.php`: Unbounded take/per_page pagination DoS, full-table ORDER BY RAND() in similarProducts/AvatarService, missing index/UNIQUE on transactions.token and product_user(product_id,user_id), full User::count() on every review page, no timeouts on SSO HTTP or Parsian SOAP clients.
- **DEBT-S3A-01 (MEDIUM)** — `composer.json:8 vs Dockerfile:6; README.md; GEMINI.md (missing); AGENTS.md (missing); metarang.dna.json (missing)`: PHP ^8.3 vs 8.4 mismatch breaks shop-3d-web raw PUT+FormData on 8.3; stale README citing iranpsc/3drgb, Blade UI, PHP 8.1 & MIT license; missing GEMINI.md, AGENTS.md, metarang.dna.json; Runflare mirror in Dockerfile.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-S3A-01-PAYMENT-AND-DOWNLOAD-HOTFIX` | `WORLD-OF-METARANG/shop-3d-api` | Never trust client status in CheckoutService::verify(); wrap initiatePayment/verify/repay in DB::transaction() + lockForUpdate(); move verify to authenticated/signed POST; enforce paid order check (status=0) in ProductPolicy::download(); scope UserAssetController::getProduct() to user ownership; restrict AvatarController::download() & BuildPackageController; migrate File::getUrlAttribute() to short-lived temporarySignedRoute(); purge and rotate hardcoded Parsian merchant ID. | `php artisan test tests/Feature/CheckoutTest.php tests/Unit/Services/CheckoutServiceTest.php` |
| **P0** | `MR-S3A-02-UPLOAD-RCE-SSRF-HARDENING` | `WORLD-OF-METARANG/shop-3d-api` | Enforce SecureFile allowlist + private local disk download on POST /api/v1/submit-order and StoreTicketResponseRequest; block PHP execution under /storage/ in docker/nginx/default.conf; remove unused POST /upload; add magic-byte 3D validation (glb/gltf/fbx/ktx2) & streaming scan >10MB; harden DownloadFileJob against SSRF (HTTPS allowlist, private CIDR block, timeout, size/MIME caps). | `php artisan test tests/Unit/Rules/SecureFileTest.php tests/Feature/SubmitOrderTest.php` |
| **P1** | `MR-S3A-03-AUTH-CORS-THROTTLE-HARDENING` | `WORLD-OF-METARANG/shop-3d-api` | Attach throttle:api & strict endpoint limiters; fix IntendedUrl/LoginController open redirect via strict parse_url(); encrypt & hide User access_token/refresh_token and remove role from $fillable; remove dev CORS origins in production & tighten trustProxies; fix ProductService ungrouped orWhere leak & cap pagination; fail fast on missing APP_KEY. | `vendor/bin/pint --test && php artisan test` |
| **P1** | `MR-S3A-04-CONTRACT-PARITY-AND-SECURITY-TESTS` | `WORLD-OF-METARANG/shop-3d-api + shared-contracts + shop-3d-web` | Sync shared-contracts/openapi/shop-3d-api/openapi.yaml (assetBearerAuth); align composer.json PHP ^8.4 or migrate shop-3d-web PUT+FormData to POST+_method=PUT; add adversarial PHPUnit tests covering SEC-S3A-01..07 and remove tracked coverage.xml. | `php artisan test && git diff --exit-code openapi.yaml` |
| **P2** | `MR-S3A-05-GOVERNANCE-CI-AND-PSC-READINESS` | `WORLD-OF-METARANG/shop-3d-api + commercial-service + shared-contracts` | Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]); replace Runflare mirror & stale iranpsc/3drgb labels in Dockerfile; add metarang.dna.json & AGENTS.md; clean unused spatie/laravel-permission or wire RBAC; specify PSC/PSD wallet rail alongside Parsian IPG. | `vendor/bin/pint --test && composer test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/shop-3d-api`** (`REPO-022` با مجوز `GNU AGPL-3.0-only`) **بک‌اند فروشگاه دارایی‌های سه‌بعدی متارنگ (`model3d.ir` / 3D RGB)** بر پایه **Laravel 13.46**، **PHP 8.4-FPM + Nginx**، **Laravel Sanctum 4.3**، آپلود تکه‌ای Pion و درگاه پرداخت SOAP پارسیان با **۶۹ مسیر و ۹۱ عملیات OpenAPI 3.1.0** است که به `shop-3d-web` و کلاینت‌های دنیای سه‌بعدی سرویس می‌دهد. در **۳۳۰** فایل ثبت‌شده (`۱۵٬۷۹۱` خط کد غیرآزمونی در `۲۳۴` ماژول، **۶۵۳** نماد و **۴۹** فایل آزمون با `۲۹۰` تست)، با وجود پوشش ۱۰۰ درصدی ظاهری در `coverage.xml`، کالبدشکافی عمیق **۴ آسیب‌پذیری بحرانی (CRITICAL)** را آشکار کرد: (۱) دور زدن پرداخت با هزینه صفر در `CheckoutService::verify()` که مقدار `status=0` ارسالی کاربر را هنگام شکست تأیید پارسیان در پایگاه‌داده ثبت و سفارش را پرداخت‌شده علامت می‌زند؛ (۲) دور زدن مجوز دانلود در `ProductPolicy::download()` به‌دلیل عدم بررسی `status = 0` روی سفارش؛ (۳) آپلود فایل دلخواه بدون احراز هویت در `POST /api/v1/submit-order` روی دیسک عمومی در حالی‌که Nginx اجرای `*.php` زیر `/storage/` را مسدود نکرده است (RCE / Stored XSS)؛ و (۴) آسیب‌پذیری IDOR در `UserAssetController::getProduct()` که لینک دانلود امضاشده دائمی هر مدل سه‌بعدی پولی را بدون بررسی مالکیت برمی‌گرداند؛ همراه با SSRF در `DownloadFileJob`، شناسه پذیرنده هاردکدشده در `config/payment-gateway.php`، نبود تراکنش دیتابیس و محدودکننده نرخ، و انحراف OpenAPI با `shared-contracts`.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-022` · `WORLD-OF-METARANG/shop-3d-api` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `backend-distributed` (معماری بک‌اند و سیستم‌های توزیع‌شده) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Backend-Go-Laravel` (`laravel13-php84-3d-marketplace-api`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-2-Core-Domain` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`89%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `8e83d14a7d6f2c019af4a55c3e550b5ac6caeab1` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **330** فایل (`15,791` خط کد عملیاتی، `290` آزمون خودکار، `653` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:shop-3d-api (team_chat_id: 5336516852, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `shop-3d-web`, `sso-core`, `shared-contracts`, `world-3d-client`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای HTTP/gRPC، لایه‌های احراز هویت/پایگاه‌داده و ورک‌فلوهای مخزن `shop-3d-api` روی کامیت `8e83d14a7d6f` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/shop-3d-api.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها، تعامل با `shared-contracts` و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-S3A-01 (CRITICAL)** — `app/Services/CheckoutService.php:135, 157-164; app/Models/Order.php:104-107`: Zero-cost payment bypass: on failed Parsian SOAP verification, CheckoutService::verify() writes client-controlled query parameter status (e.g. status=0) to transactions.status and orders.status, marking unpaid orders as paid (Order::isPaid() === true) and unlocking permanent paid 3D asset downloads.
2. **SEC-S3A-02 (CRITICAL)** — `app/Policies/ProductPolicy.php:39-44; app/Http/Resources/ProductResource.php:15, 67`: Zero-cost paid 3D asset download bypass: ProductPolicy::download() checks $user->orders()->whereHas('products', ...)->exists() without filtering where('status', 0), so creating an unpaid checkout order immediately unlocks permanent signed download URLs on GET /api/v1/products/{sku}.
3. **SEC-S3A-03 (CRITICAL)** — `app/Http/Requests/Api/StoreSubmitOrderRequest.php:44; app/Services/SubmitOrderService.php:24; docker/nginx/default.conf:23-34`: Unauthenticated arbitrary file upload to public webroot RCE/Stored XSS: POST /api/v1/submit-order lacks MIME/extension validation and stores files on the public disk (/storage/attachments/), while Nginx executes *.php under /var/www/html/public without denying /storage/.
4. **SEC-S3A-04 (CRITICAL)** — `app/Http/Controllers/Api/V1/UserAssetController.php:100-121`: IDOR exposing paid 3D assets: GET /api/v1/user/assets/products/{product} returns permanent signed $file->url download links for any product ID without verifying user ownership.
5. **SEC-S3A-05 (HIGH)** — `app/Http/Requests/Api/StoreAvatarRequest.php:21-22; app/Jobs/DownloadFileJob.php:37-38; app/Models/File.php:48-51; app/Http/Controllers/Api/V1/{AvatarController,BuildPackageController}.php`: SSRF via raw file_get_contents($this->url) in DownloadFileJob writing arbitrary responses to public/avatars/*.png and products/*.glb; permanent non-expiring signed URLs (URL::signedRoute); unauthenticated AvatarController::download() serving unpublished/paid avatars and unauthenticated BuildPackageController exposing signed URLs.
6. **SEC-S3A-06 (HIGH)** — `app/Services/CheckoutService.php:84-232; config/payment-gateway.php:4; routes/web.php:42-44; app/Rules/SecureFile.php:79-104; app/Services/AdminProductService.php:209,245-266`: Zero DB::transaction/lockForUpdate (double-fulfillment races), unauthenticated state-mutating GET /checkout/verify, hardcoded default Parsian merchant ID in config/payment-gateway.php:4, unused non-admin 100 MB POST /upload endpoint, extension-only 3D file checks + >=10MB scan skip in SecureFile, and 0777 upload directory creation.
7. **SEC-S3A-07 (MEDIUM)** — `app/Providers/AppServiceProvider.php:31-33; app/Support/IntendedUrl.php:17; app/Services/ProductService.php:170-174; config/cors.php:22-43; bootstrap/app.php:20-27; app/Models/User.php:23-46; .github/workflows/metarang-core.yml:37`: Dead rate limiter (0 routes throttled); open redirect prefix bypass (str_starts_with); ungrouped orWhere in ProductService leaking draft products & private avatars; hardcoded localhost/dev CORS origins with credentials:true and trustProxies('*'); plaintext OAuth tokens omitted from User::$hidden; ephemeral APP_KEY fallback in docker/entrypoint.sh; ai-spec-gate missing security-gate dependency.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۴۹ فایل آزمون PHPUnit (۲۹۰ تست و ۶٬۹۲۲ خط کد آزمون)؛ فایل coverage.xml ثبت‌شده پوشش ظاهری ۱۰۰٪ نشان می‌دهد اما تست‌های مبتنی بر Mock چهار آسیب‌پذیری بحرانی پرداخت، دانلود، RCE و IDOR را پوشش نداده‌اند.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-contracts`، `security-http3-api` و کلاینت‌های همتا به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-S3A-01-PAYMENT-AND-DOWNLOAD-HOTFIX` | `MR-ALN-06-MARKET` | Never trust client status in CheckoutService::verify(); wrap initiatePayment/verify/repay in DB::transaction() + lockForUpdate(); move verify to authenticated/signed POST; enforce paid order check (status=0) in ProductPolicy::download(); scope UserAssetController::getProduct() to user ownership; restrict AvatarController::download() & BuildPackageController; migrate File::getUrlAttribute() to short-lived temporarySignedRoute(); purge and rotate hardcoded Parsian merchant ID. | `php artisan test tests/Feature/CheckoutTest.php tests/Unit/Services/CheckoutServiceTest.php` |
| **P0** | `MR-S3A-02-UPLOAD-RCE-SSRF-HARDENING` | `MR-ALN-06-MARKET` | Enforce SecureFile allowlist + private local disk download on POST /api/v1/submit-order and StoreTicketResponseRequest; block PHP execution under /storage/ in docker/nginx/default.conf; remove unused POST /upload; add magic-byte 3D validation (glb/gltf/fbx/ktx2) & streaming scan >10MB; harden DownloadFileJob against SSRF (HTTPS allowlist, private CIDR block, timeout, size/MIME caps). | `php artisan test tests/Unit/Rules/SecureFileTest.php tests/Feature/SubmitOrderTest.php` |
| **P1** | `MR-S3A-03-AUTH-CORS-THROTTLE-HARDENING` | `MR-ALN-06-MARKET` | Attach throttle:api & strict endpoint limiters; fix IntendedUrl/LoginController open redirect via strict parse_url(); encrypt & hide User access_token/refresh_token and remove role from $fillable; remove dev CORS origins in production & tighten trustProxies; fix ProductService ungrouped orWhere leak & cap pagination; fail fast on missing APP_KEY. | `vendor/bin/pint --test && php artisan test` |
| **P1** | `MR-S3A-04-CONTRACT-PARITY-AND-SECURITY-TESTS` | `MR-ALN-06-MARKET` | Sync shared-contracts/openapi/shop-3d-api/openapi.yaml (assetBearerAuth); align composer.json PHP ^8.4 or migrate shop-3d-web PUT+FormData to POST+_method=PUT; add adversarial PHPUnit tests covering SEC-S3A-01..07 and remove tracked coverage.xml. | `php artisan test && git diff --exit-code openapi.yaml` |
| **P2** | `MR-S3A-05-GOVERNANCE-CI-AND-PSC-READINESS` | `MR-ALN-06-MARKET` | Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]); replace Runflare mirror & stale iranpsc/3drgb labels in Dockerfile; add metarang.dna.json & AGENTS.md; clean unused spatie/laravel-permission or wire RBAC; specify PSC/PSD wallet rail alongside Parsian IPG. | `vendor/bin/pint --test && composer test` |

</div>
