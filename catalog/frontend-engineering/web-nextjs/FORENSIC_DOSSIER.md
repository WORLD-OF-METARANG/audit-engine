# WORLD-OF-METARANG / `web-nextjs` (`REPO-012`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5a-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `2131b66eb100ab13ec20d700cb9f4d6a18d58bd3` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/web-nextjs` (`REPO-012`, `AGPL-3.0-only`) is the public multilingual SSR/ISR web portal of the **WORLD-OF-METARANG** ecosystem (`metarang.com`), engineered on Next.js `16.4.3` (App Router, `output: 'standalone'`), React `19.2.8`, TypeScript `5.9.3`, Tailwind CSS `4.3.3`, MUI v6, MapLibre GL `6.4.1`, and Three.js `0.185`. Across **871** tracked files (`67,774` non-test code LOC, `5,960` test LOC, **707** exported symbols, `31` localized App Router pages under `src/app/[lang]/`, `8` API Route Handlers, and `22` JSON-LD schemas validated via `@schemaorg-rs/wasm`), it delivers SEO-indexed citizen profiles, citizen levels, news/articles, education video academies, calendar events, whitepaper, and 3D model/video proxy endpoints backed by `179` automated Vitest + Playwright tests.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-012` · `WORLD-OF-METARANG/web-nextjs` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`nextjs-standalone-ssr-isr`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`85%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `2131b66eb100ab13ec20d700cb9f4d6a18d58bd3` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **871** tracked files (`0` `.pyc` binaries) · **67,774** non-test code LOC (**73,734** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **25** test file(s) (`5,960` LOC, **179** test cases) · 20 Vitest unit/integration suites (158 cases) + 5 Playwright E2E/SEO/a11y specs (21 cases) | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **707** indexed symbols across **452** non-test source/workflow modules | `code-graph/snapshots/repos/web-nextjs.symbols.json` |
| **Atomic-Lock Peers** | `shared-sdk`, `i18n-engine`, `ui-ux`, `core-microservices`, `admin-panel`, `sso-web`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `5243326621` (`repo:web-nextjs` — وب‌سایت و پرتال عمومی متارنگ (Next.js)) | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`2131b66eb100`) was indexed directly (`452` non-test modules, `707` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/google-rich-results-inspection.yml` | 26 | `workflow` | `Google Search Console Rich Results Inspection` |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `.github/workflows/nextjs-suites.yml` | 44 | `workflow` | `Next.js Quality, Isolated & Lighthouse Suites` |
| `next.config.js` | 201 | `js` | *(default / entrypoint)* |
| `src/app/[lang]/api/citizen/[id]/route.ts` | 37 | `ts` | `GET` |
| `src/app/[lang]/api/firstpage-video/[filename]/route.ts` | 104 | `ts` | `GET` |
| `src/app/[lang]/api/model/route.ts` | 468 | `ts` | `GET`, `OPTIONS` |
| `src/app/[lang]/api/sendEmail/route.ts` | 182 | `ts` | `runtime`, `POST` |
| `src/app/[lang]/api/webhook/route.ts` | 81 | `ts` | `runtime`, `POST` |
| `src/app/[lang]/layout.tsx` | 253 | `tsx` | `dynamicParams`, `LangLayout` |
| `src/app/[lang]/page.tsx` | 374 | `tsx` | `generateMetadata`, `LangPage` |
| `src/app/api/dev/webhook-inspector/route.ts` | 30 | `ts` | `runtime`, `dynamic`, `GET`, `DELETE` |
| `src/app/api/webhook/route.ts` | 81 | `ts` | `runtime`, `POST` |
| `src/middleware.ts` | 30 | `ts` | `middleware`, `config` |
| `src/schemas/json-ld/registry.ts` | 651 | `ts` | `JsonLdValue`, `JsonLdSchemaDefinition`, `JsonLdSchemaId`, `JsonLdValues`, `JsonLdRouteConfig`, `getJsonLdRouteConfig`, … (+5) |
| `src/components/features/levels/Sample3D.tsx` | 1211 | `tsx` | `Sample3D` |
| `src/components/utils/actions.js` | 1182 | `js` | `getApiBaseUrl`, `getAdminApiBaseUrl`, `getCurrentApiEnvironment`, `getTranslation`, `getLangArray`, `getMainFile`, … (+15) |
| `src/app/[lang]/citizens/[id]/summary/FeaturesMap.tsx` | 1034 | `tsx` | `FeaturesMap` |
| `src/components/utils/items.tsx` | 962 | `tsx` | `Items`, `ItemsENG`, `imageSources` |
| `src/components/utils/modals-content.js` | 942 | `js` | `Modals_fa`, `Modals_en`, `imageSources` |
| `src/components/templates/envent/EventList.tsx` | 910 | `tsx` | *(default / entrypoint)* |
| `src/components/templates/envent/Calendar.tsx` | 789 | `tsx` | `Calendar` |
| `src/app/[lang]/citizens/[id]/buildings/BuildingsList.tsx` | 768 | `tsx` | `BuildingsList` |
| `src/components/shared/sidebar/AllSideTab.jsx` | 703 | `jsx` | `SideBarContent` |
| `src/app/[lang]/citizens/[id]/summary/Map.tsx` | 685 | `tsx` | `MapMarkerItem`, `MapComponent` |
| `src/components/features/comments/CommentList.tsx` | 662 | `tsx` | *(default / entrypoint)* |
| `src/components/shared/MetarangCTA.tsx` | 653 | `tsx` | `AvalancheCTA` |
| `scripts/mock-api-server.mjs` | 625 | `mjs` | *(default / entrypoint)* |
| `src/components/shared/BreadCrumb.tsx` | 604 | `tsx` | `BreadCrumb` |
| `src/app/[lang]/news/categories/[category]/[slug]/page.tsx` | 594 | `tsx` | `dynamic`, `generateMetadata`, `dynamicParams`, `NewsPage` |
| `src/components/utils/articles.js` | 567 | `js` | `articles` |
| `src/components/templates/referral/invite-list.tsx` | 539 | `tsx` | `InviteList` |
| `src/components/templates/verion/versionList.tsx` | 531 | `tsx` | *(default / entrypoint)* |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Users["Global Citizens & Search Crawlers (7 Locales)"]
        BR["Browser / Mobile / Googlebot"]
    end

    subgraph Portal["web-nextjs (REPO-012 · Next.js 16.4.3 App Router · Standalone)"]
        MW["src/middleware.ts
Locale Guard & HM-ID Lowercase 301"]
        LYT["src/app/[lang]/layout.tsx
Dark Mode · Fonts · VPNDetector · Shell"]
        SSR["31 Localized SSR/ISR Pages
Citizens · Levels · News · Articles · Education · Calendar"]
        JSONLD["22 Schema.org JSON-LD Schemas
src/schemas/json-ld/registry.ts (@schemaorg-rs/wasm)"]
        API["8 Next.js API Route Handlers
/api/webhook · /api/model · /api/citizen/[id] · /api/sendEmail"]
    end

    subgraph Upstream["MetaRang Backend & Edge Mesh"]
        CORE["core-microservices
api.metarang.com"]
        ADM["admin-panel
admin.metarang.com (Translations & CMS)"]
        S3["Object Storage
s3.metarang.com (Videos & Media)"]
        SSO["sso-web / sso-core
accounts.irpsc.com (Time-Tunnel)"]
    end

    BR --> MW --> LYT --> SSR
    SSR --> JSONLD
    SSR --> CORE
    LYT --> ADM
    API --> CORE
    API --> S3
    SSR -. "Outbound Link (PKCE Pending)" .-> SSO
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Client as Browser / Crawler
    participant MW as src/middleware.ts
    participant Layout as [lang]/layout.tsx (RSC)
    participant Admin as admin.metarang.com
    participant Core as api.metarang.com
    participant Schema as JsonLdScript (@schemaorg-rs)

    Client->>MW: GET /fa/citizens/HM-2000001
    MW-->>Client: 301 Redirect -> /fa/citizens/hm-2000001 (canonical lowercase)
    Client->>Layout: GET /fa/citizens/hm-2000001
    Layout->>Admin: getLangArray() + getMainFile(langData)
    Admin-->>Layout: Active locale metadata & dictionary JSON
    Layout->>Core: getUserData("hm-2000001")
    Core-->>Layout: Citizen profile, properties & level payload
    Layout->>Schema: Serialize Schema.org ProfilePage + Person JSON-LD
    Layout-->>Client: Hydrated Dark-Mode SSR HTML + JSON-LD + Streaming Suspense
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `app_router_pages` | `31` |
| `api_route_handlers` | `8` |
| `json_ld_schemas_count` | `22` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed; accounts.irpsc.com is static outbound link in src/components/utils/items.tsx:944)` |
| `i18n_parity` | `Runtime Admin API dictionary fetch + local fa/en fallback; MOCK_ACTIVE_LANGUAGES=fa,en,ar,ru,zh (5/7 locales; tr & ja omitted from .env.example)` |
| `dark_mode_and_rtl` | `html className='dark' default (src/app/[lang]/layout.tsx:114); dir={langData.direction} placed on <main> (line 149) instead of <html>` |
| `security_headers_csp` | `NONE configured in next.config.js:83-140; /lang/:path* exposes Access-Control-Allow-Origin: *; remotePatterns permits plaintext http://` |
| `bale_working_group_chat_id` | `5243326621 (repo:web-nextjs in github-bale-router/kv-seed.json:73-78)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-WN-01** | **CRITICAL** | `src/app/api/dev/webhook-inspector/route.ts:7-30 & src/lib/webhook-inspector/auth.ts:5-28` | Unauthenticated dev webhook inspector API: `GET` and `DELETE /api/dev/webhook-inspector` only verify `WEBHOOK_INSPECTOR_ENABLED === 'true'` and NEVER invoke `isWebhookInspectorAdmin(request)` from `src/lib/webhook-inspector/auth.ts`, contradicting `.env.example` and exposing up to 150 captured webhook payloads/headers to any anonymous caller whenever enabled. |
| **SEC-WN-02** | **HIGH** | `next.config.js:83-140,172-192` | Zero HTTP security headers configured (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`); `/lang/:path*` sets wildcard `Access-Control-Allow-Origin: *`; `images.remotePatterns` permits plaintext `http://` hosts (`api.metarang.com`, `admin.metarang.com`, `rgb.irpsc.com`, `localhost`). |
| **SEC-WN-03** | **HIGH** | `src/app/[lang]/api/webhook/route.ts:12-17,53 & src/app/api/webhook/route.ts:12-17,53` | Duplicate webhook handlers compare plaintext `x-webhook-secret` with non-constant-time `!==`, log raw payloads with `console.log`, and leave `CACHE_INVALIDATION_HMAC_SECRET` / `INTERNAL_SERVICE_KEY` (declared in `.env.example`) unimplemented with zero HMAC-SHA256 verification. |
| **SEC-WN-04** | **HIGH** | `src/components/features/categories/DashboardHeaderModule.tsx:18,31; SectionTimer.tsx:183; versionContent.tsx:12; versionList.tsx:491; Accordion.tsx:42; EducationCategoriesCard.tsx:156; RondCard.tsx:135,172,186` | 20+ `dangerouslySetInnerHTML` sinks render backend/CMS HTML directly without `sanitizeHtml()` (only `ModalCard.tsx`, `ProfileAbout.tsx`, and `detailsReadMore.tsx` sanitize), creating stored XSS exposure if upstream CMS/API content is compromised. |
| **SEC-WN-05** | **MEDIUM** | `.github/workflows/metarang-core.yml:35-56; src/app/[lang]/layout.tsx:113-149; .env.example` | `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]` (risking Gemini 429 collisions); `dir={langData.direction}` sits on `<main>` instead of `<html>`; `MOCK_ACTIVE_LANGUAGES` covers 5/7 locales (`tr,ja` missing); `@world-of-metarang/shared-sdk` has 0 adoption. |

**Governance & Zero-Override Posture:** Stage `stage5a-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-WN-01 (MEDIUM)** — `package.json`: Overlapping UI/slider/animation stacks (`@mui/material` + `@emotion/*` + Tailwind CSS 4 + `swiper` + `slick-carousel` + `react-slick` + `keen-slider` + `embla-carousel-react` + `gsap` + `motion` + `lottie-react` + `atropos`) inflate client JS bundle size and complicate Core Web Vitals at 100M+ traffic.
- **DEBT-WN-01 (MEDIUM)** — `src/app/[lang]/api/webhook/route.ts & src/app/api/webhook/route.ts`: 100% duplicated 82-LOC webhook handlers and dual `.env.example` / `env.example` + `LICENSE` / `LICENSE.txt` root files create maintenance drift.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-WN-01-LOCK-INSPECTOR-AND-HMAC` | `WORLD-OF-METARANG/web-nextjs` | Enforce `isWebhookInspectorAdmin(request)` on `GET`/`DELETE /api/dev/webhook-inspector`, consolidate duplicate webhook routes, verify HMAC-SHA256 (`CACHE_INVALIDATION_HMAC_SECRET`) via `crypto.timingSafeEqual`, and redact secrets from captured observations. | `npm run test:unit -- src/app/[lang]/api/webhook/route.test.ts src/lib/webhook-inspector/store.test.ts && npm run typecheck` |
| **P0** | `MR-WN-02-CSP-AND-XSS-SANITIZATION` | `WORLD-OF-METARANG/web-nextjs` | Add strict `Content-Security-Policy`, `HSTS`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` in `next.config.js`, remove plaintext `http://` `remotePatterns`, and route all 20+ `dangerouslySetInnerHTML` sinks through a single DOMPurify/HTML sanitizer. | `npm run lint && npm run test:unit && npm run build` |
| **P1** | `MR-WN-03-CI-QUEUE-AND-7LANG-HTML-DIR` | `WORLD-OF-METARANG/web-nextjs + i18n-engine` | Set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`, move `dir={langData.direction}` onto `<html lang={lang} dir={langData.direction}>` in `src/app/[lang]/layout.tsx`, and expand `MOCK_ACTIVE_LANGUAGES` to all 7 official locales (`fa,en,ar,ru,zh,tr,ja`). | `npm run test:unit -- src/middleware.test.ts && npm run typecheck` |
| **P1** | `MR-WN-04-SHARED-SDK-SSO-INTEGRATION` | `WORLD-OF-METARANG/web-nextjs + shared-sdk` | Adopt `@world-of-metarang/shared-sdk` (`./i18n`, `./sso`, `./contracts`) for `I18N_BUNDLE_SHA256` verification, `isValidCitizenId()`, and Time-Tunnel OAuth 2.1 + PKCE sign-in buttons instead of hardcoded links. | `npm run typecheck && npm run test:unit && npm run build` |
| **P2** | `MR-WN-05-CAROUSEL-UI-CONSOLIDATION` | `WORLD-OF-METARANG/web-nextjs + ui-ux` | Consolidate 4 redundant carousel libraries (`swiper`, `react-slick`, `keen-slider`, `embla-carousel-react`) to a single tree-shaken primitive aligned with `ui-ux` tokens and remove duplicate root `env.example` / `LICENSE.txt`. | `ANALYZE=true npm run build && npm run test:unit` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/web-nextjs`** (`REPO-012` با مجوز `GNU AGPL-3.0`) پرتال عمومی چندزبانه و مبتنی بر SSR/ISR زیست‌بوم **متاورس رنگ (متارنگ)** روی دامنه `metarang.com` است که با Next.js `16.4.3` (معماری App Router و خروجی `standalone`)، React `19.2.8`، TypeScript `5.9.3`، Tailwind CSS `4.3.3`، MUI v6، MapLibre GL `6.4.1` و Three.js `0.185` ساخته شده است. این مخزن شامل **۸۷۱** فایل ثبت‌شده (`۶۷٬۷۷۴` خط کد غیرتستی، `۵٬۹۶۰` خط تست، **۷۰۷** نماد صادرشده، `۳۱` صفحه بومی‌سازی‌شده زیر `src/app/[lang]/`، `۸` مسیر API، `۲۲` اسکیمای JSON-LD با اعتبارسنج `@schemaorg-rs/wasm` و `۱۷۹` آزمون خودکار Vitest و Playwright) برای صفحات شهروندان، سطوح شهروندی، اخبار، مقالات، آموزش، تقویم و وایت‌پیپر است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-012` · `WORLD-OF-METARANG/web-nextjs` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`nextjs-standalone-ssr-isr`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`85%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `2131b66eb100ab13ec20d700cb9f4d6a18d58bd3` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **871** فایل (`67,774` خط کد، `179` آزمون خودکار، `707` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `5243326621` (`repo:web-nextjs`) | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `shared-sdk`, `i18n-engine`, `ui-ux`, `core-microservices`, `admin-panel`, `sso-web`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای App Router / SPA، کانتکست‌ها، هدرهای امنیتی و ورک‌فلوهای مخزن `web-nextjs` روی کامیت `2131b66eb100` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/web-nextjs.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی (`core-microservices`، `sso-core`، `admin-panel` و `shared-sdk`) را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-WN-01 (CRITICAL)** — `src/app/api/dev/webhook-inspector/route.ts:7-30 & src/lib/webhook-inspector/auth.ts:5-28`: Unauthenticated dev webhook inspector API: `GET` and `DELETE /api/dev/webhook-inspector` only verify `WEBHOOK_INSPECTOR_ENABLED === 'true'` and NEVER invoke `isWebhookInspectorAdmin(request)` from `src/lib/webhook-inspector/auth.ts`, contradicting `.env.example` and exposing up to 150 captured webhook payloads/headers to any anonymous caller whenever enabled.
2. **SEC-WN-02 (HIGH)** — `next.config.js:83-140,172-192`: Zero HTTP security headers configured (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`); `/lang/:path*` sets wildcard `Access-Control-Allow-Origin: *`; `images.remotePatterns` permits plaintext `http://` hosts (`api.metarang.com`, `admin.metarang.com`, `rgb.irpsc.com`, `localhost`).
3. **SEC-WN-03 (HIGH)** — `src/app/[lang]/api/webhook/route.ts:12-17,53 & src/app/api/webhook/route.ts:12-17,53`: Duplicate webhook handlers compare plaintext `x-webhook-secret` with non-constant-time `!==`, log raw payloads with `console.log`, and leave `CACHE_INVALIDATION_HMAC_SECRET` / `INTERNAL_SERVICE_KEY` (declared in `.env.example`) unimplemented with zero HMAC-SHA256 verification.
4. **SEC-WN-04 (HIGH)** — `src/components/features/categories/DashboardHeaderModule.tsx:18,31; SectionTimer.tsx:183; versionContent.tsx:12; versionList.tsx:491; Accordion.tsx:42; EducationCategoriesCard.tsx:156; RondCard.tsx:135,172,186`: 20+ `dangerouslySetInnerHTML` sinks render backend/CMS HTML directly without `sanitizeHtml()` (only `ModalCard.tsx`, `ProfileAbout.tsx`, and `detailsReadMore.tsx` sanitize), creating stored XSS exposure if upstream CMS/API content is compromised.
5. **SEC-WN-05 (MEDIUM)** — `.github/workflows/metarang-core.yml:35-56; src/app/[lang]/layout.tsx:113-149; .env.example`: `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]` (risking Gemini 429 collisions); `dir={langData.direction}` sits on `<main>` instead of `<html>`; `MOCK_ACTIVE_LANGUAGES` covers 5/7 locales (`tr,ja` missing); `@world-of-metarang/shared-sdk` has 0 adoption.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`179` آزمون در برابر سطح بحرانیت `Tier-1-Mission-Critical`) و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-WN-01-LOCK-INSPECTOR-AND-HMAC` | `MR-NEXT-QA-05-SEC` | Enforce `isWebhookInspectorAdmin(request)` on `GET`/`DELETE /api/dev/webhook-inspector`, consolidate duplicate webhook routes, verify HMAC-SHA256 (`CACHE_INVALIDATION_HMAC_SECRET`) via `crypto.timingSafeEqual`, and redact secrets from captured observations. | `npm run test:unit -- src/app/[lang]/api/webhook/route.test.ts src/lib/webhook-inspector/store.test.ts && npm run typecheck` |
| **P0** | `MR-WN-02-CSP-AND-XSS-SANITIZATION` | `MR-NEXT-QA-05-SEC` | Add strict `Content-Security-Policy`, `HSTS`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` in `next.config.js`, remove plaintext `http://` `remotePatterns`, and route all 20+ `dangerouslySetInnerHTML` sinks through a single DOMPurify/HTML sanitizer. | `npm run lint && npm run test:unit && npm run build` |
| **P1** | `MR-WN-03-CI-QUEUE-AND-7LANG-HTML-DIR` | `MR-ALN-10-NEXT` | Set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`, move `dir={langData.direction}` onto `<html lang={lang} dir={langData.direction}>` in `src/app/[lang]/layout.tsx`, and expand `MOCK_ACTIVE_LANGUAGES` to all 7 official locales (`fa,en,ar,ru,zh,tr,ja`). | `npm run test:unit -- src/middleware.test.ts && npm run typecheck` |
| **P1** | `MR-WN-04-SHARED-SDK-SSO-INTEGRATION` | `MR-ALN-10-NEXT` | Adopt `@world-of-metarang/shared-sdk` (`./i18n`, `./sso`, `./contracts`) for `I18N_BUNDLE_SHA256` verification, `isValidCitizenId()`, and Time-Tunnel OAuth 2.1 + PKCE sign-in buttons instead of hardcoded links. | `npm run typecheck && npm run test:unit && npm run build` |
| **P2** | `MR-WN-05-CAROUSEL-UI-CONSOLIDATION` | `MR-NEXT-QA-03-PPR` | Consolidate 4 redundant carousel libraries (`swiper`, `react-slick`, `keen-slider`, `embla-carousel-react`) to a single tree-shaken primitive aligned with `ui-ux` tokens and remove duplicate root `env.example` / `LICENSE.txt`. | `ANALYZE=true npm run build && npm run test:unit` |

</div>
