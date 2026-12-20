# WORLD-OF-METARANG / `app-reactjs` (`REPO-013`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5a-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `87e3b0572173d32959a24dd37bfa6c1c478a9098` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/app-reactjs` (`REPO-013`, `metaverse-rang@1.1.119`, `AGPL-3.0-only`) is the interactive citizen metaverse web application (`world.metarang.com`), built as a React `19.0.0` + Vite `7.3.1` SPA served via Nginx (`nginx.conf`, `dockerfile`). Spanning **509** tracked files (`38,355` JS/JSX LOC across `325` `.jsx` and `33` `.js` files, **190** exported symbols, `12` nested React Context providers in `src/App.jsx`, `15` feature page domains in `src/pages/`), it powers the interactive 2D/3D MapLibre GL + Three.js (`@react-three/fiber`, `react-three-map`) real-estate parcel explorer, live Socket.IO `4.8.3` updates (`ws.metarang.com`), citizen profiles, dynasties, VOD documents, KYC verification, marketplace store, hour-meter profits, and MetaMask/WalletConnect wallet linking.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-013` · `WORLD-OF-METARANG/app-reactjs` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`vite-spa-nginx-container`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`83%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `87e3b0572173d32959a24dd37bfa6c1c478a9098` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **509** tracked files (`0` `.pyc` binaries) · **38,355** non-test code LOC (**38,355** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **0** test file(s) (`0` LOC, **0** test cases) · 0 automated unit or E2E tests (no test script in package.json; static lint/knip/jscpd only) | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **190** indexed symbols across **359** non-test source/workflow modules | `code-graph/snapshots/repos/app-reactjs.symbols.json` |
| **Atomic-Lock Peers** | `shared-sdk`, `core-microservices`, `sso-web`, `sso-core`, `i18n-engine`, `ui-ux`, `map-api`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `5619503559` (`repo:app-reactjs` — اپلیکیشن اصلی شهروندان متارنگ (ReactJS)) | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`87e3b0572173`) was indexed directly (`359` non-test modules, `190` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `src/App.jsx` | 85 | `jsx` | *(default / entrypoint)* |
| `src/hooks/useAuth.js` | 171 | `js` | `useAuth` |
| `src/hooks/useRequest.js` | 103 | `js` | `BASE_URL`, `useRequest` |
| `src/hooks/useWalletLink.js` | 134 | `js` | *(default / entrypoint)* |
| `src/i18n/i18n.js` | 117 | `js` | `getLanguagesMeta`, `subscribeLanguagesMeta` |
| `src/layouts/map/Routers.jsx` | 353 | `jsx` | `Routers` |
| `src/main.jsx` | 21 | `jsx` | *(default / entrypoint)* |
| `src/middleware/AuthMiddleware.jsx` | 159 | `jsx` | *(default / entrypoint)* |
| `src/services/socket.js` | 148 | `js` | `connectSocket`, `connectPublicSocket`, `onSocketEvent` |
| `vite.config.js` | 31 | `js` | *(default / entrypoint)* |
| `src/services/Utility/index.jsx` | 610 | `jsx` | `SanitizeHTML`, `ConvertJalali`, `TimeAgo`, `parseServerDate`, `GetTimeElapsed`, `formatNumber`, … (+24) |
| `src/components/GenericList/GenericList.jsx` | 600 | `jsx` | `filterListRows` |
| `src/pages/Documents/Tabs/writeWodTab/SelectInputs.jsx` | 574 | `jsx` | `options` |
| `src/components/FileUploader/FileUploader.jsx` | 468 | `jsx` | *(default / entrypoint)* |
| `src/pages/Profile/Tabs/dynasty/dynasty-members/CitizenCard.jsx` | 397 | `jsx` | *(default / entrypoint)* |
| `src/pages/AccountSecurity/SecondStep.jsx` | 354 | `jsx` | *(default / entrypoint)* |
| `src/pages/Profile/Tabs/property-tab/houses/Houses.jsx` | 354 | `jsx` | *(default / entrypoint)* |
| `src/pages/Settings/Tabs/account-tab/ChangeCard.jsx` | 348 | `jsx` | *(default / entrypoint)* |
| `src/pages/HourMeterProfit/components/ProfitView.jsx` | 338 | `jsx` | *(default / entrypoint)* |
| `src/pages/Feature/Tabs/PropertyConstruction/Tabs/components/AngleControl.jsx` | 328 | `jsx` | *(default / entrypoint)* |
| `src/pages/Profile/Tabs/transactions-tab/PrintModal.jsx` | 323 | `jsx` | *(default / entrypoint)* |
| `src/pages/Verification/Tabs/identity-tab/VideoRecord.jsx` | 323 | `jsx` | *(default / entrypoint)* |
| `src/pages/Challenges/challenge/questions/Questions.jsx` | 321 | `jsx` | *(default / entrypoint)* |
| `src/layouts/map/MapPolygons.jsx` | 312 | `jsx` | *(default / entrypoint)* |
| `src/pages/Profile/Tabs/total-tab/Slider.jsx` | 302 | `jsx` | `Slider` |
| `src/components/Button.jsx` | 301 | `jsx` | *(default / entrypoint)* |
| `src/components/IsicCode/TagsSelect.jsx` | 300 | `jsx` | *(default / entrypoint)* |
| `src/layouts/menu/Profile.jsx` | 296 | `jsx` | *(default / entrypoint)* |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Citizen["MetaRang Citizen Browser"]
        UI["React 19 + Vite 7 SPA
12 Context Providers · 15 Feature Domains"]
        MAP["2D/3D Parcel Engine
MapLibre GL 6.9 + Three.js / R3F + react-three-map"]
        W3["Wallet Adapter
MetaMask + WalletConnect v2.26 (Chain 1 -> 42161 Target)"]
    end

    subgraph Edge["Nginx Static Container (nginx.conf)"]
        NGX["Port 80 SPA Fallback
/assets immutable · /llms.txt · /.well-known/ard.json"]
    end

    subgraph Mesh["MetaRang Backend Services"]
        API["core-microservices
https://api.metarang.com/api/"]
        WS["websocket-gateway
wss://ws.metarang.com/socket.io/"]
        ADM["admin-panel
admin.metarang.com/api/translations"]
        SSO["sso-web / sso-core
accounts.irpsc.com (auth/redirect)"]
    end

    NGX --> UI
    UI --> MAP
    UI --> W3
    UI -->|"Bearer (localStorage)"| API
    UI <-->|"Socket.IO v4"| WS
    UI -->|"i18next cache"| ADM
    UI -. "Legacy ?token= Callback" .-> SSO
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant User as Citizen Browser
    participant AuthMW as AuthMiddleware.jsx
    participant Hook as useAuth.js / useRequest.js
    participant Core as api.metarang.com
    participant WS as ws.metarang.com (Socket.IO)
    participant Wallet as MetaMask / WalletConnect

    User->>Hook: Click Sign In -> GET auth/redirect?redirect_to=origin
    Hook-->>User: Redirect to Central SSO (accounts.irpsc.com)
    User->>AuthMW: Return to SPA with ?token=...&expires_at=...
    AuthMW->>AuthMW: Strip URL params (history.replaceState) & save localStorage['user']
    AuthMW->>Core: POST auth/me + GET user/wallet (Bearer token)
    Core-->>AuthMW: Citizen Profile + Wallet Balances
    AuthMW->>WS: Upgrade connectSocket(token) from public rooms to user:{id}
    User->>Wallet: Link Wallet -> GET wallet/link/nonce -> personal_sign -> POST wallet/link
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `react_context_providers` | `12` |
| `feature_page_domains` | `15` |
| `realtime_transport` | `Socket.IO v4 (src/services/socket.js -> wss://ws.metarang.com / dev-ws.metarang.com; public rooms pre-login, Sanctum bearer upgrade post-login)` |
| `sso_auth_flow` | `Legacy query-param token handoff (?token=...&expires_at=...) stripped via history.replaceState (src/middleware/AuthMiddleware.jsx:9-25) -> localStorage['user'] -> Bearer header; NO OAuth 2.1/PKCE` |
| `web3_wallet_flow` | `window.ethereum personal_sign + @walletconnect/ethereum-provider v2.26.0 (src/hooks/useWalletLink.js:14-15 hardcoded projectId & CHAIN_IDS=[1], NOT Arbitrum 42161)` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed)` |
| `i18n_and_theme` | `i18next custom backend fetching https://admin.metarang.com/api/translations?active=true into localStorage; ThemeProviderContext defaults to 'light' (ThemeContext.jsx:17); index.html sets lang='fa' dir='rtl'` |
| `security_headers_csp` | `NONE configured in nginx.conf:1-65 (port 80 plain HTTP, zero CSP/HSTS/X-Frame-Options/nosniff)` |
| `bale_working_group_chat_id` | `5619503559 (repo:app-reactjs in github-bale-router/kv-seed.json:67-72)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-AR-01** | **CRITICAL** | `src/middleware/AuthMiddleware.jsx:9-25; src/hooks/useAuth.js:119; src/hooks/useRequest.js:62-66` | Bearer tokens are accepted via URL query string (`?token=...&expires_at=...`), leaking credentials into browser history, Referer headers, and proxy logs before `history.replaceState`, and stored in plaintext `localStorage['user']` (vulnerable to any XSS) instead of OAuth 2.1 Authorization Code + PKCE (`shared-sdk/sso`) with HttpOnly cookies. |
| **SEC-AR-02** | **HIGH** | `src/hooks/useRequest.js:10-13 & src/hooks/useWalletLink.js:14-15` | `DEV_BASE_URL` and `PROD_BASE_URL` both hardcode `'https://api.metarang.com/api/'` (routing dev/staging sessions directly to production API); `WALLETCONNECT_PROJECT_ID = '1592...e31d (redacted 32-hex WalletConnect projectId)'` is hardcoded in source; `CHAIN_IDS = [1]` targets Ethereum Mainnet instead of Arbitrum One (`42161`). |
| **SEC-AR-03** | **HIGH** | `nginx.conf:1-65` | Production Nginx container serves SPA on HTTP port 80 with zero HTTP security headers (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`), amplifying `localStorage` session token exposure. |
| **SEC-AR-04** | **HIGH** | `package.json & .github/workflows/metarang-core.yml:35-56` | Zero automated tests (`0` unit tests, `0` E2E specs, no `test` script in `package.json`) across `38,355` LOC of financial/real-estate/KYC citizen UI; `ai-spec-gate` omits `security-gate` from `needs:`. |
| **SEC-AR-05** | **MEDIUM** | `src/services/reducers/ThemeContext.jsx:17; index.html:7-10; src/layouts/map/Routers.jsx:265,327; package.json` | `ThemeProviderContext` defaults to `'light'` instead of MetaRang Dark-Mode baseline; `index.html:9` ships Persian placeholder `<meta description>`; `Routers.jsx` duplicates `<Route path='verification'>` at lines `265` and `327`; `jscpd` and `knip` sit in runtime `dependencies`; `@world-of-metarang/shared-sdk` has `0` adoption. |

**Governance & Zero-Override Posture:** Stage `stage5a-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-AR-01 (HIGH)** — `src/App.jsx:47-81 & package.json`: 12-deep nested React Context pyramid in `App.jsx` causes broad re-render cascades across MapLibre/Three.js scenes; Vite production build requires `--max-old-space-size=4096` (`package.json:build`) and bundles `three@0.159` + `maplibre-gl@6.9` + `@turf/turf` without manual chunk splitting.
- **DEBT-AR-01 (MEDIUM)** — `src/ & package.json`: 100% untyped JavaScript/JSX (`0` TypeScript files) despite `@types/react` in `devDependencies`; lowercase `dockerfile` and Windows-only `git-sync-dev.ps1` (`npm run sync`).

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AR-01-PKCE-SSO-AND-TOKEN-HARDENING` | `WORLD-OF-METARANG/app-reactjs + shared-sdk + sso-core` | Replace URL query `?token=` handoff (`AuthMiddleware.jsx:9-25`) and `localStorage['user']` bearer persistence with `@world-of-metarang/shared-sdk` (`TimeTunnelSsoClient` OAuth 2.1 + PKCE `S256`) and HttpOnly BFF/session cookie exchange. | `npm run lint && npm run build && npm test` |
| **P0** | `MR-AR-02-NGINX-CSP-AND-ENV-CONFIG` | `WORLD-OF-METARANG/app-reactjs` | Add strict CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` to `nginx.conf`; move `PROD_BASE_URL`, `DEV_BASE_URL`, `WALLETCONNECT_PROJECT_ID`, and Arbitrum chain ID (`42161`) into `import.meta.env.VITE_*` with `.env.example`. | `nginx -t -c $(pwd)/nginx.conf || npm run lint && npm run build` |
| **P0** | `MR-AR-03-VITEST-PLAYWRIGHT-TEST-SUITE` | `WORLD-OF-METARANG/app-reactjs` | Bootstrap Vitest + React Testing Library and Playwright smoke specs covering `AuthMiddleware`, `useAuth`, `useRequest`, `useWalletLink`, `socket.js`, and `Routers.jsx`, wire `npm test` in `package.json`, and fix `ai-spec-gate.needs: [governance, security-gate]`. | `npm run lint && npm test && npm run build` |
| **P1** | `MR-AR-04-DARK-DEFAULT-METADATA-AND-CLEANUP` | `WORLD-OF-METARANG/app-reactjs + i18n-engine` | Default `ThemeProviderContext` to `'dark'`, replace placeholder meta description in `index.html:9`, remove duplicate `<Route path='verification'>` in `Routers.jsx:327`, move `jscpd`/`knip` to `devDependencies`, and validate `i18n` bundles against `i18n-engine` `I18N_BUNDLE_SHA256`. | `npm run lint && npm run knip && npm run build` |
| **P2** | `MR-AR-05-TS-MIGRATION-AND-BUNDLE-CHUNKING` | `WORLD-OF-METARANG/app-reactjs + shared-sdk` | Adopt incremental TypeScript strict mode for `src/hooks/` and `src/services/`, split `maplibre-gl`/`three`/`@turf/turf` via Vite `rollupOptions.output.manualChunks`, and reduce 12-deep Context nesting via atomic store slices. | `npm run build` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/app-reactjs`** (`REPO-013`، بسته `metaverse-rang@1.1.119` با مجوز `GNU AGPL-3.0`) اپلیکیشن وب تعاملی شهروندان متارنگ (`world.metarang.com`) به صورت SPA روی React `19.0.0` و Vite `7.3.1` با سرور استاتیک Nginx است. این مخزن در **۵۰۹** فایل ثبت‌شده (`۳۸٬۳۵۵` خط کد JS/JSX شامل `۳۲۵` فایل `.jsx` و `۳۳` فایل `.js`، **۱۹۰** نماد صادرشده، `۱۲` لایه React Context در `src/App.jsx` و `۱۵` دامنه صفحه‌ای در `src/pages/`) نقشه تعاملی ۲بعدی و ۳بعدی املاک (MapLibre GL + Three.js / `@react-three/fiber`)، رویدادهای زنده Socket.IO (`ws.metarang.com`)، پروفایل، سلسله‌ها، اسناد VOD، احراز هویت KYC، فروشگاه و اتصال کیف‌پول MetaMask/WalletConnect را اجرا می‌کند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-013` · `WORLD-OF-METARANG/app-reactjs` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`vite-spa-nginx-container`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`83%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `87e3b0572173d32959a24dd37bfa6c1c478a9098` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **509** فایل (`38,355` خط کد، `0` آزمون خودکار، `190` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `5619503559` (`repo:app-reactjs`) | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `shared-sdk`, `core-microservices`, `sso-web`, `sso-core`, `i18n-engine`, `ui-ux`, `map-api`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای App Router / SPA، کانتکست‌ها، هدرهای امنیتی و ورک‌فلوهای مخزن `app-reactjs` روی کامیت `87e3b0572173` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/app-reactjs.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی (`core-microservices`، `sso-core`، `admin-panel` و `shared-sdk`) را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-AR-01 (CRITICAL)** — `src/middleware/AuthMiddleware.jsx:9-25; src/hooks/useAuth.js:119; src/hooks/useRequest.js:62-66`: Bearer tokens are accepted via URL query string (`?token=...&expires_at=...`), leaking credentials into browser history, Referer headers, and proxy logs before `history.replaceState`, and stored in plaintext `localStorage['user']` (vulnerable to any XSS) instead of OAuth 2.1 Authorization Code + PKCE (`shared-sdk/sso`) with HttpOnly cookies.
2. **SEC-AR-02 (HIGH)** — `src/hooks/useRequest.js:10-13 & src/hooks/useWalletLink.js:14-15`: `DEV_BASE_URL` and `PROD_BASE_URL` both hardcode `'https://api.metarang.com/api/'` (routing dev/staging sessions directly to production API); `WALLETCONNECT_PROJECT_ID = '1592...e31d (redacted 32-hex WalletConnect projectId)'` is hardcoded in source; `CHAIN_IDS = [1]` targets Ethereum Mainnet instead of Arbitrum One (`42161`).
3. **SEC-AR-03 (HIGH)** — `nginx.conf:1-65`: Production Nginx container serves SPA on HTTP port 80 with zero HTTP security headers (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`), amplifying `localStorage` session token exposure.
4. **SEC-AR-04 (HIGH)** — `package.json & .github/workflows/metarang-core.yml:35-56`: Zero automated tests (`0` unit tests, `0` E2E specs, no `test` script in `package.json`) across `38,355` LOC of financial/real-estate/KYC citizen UI; `ai-spec-gate` omits `security-gate` from `needs:`.
5. **SEC-AR-05 (MEDIUM)** — `src/services/reducers/ThemeContext.jsx:17; index.html:7-10; src/layouts/map/Routers.jsx:265,327; package.json`: `ThemeProviderContext` defaults to `'light'` instead of MetaRang Dark-Mode baseline; `index.html:9` ships Persian placeholder `<meta description>`; `Routers.jsx` duplicates `<Route path='verification'>` at lines `265` and `327`; `jscpd` and `knip` sit in runtime `dependencies`; `@world-of-metarang/shared-sdk` has `0` adoption.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`0` آزمون در برابر سطح بحرانیت `Tier-1-Mission-Critical`) و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-AR-01-PKCE-SSO-AND-TOKEN-HARDENING` | `MR-ALN-09-REACT` | Replace URL query `?token=` handoff (`AuthMiddleware.jsx:9-25`) and `localStorage['user']` bearer persistence with `@world-of-metarang/shared-sdk` (`TimeTunnelSsoClient` OAuth 2.1 + PKCE `S256`) and HttpOnly BFF/session cookie exchange. | `npm run lint && npm run build && npm test` |
| **P0** | `MR-AR-02-NGINX-CSP-AND-ENV-CONFIG` | `MR-ALN-09-REACT` | Add strict CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` to `nginx.conf`; move `PROD_BASE_URL`, `DEV_BASE_URL`, `WALLETCONNECT_PROJECT_ID`, and Arbitrum chain ID (`42161`) into `import.meta.env.VITE_*` with `.env.example`. | `nginx -t -c $(pwd)/nginx.conf || npm run lint && npm run build` |
| **P0** | `MR-AR-03-VITEST-PLAYWRIGHT-TEST-SUITE` | `EP-01-FE` | Bootstrap Vitest + React Testing Library and Playwright smoke specs covering `AuthMiddleware`, `useAuth`, `useRequest`, `useWalletLink`, `socket.js`, and `Routers.jsx`, wire `npm test` in `package.json`, and fix `ai-spec-gate.needs: [governance, security-gate]`. | `npm run lint && npm test && npm run build` |
| **P1** | `MR-AR-04-DARK-DEFAULT-METADATA-AND-CLEANUP` | `MR-ALN-09-REACT` | Default `ThemeProviderContext` to `'dark'`, replace placeholder meta description in `index.html:9`, remove duplicate `<Route path='verification'>` in `Routers.jsx:327`, move `jscpd`/`knip` to `devDependencies`, and validate `i18n` bundles against `i18n-engine` `I18N_BUNDLE_SHA256`. | `npm run lint && npm run knip && npm run build` |
| **P2** | `MR-AR-05-TS-MIGRATION-AND-BUNDLE-CHUNKING` | `EP-01-FE` | Adopt incremental TypeScript strict mode for `src/hooks/` and `src/services/`, split `maplibre-gl`/`three`/`@turf/turf` via Vite `rollupOptions.output.manualChunks`, and reduce 12-deep Context nesting via atomic store slices. | `npm run build` |

</div>
