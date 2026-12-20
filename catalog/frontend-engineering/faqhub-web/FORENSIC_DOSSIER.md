# WORLD-OF-METARANG / `faqhub-web` (`REPO-016`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5b-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `1f6465a870198f54b0d421998d09656f7f2a7933` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/faqhub-web` (`REPO-016`, `faq-frontend@0.1.0`, `AGPL-3.0-only`) is the **MetaRang / Anjoman-Ham (`انجمن حم`) Community Q&A & Knowledge Base Frontend** (`faqhub.ir`) built on **Next.js 15.5.27** (`output: 'standalone'`), **React 19.1.0**, **TypeScript 5**, **Tailwind CSS 3.4.17**, and **CKEditor 5** fronting `WORLD-OF-METARANG/faqhub-api` (`api.faqhub.ir/api`). Across **149** tracked files (`17,349` non-test LOC, `13` App Router pages, `42` UI components, `1` session route handler `/api/auth/session`, **181** exported symbols, **`0` automated tests**), it implements structured JSON-LD SEO (`src/lib/schema.ts`), `xss`-backed UGC sanitization (`SanitizedContent.tsx`), and baseline CSP/security headers in `next.config.ts`, while carrying critical remediation items: SSR-to-CSR bearer token leakage into `localStorage`, unvalidated `POST /api/auth/session` cookie setting, `279` `liara.ir` lockfile URLs breaking `npm ci`, missing HSTS and `.env.example`, zero automated tests, and a completely stale `origin/main` `README.md` describing a legacy Laravel + Vue 3 app.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-016` · `WORLD-OF-METARANG/faqhub-web` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`nextjs15-standalone-qa-portal`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-3-Experience-Edge` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`83%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `1f6465a870198f54b0d421998d09656f7f2a7933` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **149** tracked files (`0` `.pyc` binaries) · **17,349** non-test code LOC (**17,349** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · 0 automated test files (0 unit tests, 0 E2E tests across 17,349 LOC); type-check (`tsc --noEmit`), ESLint & `next build` verified in clean npmjs sandbox, while baseline `npm ci` fails with EALLOWREMOTE due to 279 liara.ir mirror URLs in package-lock.json | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **181** indexed symbols across **104** non-test source/workflow modules | `code-graph/snapshots/repos/faqhub-web.symbols.json` |
| **Atomic-Lock Peers** | `faqhub-api`, `sso-core`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:faqhub-web (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`1f6465a87019`) was indexed directly (`104` non-test modules, `181` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `next.config.ts` | 176 | `ts` | *(default / entrypoint)* |
| `src/app/layout.tsx` | 37 | `tsx` | `metadata`, `RootLayout` |
| `src/app/page.tsx` | 91 | `tsx` | `dynamic`, `revalidate`, `generateMetadata`, `HomePage` |
| `src/app/questions/[slug]/page.tsx` | 129 | `tsx` | `revalidate`, `generateMetadata`, `QuestionDetailsPage` |
| `src/app/categories/[slug]/page.tsx` | 99 | `tsx` | `dynamic`, `generateMetadata`, `CategoryPage` |
| `src/app/tags/[slug]/page.tsx` | 99 | `tsx` | `dynamic`, `generateMetadata`, `TagPage` |
| `src/app/authors/[username]/page.tsx` | 153 | `tsx` | `generateMetadata`, `AuthorDetailPage` |
| `src/app/activities/page.tsx` | 137 | `tsx` | `dynamic`, `revalidate`, `generateMetadata`, `ActivityPage` |
| `src/app/profile/page.tsx` | 682 | `tsx` | `ProfilePage` |
| `src/app/api/auth/session/route.ts` | 57 | `ts` | `POST`, `DELETE` |
| `src/app/sentry-test/page.tsx` | 33 | `tsx` | `metadata`, `SentryTestPage` |
| `src/contexts/AuthContext.tsx` | 451 | `tsx` | `AuthProvider`, `useAuth` |
| `src/services/api.ts` | 1189 | `ts` | `API_ERROR_MESSAGES`, `isAuthError`, `apiService` |
| `src/lib/serverAuth.ts` | 45 | `ts` | `getServerAuth` |
| `src/lib/sanitize.ts` | 300 | `ts` | `sanitizeHtml`, `sanitizeContent`, `escapeHtml`, `stripHtmlTags`, `decodeHtmlEntities`, `htmlToPlainText` |
| `src/lib/schema.ts` | 414 | `ts` | `SITE_URL`, `SITE_NAME`, `LOGO_URL`, `JsonLdNode`, `serializeJsonLd`, `absoluteUrl` |
| `src/components/layout/AppLayout.tsx` | 181 | `tsx` | `AppLayout` |
| `src/components/ui/SanitizedContent.tsx` | 27 | `tsx` | `SanitizedContent` |
| `src/components/question/AnswersSection.tsx` | 666 | `tsx` | `AnswersSection` |
| `src/components/layout/Sidebar.tsx` | 574 | `tsx` | `Sidebar` |
| `src/components/question/QuestionContent.tsx` | 563 | `tsx` | `QuestionContent` |
| `src/components/SearchComponent.tsx` | 503 | `tsx` | `SearchComponent` |
| `src/components/question/CommentsSection.tsx` | 475 | `tsx` | `CommentsSection` |
| `src/components/QuestionModal.tsx` | 474 | `tsx` | `QuestionModal` |
| `src/components/layout/Footer.tsx` | 470 | `tsx` | `Footer` |
| `src/app/activities/ActivityPageContent.tsx` | 392 | `tsx` | `ActivityPageContent` |
| `src/components/FilterQuestion.tsx` | 385 | `tsx` | `FilterQuestion` |
| `src/components/ui/BaseSelect.tsx` | 349 | `tsx` | `BaseSelect` |
| `src/components/ui/BaseEditor.tsx` | 340 | `tsx` | `BaseEditor` |
| `src/app/authors/AuthorsPageContent.tsx` | 334 | `tsx` | `AuthorsPageContent` |
| `src/services/types.ts` | 327 | `ts` | `Question`, `User`, `Category`, `Tag`, `PaginatedResponse`, `Answer` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Browser["Q&A Citizen Browser (Next.js 15.5.27 / React 19.1.0)"]
        QA["13 App Router Pages + 42 Components\nQuestions · Answers · Comments · Votes · Authors"]
        CK["CKEditor 5 Rich Editor + SanitizedContent (xss@1.0.15)"]
        AUTH["AuthContext (React Context)\nlocalStorage['auth_token'] + /api/auth/session Sync"]
    end

    subgraph NextServer["Next.js Standalone Server (:3005)"]
        SSR["Server Components + getServerAuth()\nReads HttpOnly auth_token Cookie"]
        SESS["Route Handler: POST/DELETE /api/auth/session"]
        RW["next.config.ts Rewrite (/api/:path* -> backendApiUrl)\nCSP · X-Frame-Options: DENY · Sentry Tunnel"]
    end

    subgraph Upstream["Backend API & Observability"]
        FAPI["faqhub-api (Laravel 13 · api.faqhub.ir/api)"]
        SSO["sso-core (Time-Tunnel OAuth /auth/redirect)"]
        SENTRY["Sentry Self-Hosted (sentry.irpsc.com)"]
    end

    QA --> CK
    QA --> AUTH --> SESS
    SSR --> FAPI
    AUTH --> RW --> FAPI
    FAPI -. "OAuth Login" .-> SSO
    NextServer -. "/sentry-tunnel" .-> SENTRY
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Citizen as Citizen Browser
    participant App as faqhub-web (Next.js 15 App Router)
    participant Sess as /api/auth/session Route Handler
    participant API as faqhub-api (Laravel 13)
    participant SSO as sso-core (Time-Tunnel OAuth)

    Citizen->>App: GET /questions/[slug]
    App->>API: Server Fetch /api/questions/{slug} + /api/auth/me (getServerAuth)
    API-->>App: Question + Answers + AuthUser JSON
    App-->>Citizen: SSR HTML + JSON-LD + SanitizedContent (xss)
    Citizen->>App: Click Login
    App->>API: POST /api/auth/redirect
    API-->>SSO: Time-Tunnel OAuth Authorization
    SSO-->>App: Callback with Bearer Token
    App->>Sess: POST /api/auth/session { token } (sets HttpOnly auth_token cookie)
    App->>API: POST /api/questions/{id}/answers (Authorization: Bearer via /api/* rewrite)
    API-->>App: Created Answer + Gamification Score Delta
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `app_router_pages` | `13 App Router pages (Home, Questions/[slug], Categories, Tags, Authors, Activities, Profile, About, Contact, Sentry-Test) + 1 Route Handler (/api/auth/session) + 42 UI components` |
| `backend_api_alignment` | `Consumes faqhub-api (/api/auth/redirect, /api/auth/me, /api/auth/logout, /api/questions/*, /api/categories/*, /api/tags/*, /api/authors/*) via next.config.ts /api/:path* rewrite and src/services/api.ts (1,190 LOC)` |
| `ssr_csr_token_boundary` | `src/app/layout.tsx:24,30 reads HttpOnly auth_token cookie via getServerAuth() and serializes raw `initialToken` into client RSC props (`<AuthProvider initialToken={initialToken}>`), which writes it back to localStorage['auth_token'] (AuthContext.tsx:88,211) — defeating HttpOnly isolation` |
| `session_endpoint_validation` | `POST /api/auth/session (src/app/api/auth/session/route.ts:11-41) accepts any arbitrary string token in JSON body without verifying it against faqhub-api /auth/me or enforcing CSRF origin checks` |
| `security_headers_csp` | `next.config.ts:95-146 sets X-Frame-Options: DENY, nosniff, Referrer-Policy, Permissions-Policy, and CSP (default-src 'self', frame-ancestors 'none', object-src 'none'), but omits Strict-Transport-Security (HSTS), permits script-src 'unsafe-inline', and emits deprecated X-XSS-Protection` |
| `ugc_sanitization_and_seo` | `SanitizedContent.tsx sanitizes CKEditor HTML via xss@1.0.15 (src/lib/sanitize.ts:11-80); JsonLd.tsx uses serializeJsonLd escaping `<` as `\u003c`` |
| `lockfile_supply_chain` | `package-lock.json contains 279 third-party mirror URLs (`https://package-mirror.liara.ir/repository/npm/api/npm/npm/...`) causing `npm ci` to fail with `EALLOWREMOTE` on npm v12 / standard CI runners` |
| `i18n_and_theme` | `Monolingual Persian-only (`<html lang='fa' dir='rtl'>` in src/app/layout.tsx:27; 0/7 i18n-engine); AppLayout.tsx:14-41 initializes `useState('light')` before hydration (flash of light mode vs Dark-Mode baseline)` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed)` |
| `bale_working_group` | `repo:faqhub-web (github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-FHW-01** | **HIGH** | `src/app/layout.tsx:24,30; src/contexts/AuthContext.tsx:88,211-223; src/app/api/auth/session/route.ts:22-38` | Defeats `HttpOnly` cookie protection by serializing the raw bearer token (`initialToken`) from server-side `getServerAuth()` into the client RSC payload and mirroring it into `localStorage['auth_token']` (`20` references); `POST /api/auth/session` also sets the `HttpOnly` cookie for any unverified token string without checking `faqhub-api /auth/me` or CSRF origin. |
| **SEC-FHW-02** | **HIGH** | `package-lock.json (279 occurrences)` | Supply-chain & CI reproducibility defect: `package-lock.json` pins `279` package tarballs to third-party mirror `https://package-mirror.liara.ir/repository/npm/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`. |
| **SEC-FHW-03** | **MEDIUM** | `next.config.ts:103, 118-145` | Omits `Strict-Transport-Security` (HSTS) header, permits `script-src 'self' 'unsafe-inline'` in production (weakening XSS defense on a rich CKEditor UGC Q&A site), and sends deprecated `X-XSS-Protection: 1; mode=block`. |
| **SEC-FHW-04** | **MEDIUM** | `Repository root (missing .env.example & AGENTS.md); README.md (origin/main); ecosystem.config.js:8,12,46` | Missing `.env.example` template; `ecosystem.config.js:8,12,46` contradicts its own comment (`instances: 'max'` cluster mode, `PORT: 3000` vs `Dockerfile` `3005`, legacy `iranpsc/faq-frontend.git` URL); `origin/main` `README.md` erroneously documented a legacy Laravel + Vue 3 app. |
| **SEC-FHW-05** | **MEDIUM** | `.github/workflows/metarang-core.yml:37; package.json:14,27; src/app/layout.tsx:27` | `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; `package.json` includes removed `next export` script and lists `typescript` under runtime `dependencies`; monolingual Persian-only (`0/7` `i18n-engine`, `0` `@world-of-metarang/shared-sdk` imports). |

**Governance & Zero-Override Posture:** Stage `stage5b-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **TEST-FHW-01 (HIGH)** — `Repository-wide (0 test files / 17,349 LOC)`: Zero automated unit, component, or E2E tests exist for `17,349` LOC of production code — including critical XSS sanitization (`src/lib/sanitize.ts`), auth session sync (`AuthContext.tsx`, `/api/auth/session`), and API error/deduplication logic (`src/services/api.ts`, `1,190` LOC).
- **PERF-FHW-01 (LOW)** — `src/services/api.ts (1,190 LOC) & src/components/layout/AppLayout.tsx:14-41`: Monolithic `1,190`-LOC API client module mixes client/server fetch, caching, and domain methods; `AppLayout.tsx` initializes Light Mode (`useState('light')`) before hydration and `tailwindcss@3.4.17` lags behind Tailwind v4 used by `sso-web`, `shop-3d-web`, and `admin-panel`.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-FHW-01-BFF-SESSION-AND-NO-LOCALSTORAGE-TOKEN` | `WORLD-OF-METARANG/faqhub-web + faqhub-api` | Stop passing `initialToken` from `layout.tsx` to client RSC props and remove `localStorage['auth_token']`; proxy authenticated mutations via a same-origin BFF route that injects the `HttpOnly` cookie as `Authorization: Bearer` server-side; validate tokens in `POST /api/auth/session` against `faqhub-api /auth/me` with strict Origin/CSRF checks. | `npm run type-check && npm run lint && npm run build` |
| **P0** | `MR-FHW-02-NPMJS-LOCKFILE-HSTS-AND-ENV-EXAMPLE` | `WORLD-OF-METARANG/faqhub-web` | Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries); add `Strict-Transport-Security` and nonce-based CSP in `next.config.ts`; add canonical `.env.example`; clean `ecosystem.config.js` port/URL drift and remove deprecated `next export` script. | `npm ci && npm run type-check && npm run lint && npm run build` |
| **P1** | `MR-FHW-03-UNIT-E2E-TEST-SUITE-AND-CI-QUEUE` | `WORLD-OF-METARANG/faqhub-web` | Establish Vitest unit tests (`sanitize.ts`, `schema.ts`, `api.ts`, `/api/auth/session`) and Playwright smoke E2E specs; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npm run type-check && npm run lint && npm test && npm run build` |
| **P1** | `MR-FHW-04-7LANG-I18N-DARK-DEFAULT-AND-SDK` | `WORLD-OF-METARANG/faqhub-web + i18n-engine + ui-ux + shared-sdk` | Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, default `AppLayout.tsx` to MetaRang Dark Mode without flash, and plan Tailwind CSS v4 alignment. | `npm run type-check && npm run lint && npm run build` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/faqhub-web`** (`REPO-016`، بسته `faq-frontend@0.1.0` با مجوز `GNU AGPL-3.0-only`) **رابط کاربری سامانه پرسش‌وپاسخ و پایگاه دانش متارنگ (`انجمن حم` / `faqhub.ir`)** است که بر پایه **Next.js 15.5.27** (`output: 'standalone'`)، **React 19.1.0**، **TypeScript 5**، **Tailwind CSS 3.4.17** و **CKEditor 5** در برابر API مخزن `WORLD-OF-METARANG/faqhub-api` (`api.faqhub.ir/api`) توسعه یافته است. این مخزن در **۱۴۹** فایل ثبت‌شده (`۱۷٬۳۴۹` خط کد عملیاتی، `۱۳` صفحه App Router، `۴۲` کامپوننت، **۱۸۱** نماد صادرشده و **`۰` تست خودکار**) از پاکسازی محتوای کاربر با کتابخانه `xss`، میکرودیتای JSON-LD و هدرهای پایه CSP بهره می‌برد اما دارای یافته‌های حیاتی شامل نشت توکن SSR به `localStorage`، نبود اعتبارسنجی در `POST /api/auth/session`، وجود ۲۷۹ آدرس آینه `liara.ir` در `package-lock.json`، نبود HSTS و `.env.example`، صفر تست خودکار و قدیمی بودن کامل README قبلی (که به اشتباه یک پروژه Laravel+Vue3 را توصیف می‌کرد) است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-016` · `WORLD-OF-METARANG/faqhub-web` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`nextjs15-standalone-qa-portal`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-3-Experience-Edge` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`83%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `1f6465a870198f54b0d421998d09656f7f2a7933` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **149** فایل (`17,349` خط کد عملیاتی، `0` آزمون خودکار، `181` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:faqhub-web (routed via github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `faqhub-api`, `sso-core`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای وب/API، استورها، لایه‌های امنیتی و ورک‌فلوهای مخزن `faqhub-web` روی کامیت `1f6465a87019` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/faqhub-web.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-FHW-01 (HIGH)** — `src/app/layout.tsx:24,30; src/contexts/AuthContext.tsx:88,211-223; src/app/api/auth/session/route.ts:22-38`: Defeats `HttpOnly` cookie protection by serializing the raw bearer token (`initialToken`) from server-side `getServerAuth()` into the client RSC payload and mirroring it into `localStorage['auth_token']` (`20` references); `POST /api/auth/session` also sets the `HttpOnly` cookie for any unverified token string without checking `faqhub-api /auth/me` or CSRF origin.
2. **SEC-FHW-02 (HIGH)** — `package-lock.json (279 occurrences)`: Supply-chain & CI reproducibility defect: `package-lock.json` pins `279` package tarballs to third-party mirror `https://package-mirror.liara.ir/repository/npm/api/npm/npm/...`, causing standard `npm ci` on npm v12 / GitHub Actions to fail deterministically with `EALLOWREMOTE`.
3. **SEC-FHW-03 (MEDIUM)** — `next.config.ts:103, 118-145`: Omits `Strict-Transport-Security` (HSTS) header, permits `script-src 'self' 'unsafe-inline'` in production (weakening XSS defense on a rich CKEditor UGC Q&A site), and sends deprecated `X-XSS-Protection: 1; mode=block`.
4. **SEC-FHW-04 (MEDIUM)** — `Repository root (missing .env.example & AGENTS.md); README.md (origin/main); ecosystem.config.js:8,12,46`: Missing `.env.example` template; `ecosystem.config.js:8,12,46` contradicts its own comment (`instances: 'max'` cluster mode, `PORT: 3000` vs `Dockerfile` `3005`, legacy `iranpsc/faq-frontend.git` URL); `origin/main` `README.md` erroneously documented a legacy Laravel + Vue 3 app.
5. **SEC-FHW-05 (MEDIUM)** — `.github/workflows/metarang-core.yml:37; package.json:14,27; src/app/layout.tsx:27`: `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`; `package.json` includes removed `next export` script and lists `typescript` under runtime `dependencies`; monolingual Persian-only (`0/7` `i18n-engine`, `0` `@world-of-metarang/shared-sdk` imports).

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۰ فایل تست خودکار (۰ تست واحد و ۰ تست E2E در برابر ۱۷٬۳۴۹ خط کد)؛ بررسی‌های type-check و ESLint و next build در محیط ایزوله با رجیستری npmjs اجرا شدند اما `npm ci` پایه به‌دلیل ۲۷۹ آدرس آینه liara.ir در package-lock.json با خطای EALLOWREMOTE متوقف می‌شود.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-FHW-01-BFF-SESSION-AND-NO-LOCALSTORAGE-TOKEN` | `MR-AUDIT-REM-04` | Stop passing `initialToken` from `layout.tsx` to client RSC props and remove `localStorage['auth_token']`; proxy authenticated mutations via a same-origin BFF route that injects the `HttpOnly` cookie as `Authorization: Bearer` server-side; validate tokens in `POST /api/auth/session` against `faqhub-api /auth/me` with strict Origin/CSRF checks. | `npm run type-check && npm run lint && npm run build` |
| **P0** | `MR-FHW-02-NPMJS-LOCKFILE-HSTS-AND-ENV-EXAMPLE` | `MR-AUDIT-REM-04` | Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries); add `Strict-Transport-Security` and nonce-based CSP in `next.config.ts`; add canonical `.env.example`; clean `ecosystem.config.js` port/URL drift and remove deprecated `next export` script. | `npm ci && npm run type-check && npm run lint && npm run build` |
| **P1** | `MR-FHW-03-UNIT-E2E-TEST-SUITE-AND-CI-QUEUE` | `MR-AUDIT-REM-04` | Establish Vitest unit tests (`sanitize.ts`, `schema.ts`, `api.ts`, `/api/auth/session`) and Playwright smoke E2E specs; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. | `npm run type-check && npm run lint && npm test && npm run build` |
| **P1** | `MR-FHW-04-7LANG-I18N-DARK-DEFAULT-AND-SDK` | `MR-AUDIT-REM-04` | Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, default `AppLayout.tsx` to MetaRang Dark Mode without flash, and plan Tailwind CSS v4 alignment. | `npm run type-check && npm run lint && npm run build` |

</div>
