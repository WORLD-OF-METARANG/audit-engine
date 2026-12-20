# WORLD-OF-METARANG / `sso-web` (`REPO-014`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage5a-portals` (`MR-README-00-INTEL-MESH` / `MR-README-02-WAVE2`)  
> **Baseline Commit SHA:** `24f44ac2864a242b66cfdb33eba5234284b0e704` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/sso-web` (`REPO-014`, `paradise-sso-web@0.1.0`, `AGPL-3.0-only`) is the **Time-Tunnel (`تونل زمان`)** centralized Single Sign-On frontend (`accounts.irpsc.com`) fronting the Go `sso-core` identity provider. Engineered cleanly in **113** tracked files (`4,256` TypeScript/TSX LOC, `724` Playwright E2E test LOC across `11` spec files / `23` cases, **63** exported symbols), it runs Next.js `16.4.6` (`output: 'standalone'`) with a strict same-origin BFF proxy (`src/proxy.ts` rewriting `/api/*`, `/oauth/*`, `/web3/*`, `/sanctum/csrf-cookie`, and auth actions to validated `API_ORIGIN` with fail-closed HTTP `503`), HttpOnly session cookies (`credentials: 'same-origin'`), zero `dangerouslySetInnerHTML`, registered OAuth redirect URI validation (`src/features/auth/oauth-consent.tsx`), and MetaMask/WalletConnect Web3 login.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-014` · `WORLD-OF-METARANG/sso-web` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (`nextjs-standalone-bff-proxy`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`91%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `24f44ac2864a242b66cfdb33eba5234284b0e704` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **113** tracked files (`0` `.pyc` binaries) · **4,256** non-test code LOC (**4,980** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **12** test file(s) (`724` LOC, **23** test cases) · 11 Playwright E2E spec files + global-setup.ts (23 real backend integration test cases against Go sso-core; 0 unit tests) | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **63** indexed symbols across **49** non-test source/workflow modules | `code-graph/snapshots/repos/sso-web.symbols.json` |
| **Atomic-Lock Peers** | `sso-core`, `shared-sdk`, `web-nextjs`, `app-reactjs`, `i18n-engine`, `ui-ux`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `5893559597` (`repo:sso-web` — رابط کاربری سامانه تونل زمان (SSO Web)) | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`24f44ac2864a`) was indexed directly (`49` non-test modules, `63` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `next.config.ts` | 38 | `ts` | *(default / entrypoint)* |
| `src/app/account/page.tsx` | 13 | `tsx` | `Page` |
| `src/app/authorize/page.tsx` | 5 | `tsx` | `AuthorizePage` |
| `src/app/layout.tsx` | 22 | `tsx` | `metadata`, `RootLayout` |
| `src/app/login/page.tsx` | 10 | `tsx` | `metadata`, `Page` |
| `src/app/personal-info/page.tsx` | 10 | `tsx` | `Page` |
| `src/app/register/page.tsx` | 9 | `tsx` | `Page` |
| `src/components/auth/session-provider.tsx` | 63 | `tsx` | `SessionProvider`, `useSession` |
| `src/features/auth/oauth-consent.tsx` | 122 | `tsx` | `OAuthConsent` |
| `src/lib/api.ts` | 100 | `ts` | `User`, `PersonalInfo`, `ApiError`, `apiForm`, `api`, `message` |
| `src/lib/navigation.ts` | 18 | `ts` | `verificationTarget` |
| `src/lib/wallet.ts` | 27 | `ts` | `WalletKind`, `authenticateWallet` |
| `src/proxy.ts` | 49 | `ts` | `proxy`, `config` |
| `src/components/layout/legacy-header.tsx` | 722 | `tsx` | `LegacyHeader` |
| `src/features/auth/auth-form.tsx` | 459 | `tsx` | `AuthForm` |
| `src/features/profile/personal-info-form.tsx` | 281 | `tsx` | `PersonalInfoForm` |
| `src/components/layout/footer-details.tsx` | 142 | `tsx` | `FooterDetails` |
| `src/features/account/account-form.tsx` | 138 | `tsx` | `AccountForm` |
| `src/features/auth/verify-email.tsx` | 121 | `tsx` | `VerifyEmail` |
| `src/features/account/dashboard.tsx` | 114 | `tsx` | `Dashboard` |
| `src/components/layout/app-shell.tsx` | 111 | `tsx` | `AppShell` |
| `src/features/auth/registration-validation.ts` | 96 | `ts` | `RegistrationValues`, `passwordRules`, `emailError`, `loginErrors`, `registrationErrors` |
| `src/components/layout/session-controls.tsx` | 69 | `tsx` | `AccountMenu`, `SessionControl` |
| `src/features/account/avatar-form.tsx` | 68 | `tsx` | `AvatarForm` |
| `src/lib/persian-messages.ts` | 54 | `ts` | `persianMessage`, `errorMessage`, `responseMessage` |
| `playwright.config.ts` | 51 | `ts` | *(default / entrypoint)* |
| `src/components/auth/require-session.tsx` | 51 | `tsx` | `RequireSession` |
| `src/features/auth/wallet-options.tsx` | 44 | `tsx` | `WalletOptions` |
| `src/components/ui/field.tsx` | 41 | `tsx` | `Field` |
| `src/features/auth/password-checklist.tsx` | 35 | `tsx` | `PasswordChecklist` |
| `src/app/page.tsx` | 32 | `tsx` | `Page` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Client["Citizen / Relying-Party Browser (RP -> Time-Tunnel)"]
        AUTH["Next.js 16.4.6 App Router UI
/login · /register · /authorize · /account · /personal-info"]
        SESS["SessionProvider
Same-Origin HttpOnly Cookie Fetch (/api/*)"]
        WAL["Wallet Adapter (src/lib/wallet.ts)
MetaMask + WalletConnect v2.26"]
    end

    subgraph BFF["Same-Origin BFF Boundary (src/proxy.ts)"]
        PRX["Strict API_ORIGIN Validator
Fail-Closed HTTP 503 · Rewrites /api, /oauth, /web3, /sanctum"]
        HDR["Security Headers (next.config.ts)
X-Frame-Options: DENY · nosniff · HSTS · Partial CSP"]
    end

    subgraph CoreIdP["Backend Identity Provider & Ecosystem RPs"]
        SSOC["sso-core (Go OAuth 2.1 / PKCE IdP)
API_ORIGIN (127.0.0.1:8080 / internal)"]
        RPS["Relying Parties
web-nextjs · app-reactjs · shop-3d-web · faqhub-web"]
    end

    AUTH --> SESS --> PRX --> SSOC
    AUTH --> WAL --> PRX
    HDR -. "Wraps All Responses" .-> AUTH
    RPS <-->|"OAuth 2.1 + PKCE Redirects"| AUTH
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant RP as Relying Party (web-nextjs / app-reactjs)
    participant Browser as Citizen Browser
    participant Proxy as sso-web (src/proxy.ts BFF)
    participant Consent as OAuthConsent (oauth-consent.tsx)
    participant IdP as sso-core (Go OAuth 2.1 Backend)

    RP->>Browser: Redirect -> /oauth/authorize?client_id=...&code_challenge=...&code_challenge_method=S256
    Browser->>Proxy: GET /oauth/authorize (proxied to API_ORIGIN)
    Proxy->>IdP: Forward OAuth 2.1 PKCE Authorization Request
    IdP-->>Browser: Redirect -> /login?return_to=/oauth/authorize?... (or /authorize if authenticated)
    Browser->>Proxy: POST /login (Email/Password or Web3 /web3/verify)
    Proxy->>IdP: Authenticate & issue HttpOnly Session Cookie
    Browser->>Consent: GET /authorize -> GET /api/oauth/consent
    Consent->>Proxy: POST /api/oauth/consent { auth_token, approve: true }
    Proxy->>IdP: Mint single-use OAuth authorization code
    IdP-->>Consent: { redirect: "https://<rp>/callback?code=...&state=..." }
    Consent->>Consent: Verify origin+pathname ∈ consent.client.redirect_uris
    Consent-->>RP: window.location.assign(target.href)
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `app_router_pages` | `13` |
| `bff_proxy_boundary` | `src/proxy.ts (Next.js 16 proxy convention; validates strict HTTP(S) API_ORIGIN, fails closed 503 in prod, rewrites /api/*, /oauth/*, /web3/*, /sanctum/csrf-cookie, /storage/*, /email/verify/* & POST/PUT auth forms)` |
| `oauth_consent_security` | `src/features/auth/oauth-consent.tsx:37-51 validates backend redirect origin+pathname against consent.client.redirect_uris; src/lib/navigation.ts validates same-origin /oauth/authorize return_to` |
| `web3_wallet_auth` | `src/lib/wallet.ts (MetaMask injected + WalletConnect v2.26.0 chains:[1] -> /web3/nonce -> personal_sign hex -> POST /web3/verify or /web3/link)` |
| `security_headers_csp` | `next.config.ts:12-36 sets X-Content-Type-Options: nosniff, X-Frame-Options: DENY, Referrer-Policy, X-Permitted-Cross-Domain-Policies: none, conditional HSTS, and partial CSP (base-uri 'self'; object-src 'none'; frame-ancestors 'none' — missing default-src/script-src/connect-src)` |
| `i18n_and_theme` | `Persian-only hardcoded UI (html lang='fa' dir='rtl' in src/app/layout.tsx:14, src/lib/persian-messages.ts); Light-Mode default in app-shell.tsx:29-30 (dark toggle stored in localStorage['dark-mode'])` |
| `shared_sdk_adoption` | `0 imports (@world-of-metarang/shared-sdk not installed)` |
| `bale_working_group_chat_id` | `5893559597 (repo:sso-web in github-bale-router/kv-seed.json:79-84, shared with sso-core)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-SW-01** | **HIGH** | `next.config.ts:21-24` | Partial `Content-Security-Policy` sets only `base-uri 'self'; object-src 'none'; frame-ancestors 'none'`, omitting `default-src`, `script-src`, `style-src`, `img-src`, `connect-src`, and `form-action` on the ecosystem's Tier-1 Identity Provider frontend. |
| **SEC-SW-02** | **HIGH** | `src/lib/wallet.ts:11-26 & .env.example:5` | WalletConnect initializes `chains: [1]` (Ethereum Mainnet) instead of Arbitrum One (`42161`), signs raw nonce bytes via `personal_sign` instead of domain-bound EIP-4361 (SIWE) messages, and `.env.example:5` ships a live WalletConnect `projectId` (`1592...e31d (redacted 32-hex WalletConnect projectId)`) matching `app-reactjs`. |
| **SEC-SW-03** | **MEDIUM** | `src/features/auth/oauth-consent.tsx:48 & src/lib/navigation.ts:14` | `oauth-consent.tsx:48` allows `http:` protocol callback URLs unconditionally (should restrict `http:` to non-production/loopback); `verificationTarget()` at `navigation.ts:14` hardcodes `target.host === 'metarang.com'` instead of reading an allowlisted domain policy. |
| **SEC-SW-04** | **MEDIUM** | `src/app/layout.tsx:14; src/components/layout/app-shell.tsx:28-31; package.json` | Monolingual Persian-only UI (`0/7` `i18n-engine` locale integration — blocks global non-Persian citizens from Time-Tunnel SSO); defaults to Light Mode instead of MetaRang Dark-Mode baseline; lacks `lint` script and fast unit tests (all 23 Playwright specs require a live Go `sso-core` + MySQL backend). |
| **SEC-SW-05** | **MEDIUM** | `.github/workflows/metarang-core.yml:35-56` | `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, and `@world-of-metarang/shared-sdk` is unused (`0` imports). |

**Governance & Zero-Override Posture:** Stage `stage5a-portals` verifies strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline scanner suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **TEST-SW-01 (MEDIUM)** — `tests/ & package.json`: Strong E2E coverage (`23` Playwright integration tests), but `0` isolated unit tests for `src/proxy.ts`, `src/lib/navigation.ts`, `src/lib/persian-validation.ts`, and `src/features/auth/registration-validation.ts`, preventing fast CI regression checks when Go `sso-core` is absent.
- **PERF-SW-01 (LOW)** — `src/components/layout/legacy-header.tsx`: 400+ LOC legacy header component preserves historical markup/CSS selectors alongside Tailwind v4 utilities, complicating multi-locale RTL/LTR switching and `ui-ux` token alignment.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SW-01-FULL-CSP-AND-HTTPS-REDIRECTS` | `WORLD-OF-METARANG/sso-web` | Expand `Content-Security-Policy` in `next.config.ts:22-24` with nonce-based `script-src`, `default-src 'self'`, `connect-src` (including WalletConnect relay), and `form-action 'self'`; restrict `oauth-consent.tsx:48` to `https:` in production and externalize `verificationTarget` allowed hosts. | `npm run typecheck && npm run build` |
| **P0** | `MR-SW-02-SIWE-ARBITRUM-AND-ENV-HYGIENE` | `WORLD-OF-METARANG/sso-web + sso-core + shared-sdk` | Replace live WalletConnect ID in `.env.example` with a placeholder, configure Arbitrum One (`42161`) via `@world-of-metarang/shared-sdk`, and upgrade raw nonce `personal_sign` to domain-bound EIP-4361 (SIWE) messages. | `npm run typecheck && npm run build` |
| **P1** | `MR-SW-03-7LANG-I18N-AND-DARK-DEFAULT` | `WORLD-OF-METARANG/sso-web + i18n-engine + ui-ux` | Integrate `i18n-engine` 7-locale switching (`fa,en,ar,ru,zh,tr,ja` with dynamic `<html lang dir>`) across all 13 auth/account pages and default `app-shell.tsx` to Dark Mode unless user explicitly picks Light. | `npm run typecheck && npm run build` |
| **P1** | `MR-SW-04-UNIT-TESTS-LINT-AND-CI-QUEUE` | `WORLD-OF-METARANG/sso-web` | Add ESLint (`npm run lint`) and Vitest unit tests covering `src/proxy.ts`, `src/lib/navigation.ts`, `src/lib/persian-validation.ts`, and `registration-validation.ts`; set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | `npm run typecheck && npm run lint && npm run build` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/sso-web`** (`REPO-014`، بسته `paradise-sso-web@0.1.0` با مجوز `GNU AGPL-3.0`) رابط کاربری رسمی **احراز هویت یکپارچه تونل زمان (SSO)** روی دامنه `accounts.irpsc.com` در برابر هسته Go مخزن `sso-core` است. این مخزن با معماری بسیار تمیز در **۱۱۳** فایل ثبت‌شده (`۴٬۲۵۶` خط کد TypeScript/TSX، `۷۲۴` خط تست Playwright در `۱۱` فایل و `۲۳` سناریوی واقعی، **۶۳** نماد صادرشده) روی Next.js `16.4.6` با پروکسی BFF هم‌مبدا (`src/proxy.ts` با رفتار fail-closed `503`)، کوکی نشست HttpOnly (`credentials: 'same-origin'`)، صفر مورد `dangerouslySetInnerHTML`، اعتبارسنجی دقیق آدرس بازگشت OAuth (`oauth-consent.tsx`) و ورود کیف‌پول وب۳ ساخته شده است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-014` · `WORLD-OF-METARANG/sso-web` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (مهندسی فرانت‌اند و پرتال‌های وب) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (`nextjs-standalone-bff-proxy`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`91%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `24f44ac2864a242b66cfdb33eba5234284b0e704` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **113** فایل (`4,256` خط کد، `23` آزمون خودکار، `63` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `5893559597` (`repo:sso-web`) | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `sso-core`, `shared-sdk`, `web-nextjs`, `app-reactjs`, `i18n-engine`, `ui-ux`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای App Router / SPA، کانتکست‌ها، هدرهای امنیتی و ورک‌فلوهای مخزن `sso-web` روی کامیت `24f44ac2864a` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/sso-web.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها و ارتباط با سرویس‌های بالادستی (`core-microservices`، `sso-core`، `admin-panel` و `shared-sdk`) را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-SW-01 (HIGH)** — `next.config.ts:21-24`: Partial `Content-Security-Policy` sets only `base-uri 'self'; object-src 'none'; frame-ancestors 'none'`, omitting `default-src`, `script-src`, `style-src`, `img-src`, `connect-src`, and `form-action` on the ecosystem's Tier-1 Identity Provider frontend.
2. **SEC-SW-02 (HIGH)** — `src/lib/wallet.ts:11-26 & .env.example:5`: WalletConnect initializes `chains: [1]` (Ethereum Mainnet) instead of Arbitrum One (`42161`), signs raw nonce bytes via `personal_sign` instead of domain-bound EIP-4361 (SIWE) messages, and `.env.example:5` ships a live WalletConnect `projectId` (`1592...e31d (redacted 32-hex WalletConnect projectId)`) matching `app-reactjs`.
3. **SEC-SW-03 (MEDIUM)** — `src/features/auth/oauth-consent.tsx:48 & src/lib/navigation.ts:14`: `oauth-consent.tsx:48` allows `http:` protocol callback URLs unconditionally (should restrict `http:` to non-production/loopback); `verificationTarget()` at `navigation.ts:14` hardcodes `target.host === 'metarang.com'` instead of reading an allowlisted domain policy.
4. **SEC-SW-04 (MEDIUM)** — `src/app/layout.tsx:14; src/components/layout/app-shell.tsx:28-31; package.json`: Monolingual Persian-only UI (`0/7` `i18n-engine` locale integration — blocks global non-Persian citizens from Time-Tunnel SSO); defaults to Light Mode instead of MetaRang Dark-Mode baseline; lacks `lint` script and fast unit tests (all 23 Playwright specs require a live Go `sso-core` + MySQL backend).
5. **SEC-SW-05 (MEDIUM)** — `.github/workflows/metarang-core.yml:35-56`: `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, and `@world-of-metarang/shared-sdk` is unused (`0` imports).

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`23` آزمون در برابر سطح بحرانیت `Tier-1-Mission-Critical`) و انحرافات قراردادی با `shared-sdk`، `i18n-engine` و `ui-ux` به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SW-01-FULL-CSP-AND-HTTPS-REDIRECTS` | `MR-AUDIT-REM-02` | Expand `Content-Security-Policy` in `next.config.ts:22-24` with nonce-based `script-src`, `default-src 'self'`, `connect-src` (including WalletConnect relay), and `form-action 'self'`; restrict `oauth-consent.tsx:48` to `https:` in production and externalize `verificationTarget` allowed hosts. | `npm run typecheck && npm run build` |
| **P0** | `MR-SW-02-SIWE-ARBITRUM-AND-ENV-HYGIENE` | `MR-AUDIT-REM-02` | Replace live WalletConnect ID in `.env.example` with a placeholder, configure Arbitrum One (`42161`) via `@world-of-metarang/shared-sdk`, and upgrade raw nonce `personal_sign` to domain-bound EIP-4361 (SIWE) messages. | `npm run typecheck && npm run build` |
| **P1** | `MR-SW-03-7LANG-I18N-AND-DARK-DEFAULT` | `MR-AUDIT-REM-02` | Integrate `i18n-engine` 7-locale switching (`fa,en,ar,ru,zh,tr,ja` with dynamic `<html lang dir>`) across all 13 auth/account pages and default `app-shell.tsx` to Dark Mode unless user explicitly picks Light. | `npm run typecheck && npm run build` |
| **P1** | `MR-SW-04-UNIT-TESTS-LINT-AND-CI-QUEUE` | `MR-AUDIT-REM-02` | Add ESLint (`npm run lint`) and Vitest unit tests covering `src/proxy.ts`, `src/lib/navigation.ts`, `src/lib/persian-validation.ts`, and `registration-validation.ts`; set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | `npm run typecheck && npm run lint && npm run build` |

</div>
