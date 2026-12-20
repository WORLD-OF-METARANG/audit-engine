# WORLD-OF-METARANG / `shop-3d-web` (`REPO-015`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5b-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `f30023c647be6fef5e41de82a727929baaafe7f8` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/shop-3d-web` (`REPO-015`, `3drgb-frontend@0.1.0`, `AGPL-3.0-only`) is the **3D RGB (`سه‌بعدی متا`) 3D Digital Asset Marketplace Storefront & Admin UI** built on **Next.js 16.3.8** (`output: 'standalone'`), **React 19.2.4**, **TypeScript 5**, **Tailwind CSS 4**, and **Three.js 0.185.1** fronting `WORLD-OF-METARANG/shop-3d-api` (`/api/v1` OpenAPI 3.1.0). Spanning **238** tracked files (`15,133` non-test LOC, `342` Playwright E2E LOC across `12` spec files / `23` cases, **357** exported symbols, `38` App Router pages including `16` `/admin/*` pages, plus `/api/health` and `/api/sentry-test`), it renders interactive GLB avatars via `AvatarViewer.tsx` (`WebGLRenderer` + `GLTFLoader` + `OrbitControls`), uses Laravel Sanctum cookie/XSRF authentication (`lib/api-client.ts`), and shows high-priority hardening opportunities in HTTP security headers/CSP, regex HTML sanitization, client-only `/admin/*` gating (`proxy.ts` no-op), WebGL GPU disposal, and `package-lock.json` registry reproducibility.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-015` · `WORLD-OF-METARANG/shop-3d-web` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`nextjs16-standalone-threejs-storefront`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-2-Core-Domain` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`85%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `f30023c647be6fef5e41de82a727929baaafe7f8` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **238** tracked files (`0` `.pyc` binaries) · **15,133** non-test code LOC (**15,475** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **12** test file(s) (`342` LOC, **23** test cases) · 12 Playwright E2E files in e2e/ (23 test cases, 342 LOC; 0 unit tests); tsc --noEmit, ESLint & next build pass in clean npmjs sandbox, while baseline `npm ci` fails with EALLOWREMOTE due to 202 liara.ir mirror URLs in package-lock.json | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **357** indexed symbols across **152** non-test source/workflow modules | `code-graph/snapshots/repos/shop-3d-web.symbols.json` |
| **Atomic-Lock Peers** | `shop-3d-api`, `sso-core`, `assets-3d-models`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:shop-3d-web (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`f30023c647be`) was indexed directly (`152` non-test modules, `357` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `next.config.ts` | 54 | `ts` | *(default / entrypoint)* |
| `proxy.ts` | 24 | `ts` | `proxy`, `config` |
| `app/layout.tsx` | 57 | `tsx` | `generateMetadata`, `RootLayout` |
| `app/page.tsx` | 215 | `tsx` | `metadata`, `HomePage` |
| `app/products/page.tsx` | 132 | `tsx` | `metadata`, `ProductsPage` |
| `app/products/[sku]/page.tsx` | 126 | `tsx` | `generateMetadata`, `ProductDetailsPage` |
| `app/cart/page.tsx` | 10 | `tsx` | `metadata`, `Page` |
| `app/checkout/page.tsx` | 10 | `tsx` | `metadata`, `CheckoutPage` |
| `app/admin/dashboard/page.tsx` | 15 | `tsx` | `metadata`, `AdminDashboardPage` |
| `app/api/health/route.ts` | 19 | `ts` | `dynamic`, `GET` |
| `app/api/sentry-test/route.ts` | 21 | `ts` | `dynamic`, `GET` |
| `lib/api-client.ts` | 131 | `ts` | `ApiEnvelope`, `ApiError`, `apiFetch`, `getApiBaseUrl`, `prepareCsrfForUpload` |
| `lib/auth.ts` | 69 | `ts` | `AuthUser`, `getUser`, `logout`, `loginRedirect`, `registerRedirect` |
| `lib/auth-context.tsx` | 88 | `tsx` | `AuthProvider`, `useAuth` |
| `lib/sanitize-html.ts` | 147 | `ts` | `sanitizeHtml` |
| `components/auth/RequireAuth.tsx` | 44 | `tsx` | `RequireAuth` |
| `components/home/AvatarViewer.tsx` | 162 | `tsx` | `AvatarViewer` |
| `components/layout/AppShell.tsx` | 113 | `tsx` | `AppShell` |
| `components/admin/ProductForm.tsx` | 647 | `tsx` | `ProductForm` |
| `components/layout/SideNav.tsx` | 593 | `tsx` | `SideNav` |
| `components/product/ProductGalleryActions.tsx` | 475 | `tsx` | `ProductGalleryActions` |
| `components/admin/ProductFileUpload.tsx` | 442 | `tsx` | `ProductFileUpload` |
| `lib/seo.ts` | 419 | `ts` | `getSiteUrl`, `organizationId`, `websiteId`, `absoluteUrl`, `publicAssetUrl`, `createOrganizationSchema` |
| `components/product/Reviews.tsx` | 411 | `tsx` | `Reviews` |
| `app/tickets/[ticket]/ShowTicketPageClient.tsx` | 360 | `tsx` | `ShowTicketPageClient` |
| `components/store/StoreFilters.tsx` | 351 | `tsx` | `StoreFilters`, `StoreSearchSort` |
| `lib/types.ts` | 344 | `ts` | `ProductImage`, `CategorySummary`, `TagSummary`, `ProductCard`, `ProductDetail`, `PaginationMeta` |
| `lib/admin-api.ts` | 285 | `ts` | `fetchAdminDashboard`, `fetchAdminProducts`, `fetchAdminProductFormData`, `fetchAdminProduct`, `createAdminProduct`, `discardAdminTempUpload` |
| `components/layout/icons.tsx` | 278 | `tsx` | `HamburgerIcon`, `ProfileIcon`, `CartIcon`, `ChevronDownIcon`, `LoginIcon`, `MoonIcon` |
| `app/avatars/AvatarsPageClient.tsx` | 266 | `tsx` | `AvatarsPageClient` |
| `app/cart/CartPageClient.tsx` | 254 | `tsx` | `CartPageClient` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Browser["3D Marketplace Browser (Next.js 16.3.8 / React 19.2.4)"]
        STORE["Storefront & Checkout UI (22 Pages)\nProducts · Categories · Cart · Orders · Tickets"]
        ADMIN["Admin Backoffice UI (16 /admin/* Pages)\nRequireAuth Client Gate (user.role === 'admin')"]
        WEBGL["Three.js 0.185.1 AvatarViewer\nWebGLRenderer · GLTFLoader · OrbitControls (.glb)"]
        CLIENT["API Client (lib/api-client.ts)\nSanctum XSRF-TOKEN + credentials: include"]
    end

    subgraph NextHost["Next.js Standalone Server (:3000)"]
        PRX["proxy.ts (Pass-Through Matcher)"]
        RW["next.config.ts Rewrites (/sitemap/* -> API)"]
        APIH["Route Handlers (/api/health, /api/sentry-test)"]
    end

    subgraph Backend["Upstream Marketplace & Identity"]
        S3API["shop-3d-api (Laravel 13 OpenAPI 3.1.0 /api/v1)"]
        SSO["sso-core (Time-Tunnel OAuth /auth/redirect)"]
        ASSETS["assets-3d-models (GLB / Texture Storage)"]
    end

    STORE --> CLIENT --> S3API
    ADMIN --> CLIENT
    STORE --> WEBGL --> ASSETS
    CLIENT -. "OAuth Redirect" .-> SSO
    NextHost --> S3API
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant User as Buyer / Admin Browser
    participant App as shop-3d-web (Next.js 16 App Router)
    participant API as shop-3d-api (Laravel /api/v1)
    participant SSO as sso-core (Time-Tunnel OAuth)
    participant GLB as Three.js AvatarViewer

    User->>App: GET /products/[sku]
    App->>API: Server Fetch /api/v1/products/{sku} (API_INTERNAL_URL)
    API-->>App: Product JSON + long_description + 3D previews
    App->>GLB: IntersectionObserver triggers GLTFLoader (/home-page/3dfiles/avatar.glb)
    User->>App: Click Login or navigate to /admin/dashboard
    App->>API: GET /auth/redirect?intended=...
    API-->>SSO: Time-Tunnel OAuth Authorization Flow
    SSO-->>API: Authorized Session Cookie (laravel_session)
    App->>API: GET /sanctum/csrf-cookie -> POST /api/v1/cart (X-XSRF-TOKEN + credentials: include)
    API-->>App: { data: CartResource, message: "..." }
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `app_router_pages` | `38 App Router pages (22 storefront/user pages + 16 /admin/* pages) + 2 Route Handlers (/api/health, /api/sentry-test)` |
| `backend_openapi_alignment` | `Consumes shop-3d-api OpenAPI 3.1.0 (/api/v1/* + /sanctum/csrf-cookie + /auth/redirect + /sitemap/* rewrite in next.config.ts:11-23) via credentials:'include' and X-XSRF-TOKEN header` |
| `webgl_3d_viewer` | `components/home/AvatarViewer.tsx dynamically imports three@0.185.1, GLTFLoader, OrbitControls; lazy-loads /home-page/3dfiles/avatar.glb via IntersectionObserver at 24fps, but omits BufferGeometry/Material/Texture disposal on unmount and keeps rAF ticking while document.hidden` |
| `auth_and_admin_boundary` | `proxy.ts:1-24 is a no-op (`NextResponse.next()`); /admin/* and user routes rely solely on client-side RequireAuth (`user.role !== 'admin'`) because Sanctum cookies live on cross-origin API host rather than same-origin BFF proxy` |
| `xss_and_sanitization` | `components/product/ProductDetailTabs.tsx:60 passes hand-rolled regex sanitizer (`lib/sanitize-html.ts:134-147`) into dangerouslySetInnerHTML; components/seo/JsonLd.tsx:13 properly escapes `<` as `\u003c`` |
| `security_headers_csp` | `next.config.ts:4-40 defines ZERO security headers (no CSP, HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy) and allows `https://**.example.com/storage/**` in images.remotePatterns` |
| `lockfile_supply_chain` | `package-lock.json contains 202 third-party mirror URLs (`https://package-mirror.liara.ir/artifactory/api/npm/npm/...`) causing `npm ci` to fail with `EALLOWREMOTE` on npm v12 / standard CI runners` |
| `i18n_and_theme` | `Monolingual Persian-only (`<html lang='fa-IR' dir='rtl'>` in app/layout.tsx:45; 0/7 i18n-engine integration); AppShell.tsx:18 initializes Light Mode (`useState(false)`) before client effect toggles dark class (flash of light mode vs Dark-Mode baseline)` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed)` |
| `bale_working_group` | `repo:shop-3d-web (github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-S3W-01** | **HIGH** | `next.config.ts:4-40` | Emits **zero HTTP security headers** (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` are all absent), and `images.remotePatterns:33-36` allows placeholder wildcard `https://**.example.com/storage/**`. |
| **SEC-S3W-02** | **HIGH** | `lib/sanitize-html.ts:134-147; components/product/ProductDetailTabs.tsx:60` | Uses a hand-rolled regex HTML sanitizer (`decodeEscapedMarkup` + single-pass `.replace()`) before rendering rich product descriptions via `dangerouslySetInnerHTML`, which is susceptible to nested-tag / mXSS bypasses compared to a parser-backed sanitizer (`DOMPurify` / `sanitize-html`). |
| **SEC-S3W-03** | **HIGH** | `package-lock.json (202 occurrences)` | Supply-chain & CI reproducibility defect: `package-lock.json` pins `202` package tarballs to third-party mirror `https://package-mirror.liara.ir/artifactory/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`. |
| **SEC-S3W-04** | **MEDIUM** | `proxy.ts:1-24; components/auth/RequireAuth.tsx:19-44` | Next.js 16 `proxy.ts` is an empty pass-through (`NextResponse.next()`); `/admin/*` and authenticated routes rely solely on client-side `RequireAuth` because Sanctum cookies remain cross-origin instead of proxied via a same-origin BFF (unlike `sso-web`). |
| **SEC-S3W-05** | **MEDIUM** | `.github/workflows/metarang-core.yml:37; app/layout.tsx:45; components/layout/AppShell.tsx:18` | `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; UI is Persian-only (`0/7` `i18n-engine`), initializes in Light Mode (`useState(false)`) before hydration, and has `0` `@world-of-metarang/shared-sdk` imports. |

**Governance & Zero-Override Posture:** Stage `stage5b-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-S3W-01 (MEDIUM)** — `components/home/AvatarViewer.tsx:59-74, 139-150`: WebGL unmount cleanup disposes `controls` and `renderer` but never traverses `model` to dispose Three.js `BufferGeometry`, `Material`, and `Texture` GPU allocations (VRAM leak across navigations), and keeps scheduling `requestAnimationFrame` while `document.hidden === true`.
- **TEST-S3W-01 (MEDIUM)** — `package.json & e2e/`: Has `23` Playwright E2E cases across `11` spec files (requiring a live `shop-3d-api` backend), but `0` isolated unit tests (e.g. for `sanitize-html.ts`, `api-client.ts`, `formatters.ts`) and lacks a `typecheck` script in `package.json`.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-S3W-01-SECURITY-HEADERS-AND-DOMPURIFY` | `WORLD-OF-METARANG/shop-3d-web` | Add strict `headers()` in `next.config.ts` (CSP, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`), remove `**.example.com` remotePattern, and replace regex `lib/sanitize-html.ts` with `isomorphic-dompurify` or `sanitize-html` backed by XSS unit tests. | `npx tsc --noEmit && npm run lint && npm run build` |
| **P0** | `MR-S3W-02-NPMJS-LOCKFILE-AND-BFF-ADMIN-PROXY` | `WORLD-OF-METARANG/shop-3d-web + shop-3d-api` | Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries so `npm ci` passes everywhere) and proxy `/api/v1/*` + `/sanctum/*` through `proxy.ts` to enforce server-side session checks on `/admin/*`. | `npm ci && npx tsc --noEmit && npm run build` |
| **P1** | `MR-S3W-03-WEBGL-DISPOSAL-UNIT-TESTS-AND-CI-QUEUE` | `WORLD-OF-METARANG/shop-3d-web` | Dispose Three.js geometry/materials/textures and pause rAF on `visibilitychange` in `AvatarViewer.tsx`; add `typecheck` + Vitest unit suite; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npx tsc --noEmit && npm run lint && npm run build` |
| **P1** | `MR-S3W-04-7LANG-I18N-DARK-DEFAULT-AND-SDK` | `WORLD-OF-METARANG/shop-3d-web + i18n-engine + ui-ux + shared-sdk` | Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, and align `AppShell.tsx` to MetaRang Dark-Mode default without light-mode flash. | `npx tsc --noEmit && npm run lint && npm run build` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/shop-3d-web`** (`REPO-015`، بسته `3drgb-frontend@0.1.0` با مجوز `GNU AGPL-3.0-only`) **فروشگاه آنلاین و پنل مدیریت دارایی‌های سه‌بعدی متارنگ (`سه‌بعدی متا` / 3D RGB)** است که بر پایه **Next.js 16.3.8** (`output: 'standalone'`)، **React 19.2.4**، **TypeScript 5**، **Tailwind CSS 4** و **Three.js 0.185.1** در برابر API مخزن `WORLD-OF-METARANG/shop-3d-api` (`/api/v1` با مشخصات OpenAPI 3.1.0) پیاده‌سازی شده است. این مخزن در **۲۳۸** فایل ثبت‌شده (`۱۵٬۱۳۳` خط کد عملیاتی، `۳۴۲` خط تست Playwright در `۱۲` فایل و `۲۳` سناریو، **۳۵۷** نماد صادرشده، `۳۸` صفحه App Router شامل `۱۶` صفحه `/admin/*`) آواتارهای GLB را با `AvatarViewer.tsx` رندر کرده و نشست کوکی Sanctum/XSRF را مدیریت می‌کند و نیازمند مقاوم‌سازی در هدرهای امنیتی/CSP، پاکسازی HTML با پارسر استاندارد، محافظت سمت سرور مسیرهای ادمین، آزادسازی VRAM در WebGL و اصلاح رجیستری `package-lock.json` است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-015` · `WORLD-OF-METARANG/shop-3d-web` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`nextjs16-standalone-threejs-storefront`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-2-Core-Domain` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`85%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `f30023c647be6fef5e41de82a727929baaafe7f8` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **238** فایل (`15,133` خط کد عملیاتی، `23` آزمون خودکار، `357` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:shop-3d-web (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `shop-3d-api`, `sso-core`, `assets-3d-models`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای وب/API، استورها، لایه‌های امنیتی و ورک‌فلوهای مخزن `shop-3d-web` روی کامیت `f30023c647be` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/shop-3d-web.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-S3W-01 (HIGH)** — `next.config.ts:4-40`: Emits **zero HTTP security headers** (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` are all absent), and `images.remotePatterns:33-36` allows placeholder wildcard `https://**.example.com/storage/**`.
2. **SEC-S3W-02 (HIGH)** — `lib/sanitize-html.ts:134-147; components/product/ProductDetailTabs.tsx:60`: Uses a hand-rolled regex HTML sanitizer (`decodeEscapedMarkup` + single-pass `.replace()`) before rendering rich product descriptions via `dangerouslySetInnerHTML`, which is susceptible to nested-tag / mXSS bypasses compared to a parser-backed sanitizer (`DOMPurify` / `sanitize-html`).
3. **SEC-S3W-03 (HIGH)** — `package-lock.json (202 occurrences)`: Supply-chain & CI reproducibility defect: `package-lock.json` pins `202` package tarballs to third-party mirror `https://package-mirror.liara.ir/artifactory/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`.
4. **SEC-S3W-04 (MEDIUM)** — `proxy.ts:1-24; components/auth/RequireAuth.tsx:19-44`: Next.js 16 `proxy.ts` is an empty pass-through (`NextResponse.next()`); `/admin/*` and authenticated routes rely solely on client-side `RequireAuth` because Sanctum cookies remain cross-origin instead of proxied via a same-origin BFF (unlike `sso-web`).
5. **SEC-S3W-05 (MEDIUM)** — `.github/workflows/metarang-core.yml:37; app/layout.tsx:45; components/layout/AppShell.tsx:18`: `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; UI is Persian-only (`0/7` `i18n-engine`), initializes in Light Mode (`useState(false)`) before hydration, and has `0` `@world-of-metarang/shared-sdk` imports.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۱۲ فایل تست Playwright در مسیر e2e/ (۲۳ سناریوی آزمون، ۳۴۲ خط کد؛ ۰ تست واحد)؛ بررسی‌های tsc و ESLint و next build با رجیستری رسمی npmjs بدون خطا عبور می‌کنند، اما `npm ci` پایه به‌دلیل ثبت ۲۰۲ آدرس آینه liara.ir در package-lock.json با خطای EALLOWREMOTE متوقف می‌شود.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-S3W-01-SECURITY-HEADERS-AND-DOMPURIFY` | `MR-AUDIT-REM-01` | Add strict `headers()` in `next.config.ts` (CSP, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`), remove `**.example.com` remotePattern, and replace regex `lib/sanitize-html.ts` with `isomorphic-dompurify` or `sanitize-html` backed by XSS unit tests. | `npx tsc --noEmit && npm run lint && npm run build` |
| **P0** | `MR-S3W-02-NPMJS-LOCKFILE-AND-BFF-ADMIN-PROXY` | `MR-AUDIT-REM-01` | Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries so `npm ci` passes everywhere) and proxy `/api/v1/*` + `/sanctum/*` through `proxy.ts` to enforce server-side session checks on `/admin/*`. | `npm ci && npx tsc --noEmit && npm run build` |
| **P1** | `MR-S3W-03-WEBGL-DISPOSAL-UNIT-TESTS-AND-CI-QUEUE` | `MR-AUDIT-REM-01` | Dispose Three.js geometry/materials/textures and pause rAF on `visibilitychange` in `AvatarViewer.tsx`; add `typecheck` + Vitest unit suite; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npx tsc --noEmit && npm run lint && npm run build` |
| **P1** | `MR-S3W-04-7LANG-I18N-DARK-DEFAULT-AND-SDK` | `MR-AUDIT-REM-01` | Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, and align `AppShell.tsx` to MetaRang Dark-Mode default without light-mode flash. | `npx tsc --noEmit && npm run lint && npm run build` |

</div>
