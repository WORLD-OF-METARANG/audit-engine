# WORLD-OF-METARANG / `sso-core` (`REPO-020`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage6-backend` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `cf378af1fedb8160ec6d28642aad169631602e00` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/sso-core` (`REPO-020`, Go module `github.com/iranpsc/SSO-Paradise-Supply-Chain-Go`, `AGPL-3.0-only`) is the **MetaRang Time-Tunnel Single Sign-On & Identity Provider Core** (`accounts.irpsc.com`) implemented in **Go 1.26.12** across 7 CLI/server binaries (`cmd/api`, `cmd/worker`, `cmd/migrate`, `cmd/manage`, `cmd/import`, `cmd/seed-local`, `cmd/testdb`) backed by MySQL 8.4, Redis 7 (`go-redis/v9`), and SQLite (`modernc.org/sqlite`). Across **218** tracked files (`21,521` non-test LOC across `125` modules, **311** indexed symbols, **51** test files / `126` `Test*` functions / `5,710` test LOC), it enforces parameterized SQL queries, `RS256` JWT signature checks immune to `alg:none`/HS256 confusion, `FOR UPDATE` auth-code/refresh-token replay revocation, BIP-62 low-S Ethereum `personal_sign` verification, and CIDR-walked proxy IP resolution — while carrying critical remediation priorities: 3 committed production/staging MySQL dumps (`~15.3 MB`, 8,207 bcrypt hashes & KYC PII) on `origin/main`, global rate-limit bypass on all legacy web routes with email enumeration on `POST /password/email`, OAuth 2.1 drift (accepting `plain` PKCE, optional PKCE for confidential clients, live `grant_type=password`), absence of `kid`/`iss`/`citizen_id`/JWKS/key rotation, breaking scope/field incompatibility with `shared-sdk/src/sso/timeTunnelClient.ts`, and `0%` implementation of `CanonicalAuthBridgeService` (`auth_bridge.proto`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-020` · `WORLD-OF-METARANG/sso-core` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `backend-distributed` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Backend-Go-Laravel` (`go-http-oauth21-sso-core`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`83%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `cf378af1fedb8160ec6d28642aad169631602e00` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **218** tracked files (`0` `.pyc` binaries) · **21,521** non-test code LOC (**27,231** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **51** test file(s) (`5,710` LOC, **126** test cases) · 51 Go test files (126 top-level Test* functions, 10 t.Run subtests, 5,710 test LOC); host Go 1.24.3 cannot run go 1.26.12 module directly without Go 1.26 toolchain; zero tests for 5 of 7 cmd/* binaries and 9 of 10 internal/infrastructure/cache files | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **311** indexed symbols across **125** non-test source/workflow modules | `code-graph/snapshots/repos/sso-core.symbols.json` |
| **Atomic-Lock Peers** | `sso-web`, `shared-sdk`, `shared-contracts`, `core-microservices`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:sso-core (team_chat_id: 5893559597, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`cf378af1fedb`) was indexed directly (`125` non-test modules, `311` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `ssogo-backup.sql` | 7416 | `sql` | *(entrypoint / config)* |
| `mysql_backup_2026-11-06_10-21-27.sql` | 1575 | `sql` | *(entrypoint / config)* |
| `internal/transport/httpapi/web_contracts.go` | 585 | `go` | `Header`, `WriteHeader`, `Write` |
| `internal/infrastructure/mysql/import.go` | 543 | `go` | `ImportReport`, `ImportLaravel`, `ImportLaravelWithOptions` |
| `internal/transport/httpapi/server.go` | 540 | `go` | `Server`, `New` |
| `internal/infrastructure/mysql/store.go` | 471 | `go` | `Store`, `DSN`, `Open`, `Close`, `Create`, `CreateRegistration` |
| `internal/infrastructure/mysql/migrate.go` | 416 | `go` | `Migrate` |
| `internal/transport/httpapi/oauth.go` | 385 | `go` | *(entrypoint / config)* |
| `internal/application/oauth.go` | 384 | `go` | `OAuthClient`, `SkipsAuthorization`, `SupportsGrant`, `Authorization`, `OAuthCode`, `OAuthTokens` |
| `internal/application/web3.go` | 346 | `go` | `Web3`, `VerifyOutcome`, `LoginNonce`, `LaravelLoginNonce`, `LinkNonce`, `LaravelLinkNonce` |
| `internal/infrastructure/sqlite/store.go` | 328 | `go` | `Store`, `Open`, `Close`, `Create`, `ByEmail`, `ByLogin` |
| `internal/infrastructure/mysql/oauth.go` | 300 | `go` | `OAuthClient`, `HasGrantedOAuthScopes`, `CreateOAuthClient`, `SaveOAuthCode`, `ExchangeOAuthCode`, `RotateOAuthRefresh` |
| `internal/application/auth.go` | 292 | `go` | `Auth`, `Digest`, `Register`, `Login`, `LoginRemember`, `AuthenticatePassword` |
| `internal/infrastructure/mysql/web3.go` | 271 | `go` | `UserByWallet`, `UserByCode`, `WalletOf`, `WalletTaken`, `AttachWallet`, `CreateWalletUser` |
| `internal/transport/httpapi/profile.go` | 239 | `go` | *(entrypoint / config)* |
| `internal/infrastructure/cache/cache.go` | 222 | `go` | `Store` |
| `internal/transport/httpapi/contracts.go` | 207 | `go` | *(entrypoint / config)* |
| `cmd/api/main.go` | 203 | `go` | *(entrypoint / config)* |
| `internal/infrastructure/cache/users.go` | 197 | `go` | `Create`, `ByID`, `ByEmail`, `ByLogin`, `CodeExists`, `UpdateIdentity` |
| `internal/infrastructure/mysql/import_tokens.go` | 180 | `go` | *(entrypoint / config)* |
| `cmd/seed-local/main.go` | 170 | `go` | *(entrypoint / config)* |
| `internal/infrastructure/security/jwt.go` | 158 | `go` | `JWT`, `LoadJWT`, `SignAccess`, `VerifyAccess`, `MarshalJSON`, `UnmarshalJSON` |
| `internal/infrastructure/mysql/operations.go` | 155 | `go` | `EnqueueMail`, `ClaimMail`, `FinishMail`, `CheckRate`, `ConfigureRateLimit`, `CheckBudget` |
| `internal/infrastructure/security/laravel_cookie.go` | 138 | `go` | `DecodeCookie`, `ParseLaravelFileSession`, `LaravelPasswordMAC`, `SessionGuardHash` |
| `internal/infrastructure/security/php_session.go` | 138 | `go` | `ParsePHPSession` |
| `internal/infrastructure/mail/smtp.go` | 135 | `go` | `SMTP`, `Send`, `SendMultipart` |
| `cmd/worker/main.go` | 133 | `go` | *(entrypoint / config)* |
| `scripts/verify-laravel-import.go` | 133 | `go` | *(entrypoint / config)* |
| `internal/domain/media.go` | 122 | `go` | `ValidateImage`, `ValidateDocument` |
| `internal/transport/httpapi/web3.go` | 119 | `go` | *(entrypoint / config)* |
| `internal/transport/httpapi/swagger.go` | 116 | `go` | `HandleFunc` |
| `internal/infrastructure/mysql/import_sessions.go` | 115 | `go` | `ImportOptions` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Clients["SSO Clients & Downstream Consumers"]
        SSOWEB["sso-web (Next.js 16)
Same-Origin Proxy"]
        SDK["shared-sdk (./sso)
TimeTunnelSsoClient"]
        APPS["core-microservices · shop-3d-api
faqhub-api · world-3d-server"]
    end

    subgraph SSOCore["sso-core (Go 1.26.12 · REPO-020)"]
        API["cmd/api (:8080)
httpapi · OAuth · Web3 · Profile"]
        WRK["cmd/worker
5s Mail Outbox + Midnight Cleanup"]
        CLI["cmd/migrate · cmd/manage
cmd/import · cmd/seed-local"]
        JWT["security.JWT (RS256)
Single Static RSA Key (No JWKS)"]
    end

    subgraph Data["Persistence & External Auth"]
        MYSQL["MySQL 8.4
Authoritative Users · OAuth · Sessions · RateLimits"]
        REDIS["Redis 7 (Optional)
Read-Through User/Profile Cache"]
        META["Metarang API
POST /api/wallets/registered"]
        SMTP["SMTP / File Mail Outbox"]
    end

    SSOWEB --> API
    SDK -. "Scope Drift (openid/citizen:read)" .-> API
    APPS --> API
    API --> JWT
    API --> MYSQL
    API --> REDIS
    API --> META
    WRK --> MYSQL
    WRK --> SMTP
    CLI --> MYSQL
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Citizen as Citizen Browser / Wallet
    participant Web as sso-web (Next.js Proxy)
    participant API as sso-core (cmd/api :8080)
    participant DB as MySQL 8.4 (FOR UPDATE)
    participant Cache as Redis 7

    Citizen->>Web: POST /login or Web3 personal_sign (/api/web3/verify)
    Web->>API: Forward Cookie + Origin/CSRF Headers
    API->>DB: Verify bcrypt / secp256k1 BIP-62 Low-S + Mint Session
    API-->>Web: Set-Cookie paradise_session (HttpOnly, Secure, Lax)
    Citizen->>API: GET /oauth/authorize (client_id, redirect_uri, PKCE)
    API->>DB: Validate exact redirect_uri & store SHA-256 auth code (5m TTL)
    API-->>Citizen: 302 Redirect (?code=...&state=...)
    Citizen->>API: POST /oauth/token (code, code_verifier, client auth)
    API->>DB: SELECT ... FOR UPDATE (replay revokes grant family)
    API->>Cache: Invalidate/refresh user cache entry
    API-->>Citizen: { token_type: Bearer, expires_in, access_token (RS256), refresh_token }
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `sso_web_parity` | `Aligned tightly with sso-web/src/proxy.ts (/api/*, /oauth/*, /web3/*, /sanctum/csrf-cookie, /storage/*, /email/verify/*) and User/PersonalInfo JSON contracts; publicUser handler (httpapi/server.go:294) is unregistered dead code` |
| `shared_sdk_parity` | `BREAKING DRIFT: shared-sdk TimeTunnelSsoClient requests scopes ['openid','profile','citizen:read'] on /oauth/authorize, but application/oauth.go:171 rejects any non-empty scope on /oauth/authorize and rejects openid/citizen:read everywhere; passportTokens() (httpapi/oauth.go:333) omits scope, citizen_id, and sub expected by timeTunnelClient.ts:143-152` |
| `canonical_auth_bridge_proto` | `0% IMPLEMENTED: Zero gRPC listener, zero protobuf stubs, and zero VerifyAccessToken/IntrospectCitizenSession RPCs matching shared-contracts/proto/canonical/v1/auth_bridge.proto` |
| `openapi_contract_parity` | `internal/transport/httpapi/openapi_operations.json (54 ops, OpenAPI 3.0.3) is byte-identical to shared-contracts/openapi/sso-core/openapi_operations.json, but omits 7 registered routes (/logout, /email/verification-notification, 5 /oauth/device* routes), falsely claims password grant is disabled (L708), and diverges on POST /api/oauth/authorize body` |
| `oauth21_pkce_posture` | `Non-compliant with OAuth 2.1: accepts downgradeable PKCE plain (application/oauth.go:160,203-205), makes PKCE optional for confidential clients (L161), and keeps deprecated grant_type=password active (httpapi/oauth.go:246,264-314)` |
| `jwt_jwks_rotation` | `RS256 with strict alg/typ enforcement (jwt.go:115), but omits kid, iss, and citizen_id claims, holds only 1 static RSA key (no zero-downtime key ring), and exposes no /.well-known/jwks.json or /.well-known/openid-configuration endpoint` |
| `sql_parameterization` | `100% bound parameters (?) across mysql/* and sqlite/*; dynamic identifiers pass QuoteIdentifier (^[A-Za-z0-9_]+$); zero SQLi vectors found; MySQL DSN lacks TLS toggle and hardcodes MaxOpenConns(10)` |
| `committed_sql_backups` | `CRITICAL: 3 full MySQL --all-databases dumps (~15.3 MB: mysql_backup_2026-11-06_10-21-27.sql, ssogo-backup.sql, ssogo-backup.sql.gz) tracked on origin/main exposing 8,207 bcrypt hashes, 8,202 emails, KYC personal_infos, oauth_clients secrets, and active tokens` |
| `bale_working_group` | `repo:sso-core (team_chat_id: 5893559597, github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-SSO-01** | **CRITICAL** | `mysql_backup_2026-11-06_10-21-27.sql:1026,1238,1302,1514,1551; ssogo-backup.sql:531,1610,1839,1948,2132,2236,2316,2353; ssogo-backup.sql.gz` | Three full production/staging MySQL --all-databases dumps (~15.3 MB) are committed on public origin/main, exposing mysql.user hashes, 8,207 bcrypt password hashes, 8,202 emails, KYC personal_infos, oauth_clients secrets/hashes, active oauth tokens/sessions, and mail_outbox links. Requires immediate git history purge and full credential/token/key rotation. |
| **SEC-SSO-02** | **HIGH** | `internal/transport/httpapi/server.go:457-458; internal/transport/httpapi/contracts.go:187-199; internal/transport/httpapi/web_contracts.go:357-365` | Global IP rate limiter is completely bypassed for all isLegacyWeb routes (/register, /password/reset, /password/confirm, /change-password, /password/email, /oauth/authorize, /oauth/token/refresh); POST /password/email checks Accounts.ByEmail before rate limiting and returns explicit 422 'user not found', enabling unlimited unauthenticated email enumeration. |
| **SEC-SSO-03** | **HIGH** | `internal/application/oauth.go:160-161, 203-205, 276-279; internal/transport/httpapi/oauth.go:152-182, 246, 264-314; internal/application/password_grant.go:8-38` | OAuth 2.1 compliance & consent defects: accepts downgradeable PKCE method 'plain', allows confidential clients to omit PKCE, leaves deprecated ROPC grant_type=password active in contradiction to docs, and lets POST /api/oauth/authorize bypass session-bound auth_token consent verification. |
| **SEC-SSO-04** | **HIGH** | `internal/infrastructure/security/jwt.go:20, 85-86; internal/transport/httpapi/server.go:55-110; internal/application/oauth.go:359-369` | JWT header/claims omit kid, iss, and citizen_id, support only a single static RSA key (no key-ring rotation), and expose no /.well-known/jwks.json or /.well-known/openid-configuration endpoint. Additionally, OAuth.Revoke() calls VerifyAccess() on JWTs, failing on expired access tokens without revoking the still-active parent grant and refresh token. |
| **SEC-SSO-05** | **HIGH** | `.github/workflows/metarang-core.yml:16-20, 37; 19 inline static-analysis suppression comments across internal/, cmd/, scripts/` | CI Zero-Override & queue violations: ai-spec-gate declares needs: [governance] instead of [governance, security-gate] (causing Gemini 429 collisions), top-level workflow permissions grant broad write scopes across all jobs, and 19 inline gosec/Semgrep suppression comments exist in Go source files. |
| **SEC-SSO-06** | **MEDIUM** | `internal/transport/httpapi/web3.go:62-81; internal/application/web3.go:256-273; internal/transport/httpapi/profile.go:191-195; internal/infrastructure/cache/cache.go:37,161` | Unverified-email users can link wallets via POST /api/web3/verify (bypassing verified-email gate on /api/web3/link); PUT /api/account/avatar calls ParseMultipartForm without http.MaxBytesReader or RemoveAll() (/tmp disk-fill DoS); Redis sso:user:<id> unnecessarily caches bcrypt password_hash; all 9 SetCookie calls hardcode Secure:true ignoring s.secure; cmd/worker omits production SMTP TLS enforcement. |

**Governance & Zero-Override Posture:** Stage `stage6-backend` enforces strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline static-analysis suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-SSO-01 (HIGH)** — `internal/infrastructure/cache/{rate,sliding_sessions,users,cache}.go; internal/transport/httpapi/server.go:176,449,527; internal/infrastructure/mysql/{store,cleanup}.go`: Every authenticated API GET triggers 7-9 MySQL queries (including 2-3 FOR UPDATE write transactions on rate_limits & sessions) because rate limiting bypasses Redis, session auth runs 3x per request, sso:session:<hash> is written on every request but never read, MySQL pool is hardcoded to MaxOpenConns(10), and Cleanup never purges rate_limits or sent/dead mail_outbox rows.
- **TEST-SSO-01 (MEDIUM)** — `cmd/{migrate,manage,import,seed-local,testdb}; internal/infrastructure/cache/*; internal/application/{web3,password_grant}.go`: Zero automated tests for 5 of 7 cmd/* binaries and 9 of 10 cache/* modules; zero contract tests verifying parity with shared-sdk TimeTunnelSsoClient, auth_bridge.proto, or full 61-route OpenAPI 3.1 coverage.
- **DEBT-SSO-01 (MEDIUM)** — `go.mod:1; README.md; cmd/api/main.go:123; internal/transport/httpapi/server.go:294`: Legacy module path github.com/iranpsc/SSO-Paradise-Supply-Chain-Go, hardcoded auth.Locale='fa' ignoring APP_LOCALE, dead publicUser handler, missing metarang.dna.json / GEMINI.md / AGENTS.md, and stale English-only README citing Go 1.25.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SSO-01-DUMP-PURGE-AND-CI-HARDENING` | `WORLD-OF-METARANG/sso-core` | Purge mysql_backup_2026-11-06_10-21-27.sql, ssogo-backup.sql, and ssogo-backup.sql.gz from main and git history; rotate all exposed DB/OAuth/session/APP_KEY/RSA secrets; fix metarang-core.yml (needs: [governance, security-gate], least-privilege permissions) and remove 19 inline static-analysis suppression comments. | `git log --all -- '*.sql' '*.sql.gz' && go test ./...` |
| **P0** | `MR-SSO-02-OAUTH21-JWKS-AND-SDK-CONTRACT` | `WORLD-OF-METARANG/sso-core + shared-sdk + shared-contracts` | Reject PKCE plain, require S256 PKCE for all clients, disable grant_type=password, bind POST /api/oauth/authorize to auth_token, fix expired-JWT grant revocation; add kid/iss/citizen_id claims, RSA/Ed25519 key ring rotation, and /.well-known/jwks.json + /.well-known/openid-configuration; align /oauth/authorize scopes (openid, profile, citizen:read) and token payload with shared-sdk. | `go test ./internal/application/... ./internal/infrastructure/security/... ./internal/transport/httpapi/...` |
| **P0** | `MR-SSO-03-CANONICAL-AUTH-BRIDGE-GRPC` | `WORLD-OF-METARANG/sso-core + shared-contracts + core-microservices` | Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) from shared-contracts/proto/canonical/v1/auth_bridge.proto with TLS 1.3 mTLS, mapping users.code to CitizenIdentityRef. | `go test ./internal/transport/grpcapi/... && go vet ./...` |
| **P1** | `MR-SSO-04-SECURITY-HARDENING-RATE-LIMIT-WEB3` | `WORLD-OF-METARANG/sso-core` | Apply IP/account rate limiting to all isLegacyWeb endpoints; eliminate email enumeration in POST /password/email; enforce EmailVerifiedAt != nil in POST /api/web3/verify; wrap PUT /api/account/avatar with http.MaxBytesReader + RemoveAll(); honor s.secure on cookies, enforce SMTP TLS in cmd/worker, add MySQL TLS config, and extend HIBP check to Register/Reset. | `go test ./internal/transport/httpapi/... ./internal/application/...` |
| **P1** | `MR-SSO-05-REDIS-HOTPATH-PERF-AND-TESTS` | `WORLD-OF-METARANG/sso-core` | Move rate limiting and sliding-session hot-path lookups to Redis, deduplicate 3x per-request auth lookups, strip password_hash from Redis user cache, remove dead sso:session writes, make MySQL MaxOpenConns configurable, purge stale rate_limits/mail_outbox rows in Cleanup, and add tests for cmd/*, cache/*, and OpenAPI 3.1 parity. | `go test -race ./... && go vet ./...` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/sso-core`** (`REPO-020`، ماژول Go با مسیر قدیمی `github.com/iranpsc/SSO-Paradise-Supply-Chain-Go` و مجوز `GNU AGPL-3.0-only`) **هسته احراز هویت یکپارچه تونل زمان (SSO)** منظومه متارنگ (`accounts.irpsc.com`) است که با **Go 1.26.12** در قالب ۷ باینری (`cmd/api`، `cmd/worker`، `cmd/migrate`، `cmd/manage`، `cmd/import`، `cmd/seed-local`، `cmd/testdb`) و با پشتیبانی MySQL 8.4، Redis 7 و SQLite پیاده‌سازی شده است. این مخزن در **۲۱۸** فایل ثبت‌شده (`۲۱٬۵۲۱` خط کد عملیاتی در `۱۲۵` ماژول، **۳۱۱** نماد صادرشده و **۵۱** فایل آزمون با `۱۲۶` تست واحد) از کوئری‌های پارامتریک SQL، اعتبارسنجی سخت‌گیرانه `RS256`، ابطال زنجیره توکن در برابر حمله Replay با `FOR UPDATE`، امضای وب۳ اتریوم با کنترل BIP-62 Low-S و تشخیص امن IP پشت پروکسی بهره می‌برد؛ اما دارای یافته‌های بحرانی شامل وجود ۳ فایل پشتیبان کامل MySQL روی شاخه `origin/main` (~۱۵.۳ مگابایت شامل هش رمز عبور و اطلاعات هویتی)، دور زدن محدودکننده نرخ در مسیرهای وب قدیمی و افشای وجود ایمیل در `POST /password/email`، انحراف از OAuth 2.1 (پذیرش `plain` PKCE و فعال بودن `grant_type=password`)، نبود `kid`/JWKS و چرخش کلید، ناسازگاری شکسته‌کننده اسکوپ با `shared-sdk` و پیاده‌سازی صفر درصدی `CanonicalAuthBridgeService` است.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-020` · `WORLD-OF-METARANG/sso-core` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `backend-distributed` (معماری بک‌اند و سیستم‌های توزیع‌شده) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Backend-Go-Laravel` (`go-http-oauth21-sso-core`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`83%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `cf378af1fedb8160ec6d28642aad169631602e00` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **218** فایل (`21,521` خط کد عملیاتی، `126` آزمون خودکار، `311` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:sso-core (team_chat_id: 5893559597, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `sso-web`, `shared-sdk`, `shared-contracts`, `core-microservices`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای HTTP/gRPC، لایه‌های احراز هویت/پایگاه‌داده و ورک‌فلوهای مخزن `sso-core` روی کامیت `cf378af1fedb` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/sso-core.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها، تعامل با `shared-contracts` و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-SSO-01 (CRITICAL)** — `mysql_backup_2026-11-06_10-21-27.sql:1026,1238,1302,1514,1551; ssogo-backup.sql:531,1610,1839,1948,2132,2236,2316,2353; ssogo-backup.sql.gz`: Three full production/staging MySQL --all-databases dumps (~15.3 MB) are committed on public origin/main, exposing mysql.user hashes, 8,207 bcrypt password hashes, 8,202 emails, KYC personal_infos, oauth_clients secrets/hashes, active oauth tokens/sessions, and mail_outbox links. Requires immediate git history purge and full credential/token/key rotation.
2. **SEC-SSO-02 (HIGH)** — `internal/transport/httpapi/server.go:457-458; internal/transport/httpapi/contracts.go:187-199; internal/transport/httpapi/web_contracts.go:357-365`: Global IP rate limiter is completely bypassed for all isLegacyWeb routes (/register, /password/reset, /password/confirm, /change-password, /password/email, /oauth/authorize, /oauth/token/refresh); POST /password/email checks Accounts.ByEmail before rate limiting and returns explicit 422 'user not found', enabling unlimited unauthenticated email enumeration.
3. **SEC-SSO-03 (HIGH)** — `internal/application/oauth.go:160-161, 203-205, 276-279; internal/transport/httpapi/oauth.go:152-182, 246, 264-314; internal/application/password_grant.go:8-38`: OAuth 2.1 compliance & consent defects: accepts downgradeable PKCE method 'plain', allows confidential clients to omit PKCE, leaves deprecated ROPC grant_type=password active in contradiction to docs, and lets POST /api/oauth/authorize bypass session-bound auth_token consent verification.
4. **SEC-SSO-04 (HIGH)** — `internal/infrastructure/security/jwt.go:20, 85-86; internal/transport/httpapi/server.go:55-110; internal/application/oauth.go:359-369`: JWT header/claims omit kid, iss, and citizen_id, support only a single static RSA key (no key-ring rotation), and expose no /.well-known/jwks.json or /.well-known/openid-configuration endpoint. Additionally, OAuth.Revoke() calls VerifyAccess() on JWTs, failing on expired access tokens without revoking the still-active parent grant and refresh token.
5. **SEC-SSO-05 (HIGH)** — `.github/workflows/metarang-core.yml:16-20, 37; 19 inline static-analysis suppression comments across internal/, cmd/, scripts/`: CI Zero-Override & queue violations: ai-spec-gate declares needs: [governance] instead of [governance, security-gate] (causing Gemini 429 collisions), top-level workflow permissions grant broad write scopes across all jobs, and 19 inline gosec/Semgrep suppression comments exist in Go source files.
6. **SEC-SSO-06 (MEDIUM)** — `internal/transport/httpapi/web3.go:62-81; internal/application/web3.go:256-273; internal/transport/httpapi/profile.go:191-195; internal/infrastructure/cache/cache.go:37,161`: Unverified-email users can link wallets via POST /api/web3/verify (bypassing verified-email gate on /api/web3/link); PUT /api/account/avatar calls ParseMultipartForm without http.MaxBytesReader or RemoveAll() (/tmp disk-fill DoS); Redis sso:user:<id> unnecessarily caches bcrypt password_hash; all 9 SetCookie calls hardcode Secure:true ignoring s.secure; cmd/worker omits production SMTP TLS enforcement.

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۵۱ فایل آزمون Go (۱۲۶ تابع Test* و ۵٬۷۱۰ خط کد آزمون)؛ نسخه Go 1.26.12 در go.mod نیازمند تولچین Go 1.26 در CI است و برای ۵ باینری cmd/* و ۹ فایل لایه کش هنوز تست وجود ندارد.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-contracts`، `security-http3-api` و کلاینت‌های همتا به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SSO-01-DUMP-PURGE-AND-CI-HARDENING` | `MR-AUDIT-REM-02` | Purge mysql_backup_2026-11-06_10-21-27.sql, ssogo-backup.sql, and ssogo-backup.sql.gz from main and git history; rotate all exposed DB/OAuth/session/APP_KEY/RSA secrets; fix metarang-core.yml (needs: [governance, security-gate], least-privilege permissions) and remove 19 inline static-analysis suppression comments. | `git log --all -- '*.sql' '*.sql.gz' && go test ./...` |
| **P0** | `MR-SSO-02-OAUTH21-JWKS-AND-SDK-CONTRACT` | `MR-AUDIT-REM-02` | Reject PKCE plain, require S256 PKCE for all clients, disable grant_type=password, bind POST /api/oauth/authorize to auth_token, fix expired-JWT grant revocation; add kid/iss/citizen_id claims, RSA/Ed25519 key ring rotation, and /.well-known/jwks.json + /.well-known/openid-configuration; align /oauth/authorize scopes (openid, profile, citizen:read) and token payload with shared-sdk. | `go test ./internal/application/... ./internal/infrastructure/security/... ./internal/transport/httpapi/...` |
| **P0** | `MR-SSO-03-CANONICAL-AUTH-BRIDGE-GRPC` | `MR-AUDIT-REM-02` | Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) from shared-contracts/proto/canonical/v1/auth_bridge.proto with TLS 1.3 mTLS, mapping users.code to CitizenIdentityRef. | `go test ./internal/transport/grpcapi/... && go vet ./...` |
| **P1** | `MR-SSO-04-SECURITY-HARDENING-RATE-LIMIT-WEB3` | `MR-AUDIT-REM-02` | Apply IP/account rate limiting to all isLegacyWeb endpoints; eliminate email enumeration in POST /password/email; enforce EmailVerifiedAt != nil in POST /api/web3/verify; wrap PUT /api/account/avatar with http.MaxBytesReader + RemoveAll(); honor s.secure on cookies, enforce SMTP TLS in cmd/worker, add MySQL TLS config, and extend HIBP check to Register/Reset. | `go test ./internal/transport/httpapi/... ./internal/application/...` |
| **P1** | `MR-SSO-05-REDIS-HOTPATH-PERF-AND-TESTS` | `MR-AUDIT-REM-02` | Move rate limiting and sliding-session hot-path lookups to Redis, deduplicate 3x per-request auth lookups, strip password_hash from Redis user cache, remove dead sso:session writes, make MySQL MaxOpenConns configurable, purge stale rate_limits/mail_outbox rows in Cleanup, and add tests for cmd/*, cache/*, and OpenAPI 3.1 parity. | `go test -race ./... && go vet ./...` |

</div>
