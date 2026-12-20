# WORLD-OF-METARANG / `core-microservices` (`REPO-019`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage6-backend` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `0e66b3540b94a59cdce52fe5ea94067404e1f8f3` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/core-microservices` (`REPO-019`, `AGPL-3.0-only`) is the **Tier-0 Constitutional Go Microservices Backbone** of MetaRang — a Go **1.26.0** multi-module workspace (`go.work`) comprising **16 independently deployable services** (`auth`, `buildings`, `calendar`, `commercial`, `dynasty`, `features`, `financial`, `health-check`, `levels`, `notifications`, `sitemap-generator`, `social`, `storage`, `support`, `training`, `websocket-gateway`), a `shared/` module (`14` `.proto` contracts byte-identical to `shared-contracts/proto/core/*` and `openapi/openapi.yaml` byte-identical to `shared-contracts`), Kong 3.0 declarative gateway, and Kubernetes/Istio manifests. Across **1,335** tracked files (`169,896` non-test LOC across `645` modules, **3,773** indexed symbols, **504** test files / `2,388` test cases / `95,768` test LOC), it exhibits strong architectural modularity and idempotent wallet settlement in `SettleFeaturePurchase`, while carrying critical remediation priorities: predictable `math/rand` Sanctum bearer tokens paired with a publicly exposed `/api/auth/validate` oracle, unauthenticated unthrottled arbitrary file upload & Stored XSS in `storage-service`, double-refund/double-spend race conditions in `features-service` and missing `RowsAffected()` check in `commercial-service` `UnlockBalance`, missing or fail-open gRPC auth interceptors in 12 of 13 gRPC services, `0%` `CanonicalAuthBridgeService` implementation, complete non-compliance with `security-http3-api` (default plaintext gRPC, TLS 1.2 floor, plaintext HTTP/1.1), `GOSUMDB=off` across all 16 Dockerfiles, broken Istio VirtualService port drift, and an outdated `README.md` declaring 'Proprietary' in contradiction to AGPL-3.0.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-019` · `WORLD-OF-METARANG/core-microservices` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `backend-distributed` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Backend-Go-Laravel` (`go-grpc-rest-kong-istio-mesh`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`95%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `0e66b3540b94a59cdce52fe5ea94067404e1f8f3` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **1335** tracked files (`0` `.pyc` binaries) · **169,896** non-test code LOC (**265,664** total code LOC) | Direct git & AST scan of `origin/main` |
| **Automated Test Suite** | **504** test file(s) (`95,768` LOC, **2388** test cases) · 504 test files across services/* and tests/* (2,388 top-level Test*/Benchmark*/Fuzz* functions, ~1,305 t.Run subtests, 95,768 test LOC); host Go 1.24.3 requires Go 1.26.0 toolchain to compile workspace; 3 services (commercial, social, training) have 0 source-adjacent unit tests and tests/database has only 2 concurrency test files | Direct test suite scan |
| **Extracted AST / Workflow Symbols** | **3773** indexed symbols across **645** non-test source/workflow modules | `code-graph/snapshots/repos/core-microservices.symbols.json` |
| **Atomic-Lock Peers** | `shared-contracts`, `sso-core`, `security-http3-api`, `ai-mcp-server`, `app-reactjs`, `web-nextjs`, `ci-actions` | Cross-repo dependency mesh |
| **Mapped Bale Working Group** | `repo:core-microservices (team_chat_id: 5703121948, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production module and GitHub Actions workflow on `origin/main` (`0e66b3540b94`) was indexed directly (`645` non-test modules, `3773` exported symbols). Key entrypoints, security boundaries, and top modules by LOC:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `shared/pb/auth/auth.pb.go` | 9447 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/features/features.pb.go` | 8961 | `go-generated` | *(entrypoint / config)* |
| `openapi/openapi.yaml` | 7946 | `yaml` | *(entrypoint / config)* |
| `shared/pb/levels/levels.pb.go` | 3235 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/auth/auth_grpc.pb.go` | 3018 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/support/support.pb.go` | 2800 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/dynasty/dynasty.pb.go` | 2799 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/training/training.pb.go` | 2588 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/features/features_grpc.pb.go` | 2555 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/commercial/commercial.pb.go` | 2480 | `go-generated` | *(entrypoint / config)* |
| `scripts/schema.sql` | 2476 | `sql` | *(entrypoint / config)* |
| `openapi/routes.yaml` | 2358 | `yaml` | *(entrypoint / config)* |
| `services/features-service/internal/service/marketplace_service.go` | 1524 | `go` | `MarketplaceService`, `NewMarketplaceService`, `BuyFeature`, `SendBuyRequest`, `AcceptBuyRequest`, `CreateSellRequest` |
| `shared/pb/social/social.pb.go` | 1466 | `go-generated` | *(entrypoint / config)* |
| `services/health-check-service/main.go` | 1287 | `go` | `ServiceStatus`, `DependencyHealth`, `DBConnectionStatus`, `CacheMetrics`, `ExternalAPIStatus`, `ThirdPartyService` |
| `shared/pb/storage/storage.pb.go` | 1274 | `go-generated` | *(entrypoint / config)* |
| `docker-compose.yml` | 1170 | `yml` | *(entrypoint / config)* |
| `services/support-service/internal/handler/http_support_handler.go` | 1168 | `go` | `HTTPSupportHandler`, `NewHTTPSupportHandler`, `RegisterHTTPRoutes`, `StartHTTPServer`, `ListTickets`, `CreateTicket` |
| `shared/pb/training/training_grpc.pb.go` | 1090 | `go-generated` | *(entrypoint / config)* |
| `services/training-service/internal/handler/http_training_handler.go` | 1081 | `go` | `HTTPTrainingHandler`, `NewHTTPTrainingHandler`, `RegisterHTTPRoutes`, `StartHTTPServer`, `GetVideos`, `GetVideo` |
| `shared/pb/support/support_grpc.pb.go` | 1053 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/notifications/notifications.pb.go` | 1049 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/dynasty/dynasty_grpc.pb.go` | 1014 | `go-generated` | *(entrypoint / config)* |
| `shared/proto/auth.proto` | 997 | `proto` | `AuthService`, `Register`, `Redirect`, `Callback`, `GetMe`, `Logout` |
| `services/features-service/internal/handler/http_features_handler.go` | 984 | `go` | `HTTPFeaturesHandler`, `NewHTTPFeaturesHandler`, `SearchFeatures`, `ListFeatures`, `GetFeature`, `HandleFeaturesRoutes` |
| `services/buildings-service/internal/repository/building_repository.go` | 973 | `go` | `BuildingRepository`, `NewBuildingRepository`, `UpsertBuildingModel`, `FindBuildingModelByModelID`, `HasBuilding`, `CreateBuilding` |
| `shared/proto/features.proto` | 917 | `proto` | `FeatureService`, `ListFeatures`, `GetFeature`, `UpdateFeature`, `AddFeatureImages`, `GetMyFeatures` |
| `shared/pb/financial/financial.pb.go` | 897 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/commercial/commercial_grpc.pb.go` | 896 | `go-generated` | *(entrypoint / config)* |
| `shared/pb/calendar/calendar.pb.go` | 876 | `go-generated` | *(entrypoint / config)* |
| `services/auth-service/internal/repository/user_repository.go` | 863 | `go` | `UserRepository`, `UserLevel`, `UserWithRelations`, `UserListLevel`, `UserListLevels`, `LinkWalletResult` |
| `services/dynasty-service/internal/handler/http_dynasty_handler.go` | 847 | `go` | `HTTPDynastyHandler`, `NewHTTPDynastyHandler`, `RegisterHTTPRoutes`, `StartHTTPServer`, `GetDynasty`, `CreateDynasty` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Edge["Public Edge & Real-Time Ingress"]
        KONG["Kong 3.0 Gateway (kong/kong.yml)
14 Services · 16 Route Blocks · Redis RL"]
        WS["websocket-gateway (:3002)
Socket.IO v4 + Redis Pub/Sub"]
    end

    subgraph CoreMesh["16 Go Microservices (go.work · Go 1.26.0)"]
        AUTH["auth-service (50051/8066)
Tokens · KYC · Wallet Link"]
        COMM["commercial-service (50052/8067)
Wallet Ledger · Locked Assets · Rates"]
        FIN["financial-service (50062/8065)
Store Orders · Sadad IPG"]
        FEAT["features-service (50053/8062)
Land Ownership · Marketplace · Profits"]
        STOR["storage-service (50060/8059)
Chunk Upload · Local/FTP"]
        DOMAIN["buildings · calendar · dynasty · levels
notifications · social · support · training
sitemap-generator · health-check"]
    end

    subgraph Infra["Persistence & Cross-Repo Contracts"]
        MYSQL["MySQL 8 Shared Schema
(scripts/schema.sql)"]
        REDIS["Redis 7
Cache · Pub/Sub · Rate Limits"]
        SC["shared-contracts
14 Core Protos (100% Sync)
auth_bridge.proto (0% Impl)"]
        H3["security-http3-api
QUIC/h3 + TLS 1.3 mTLS Target"]
    end

    KONG --> AUTH & COMM & FIN & FEAT & STOR & DOMAIN
    WS --> AUTH
    WS --> REDIS
    FIN --> COMM
    FEAT --> COMM & AUTH & STOR
    AUTH & COMM & FIN & FEAT & DOMAIN --> MYSQL
    SC -. "Contract Baseline" .-> CoreMesh
    H3 -. "mTLS/h3 Policy Gap" .-> KONG
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Citizen as Citizen Client (app-reactjs / web-nextjs)
    participant Kong as Kong 3.0 Edge Gateway
    participant Feat as features-service (:8062 / :50053)
    participant Auth as auth-service (:50051)
    participant Comm as commercial-service (:50052)
    participant DB as MySQL 8 + Redis Pub/Sub

    Citizen->>Kong: POST /api/features/{id}/buy (Bearer Token)
    Kong->>Feat: Forward HTTP/1.1 Request
    Feat->>Auth: gRPC ValidateToken (x-service-token)
    Auth->>DB: SHA-256 Token Lookup + Async UPDATE last_used_at
    Auth-->>Feat: { valid: true, user_id }
    Feat->>DB: BEGIN TX + SELECT feature/sale FOR UPDATE
    Feat->>Comm: gRPC SettleFeaturePurchase (IdempotencyKey)
    Comm->>DB: Sorted UserID Lock + wallet_mutation_operations + Credit/Debit
    Comm-->>Feat: Settlement OK
    Feat->>DB: Update Ownership + COMMIT (No Transactional Outbox)
    Feat->>DB: Publish Redis feature-status Event
    Feat-->>Citizen: 200 OK Feature Ownership Transferred
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `core_proto_parity` | `14/14 .proto files in shared/proto/*.proto are byte-for-byte IDENTICAL to shared-contracts/proto/core/*.proto (0 drift)` |
| `openapi_contract_parity` | `openapi/openapi.yaml (7,946 lines, 148 paths, 193 operations, OpenAPI 3.0.3) is byte-for-byte IDENTICAL to shared-contracts/openapi/core-microservices/openapi.yaml (target: OpenAPI 3.1)` |
| `canonical_auth_bridge_gap` | `0% IMPLEMENTED: auth.proto exposes legacy auth.AuthService (ValidateToken returning opaque Sanctum token user_id) with zero implementation of metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession, required_scope, CitizenIdentityRef)` |
| `security_http3_mtls_alignment` | `NON-COMPLIANT across all 3 pillars of security-http3-api (METARANG-HTTP3-ZERO-OVERRIDE v2.2.0): plaintext HTTP/1.1 over TCP on all 16 services & Kong, GRPC_TLS_ENABLED defaults false (insecure.NewCredentials()) in shared/pkg/grpc/tls.go:15-32, TLS 1.2 floor when enabled (tls.go:47,73), optional client cert verification, and zero HTTP Idempotency-Key enforcement` |
| `grpc_auth_interceptor_coverage` | `8 of 13 gRPC servers omit auth.UnaryServerInterceptor completely; 4 fail-open on startup dial failure (buildings, commercial, features, financial); 0/13 register StreamServerInterceptor; single static INTERNAL_SERVICE_SECRET bypasses user auth across all RPCs` |
| `transactional_outbox_and_locking` | `11 SELECT ... FOR UPDATE sites, 0 Transactional Outbox implementations; RejectBuyRequest/DeleteBuyRequest/handleLimitedFeature/buyFromRGB execute without transactions or idempotency keys; commercial-service UnlockBalance ignores RowsAffected()` |
| `k8s_istio_kong_parity` | `k8s/kong/kong-config.yaml omits 7 of 13 core services and sets origins:['*'] with credentials:true; k8s/istio/virtual-services.yaml misroutes 7 services to port 50051 and websocket-gateway to 3000; 0/15 deployments set securityContext; sitemap-generator-service has no k8s deployment` |
| `license_and_readme_drift` | `LICENSE is GNU AGPL-3.0, contradicted by origin/main README.md:288 ('Proprietary - metarang Platform'), which also omits 3 services (buildings, social, health-check) and cites Go 1.21+ vs go.work 1.26.0` |
| `bale_working_group` | `repo:core-microservices (team_chat_id: 5703121948, github-bale-router/kv-seed.json)` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-CORE-01** | **CRITICAL** | `services/auth-service/internal/repository/token_repository.go:9,84-98,173-183; services/auth-service/internal/handler/http_auth_account.go:225-255; kong/kong.yml:528; shared/pkg/helpers/id_generator.go:59-66` | Predictable bearer access tokens generated with math/rand seeded from time.Now().UnixNano() instead of crypto/rand, combined with publicly exposed unauthenticated POST /api/auth/validate via Kong acting as a live token oracle; shared/pkg/helpers/id_generator.go also uses non-cryptographic math/rand. |
| **SEC-CORE-02** | **CRITICAL** | `services/storage-service/internal/handler/http_handler.go:57-74,109-202,258-285; services/storage-service/internal/service/chunk_manager.go:112-154,223-240; kong/kong.yml:160-191` | Unauthenticated, unthrottled arbitrary file upload on POST /api/upload with unbounded io.ReadAll(file), zero MIME/magic-byte or extension validation, preserved .html/.svg/.js extensions, and inline http.ServeFile serving on /uploads/ without nosniff or Content-Disposition: attachment (Stored XSS + OOM/disk DoS). |
| **SEC-CORE-03** | **CRITICAL** | `services/features-service/internal/service/marketplace_service.go:180-211,306-330,1261-1355` | Double-refund and double-spend race conditions: RejectBuyRequest and DeleteBuyRequest credit buyer wallets via AddBalance without DB transactions, FOR UPDATE locks, or idempotency keys before deleting locked_assets/buy_requests; handleLimitedFeature and buyFromRGB also execute without transactions or rollback refunds. |
| **SEC-CORE-04** | **CRITICAL** | `services/commercial-service/internal/repository/wallet_repository.go:258-378; services/commercial-service/internal/service/wallet_service.go:127-187` | commercial-service UnlockBalance credits wallets before DELETE FROM locked_assets LIMIT 1 and ignores RowsAffected() (phantom balance minting); LockBalance/UnlockBalance skip decimalFromAmount sign/NaN checks (negative LockBalance credits wallet), and legacy repo methods interpolate asset via fmt.Sprintf without validWalletAsset(). |
| **SEC-CORE-05** | **HIGH** | `services/{calendar,dynasty,levels,notifications,social,storage,support,training}-service/cmd/server/main.go; services/{buildings,commercial,features,financial}-service/cmd/server/main.go; shared/pkg/auth/interceptor.go:64-67` | 8 of 13 gRPC servers omit auth.UnaryServerInterceptor completely, 4 fail-open if auth-service dial fails at boot, 0/13 attach StreamServerInterceptor, and a single static INTERNAL_SERVICE_SECRET grants unrestricted impersonation across every RPC. |
| **SEC-CORE-06** | **HIGH** | `shared/pkg/grpc/tls.go:15-32,45-75; services/financial-service/internal/service/order_payment.go:159-182; services/financial-service/internal/sadad/client.go:358-364; services/auth-service/internal/service/auth_service.go:392-395; services/websocket-gateway/internal/hub/hub.go:173-176` | Default plaintext gRPC (GRPC_TLS_ENABLED=false, TLS 1.2 floor) and plaintext HTTP/1.1 non-compliant with security-http3-api; unauthenticated Sadad /api/order/callback allows cancelling any pending order via sequential OrderId + dumps raw payment PII/SignData to logs; bearer tokens passed in URL query strings (?token=) on OAuth redirect & WebSocket handshake + credentialed CORS reflection in websocket-gateway & k8s Kong config. |
| **SEC-CORE-07** | **MEDIUM** | `services/*/Dockerfile (all 16: GOSUMDB=off); services/storage-service/{Dockerfile,docker-entrypoint.sh,internal/ftp/client.go}; k8s/istio/virtual-services.yaml; .github/workflows/metarang-core.yml:37; query; .gopls/settings.json` | Supply-chain & infra gaps: GOSUMDB=off in all 16 Dockerfiles, root storage-service entrypoint with chmod 777 fallback and plaintext FTP without mutex, 0/15 k8s securityContext, missing HTTP server timeouts in 13/16 services, broken Istio VirtualService ports (50051/3000), ai-spec-gate missing security-gate dependency, and stray committed artifacts (query, .gopls/settings.json). |

**Governance & Zero-Override Posture:** Stage `stage6-backend` enforces strict LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), 40-char Commit SHA pinning for third-party GitHub Actions, and zero inline static-analysis suppression directives. Pre-existing `origin/main` security findings above are documented transparently as `task-hub` remediation work packages without mutating production code during documentation waves.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-CORE-01 (HIGH)** — `services/auth-service/internal/repository/token_repository.go:129,164-170; services/storage-service/internal/ftp/client.go:16,33-85; services/financial-service/internal/grpcclients/adapters.go:33-60`: Every authenticated API request across all 16 services spawns an unbounded goroutine issuing a MySQL UPDATE personal_access_tokens (severe write amplification at scale); storage-service FTPClient.conn lacks mutex synchronization; financial-service WalletAdapter omits IdempotencyKey and cross-service mutations lack a Transactional Outbox.
- **TEST-CORE-01 (HIGH)** — `services/{commercial,social,training}-service (0 unit tests); tests/database/ (2 files, 582 LOC); services/features-service/internal/service/buy_request_service.go (617 LOC dead code)`: Three core services lack source-adjacent unit tests, tests/database lacks concurrency regression tests for RejectBuyRequest/DeleteBuyRequest/UnlockBalance races, and 617-LOC buy_request_service.go is unwired dead duplicate code.
- **DEBT-CORE-01 (MEDIUM)** — `README.md:9-26,35,288; GEMINI.md (missing); metarang.dna.json (missing)`: Missing GEMINI.md and metarang.dna.json, zero CanonicalAuthBridgeService adoption, and drifted English-only README contradicting AGPL-3.0 LICENSE and omitting 3 services.

---

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Priority | Proposed `Task-UID` | Target Repo(s) | Concrete Acceptance Criteria | Exact Verification Command |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CORE-01-AUTH-CRYPTO-AND-GRPC-HARDENING` | `WORLD-OF-METARANG/core-microservices` | Replace math/rand with crypto/rand in token_repository.go and id_generator.go; remove public Kong exposure of POST /api/auth/validate; move OAuth/WS tokens out of query strings; enforce fail-closed UnaryServerInterceptor & StreamServerInterceptor across all 13 gRPC services; fix credentialed CORS reflection in websocket-gateway and k8s Kong config. | `make test-unit && make test-services && make lint` |
| **P0** | `MR-CORE-02-FINANCIAL-CONCURRENCY-AND-OUTBOX` | `WORLD-OF-METARANG/core-microservices` | Wrap RejectBuyRequest, DeleteBuyRequest, handleLimitedFeature, and buyFromRGB in MySQL transactions with FOR UPDATE locks and deterministic IdempotencyKey; fix commercial-service UnlockBalance (delete first + require RowsAffected()==1) and enforce validWalletAsset + decimalFromAmount; pass IdempotencyKey in financial-service WalletAdapter; verify Sadad callback Token before failing orders, redact Sadad logs, implement Transactional Outbox, and remove dead buy_request_service.go. | `make test-database && make test-services` |
| **P0** | `MR-CORE-03-STORAGE-UPLOAD-SECURITY` | `WORLD-OF-METARANG/core-microservices` | Require auth & rate limiting on /api/upload, enforce http.MaxBytesReader, chunk bounds, strict magic-byte/extension allowlists, and nosniff + Content-Disposition: attachment on /uploads/; upgrade storage-service FTP to FTPS with mutex safety and path traversal checks; add USER appuser to storage-service/Dockerfile, remove GOSUMDB=off in all 16 Dockerfiles, add k8s securityContext, and configure HTTP timeouts across all 16 services. | `cd services/storage-service && go test ./... -race && make lint` |
| **P1** | `MR-CORE-04-CANONICAL-AUTH-AND-MTLS-HTTP3` | `WORLD-OF-METARANG/core-microservices + sso-core + shared-contracts + security-http3-api` | Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) with stateless ES256/RS256 JWTs; upgrade shared/pkg/grpc/tls.go to TLS 1.3 + mandatory mTLS by default, enable GRPC_TLS_ENABLED=true, align Kong/Caddy h3 ingress & Idempotency-Key mutations, fix k8s/istio/virtual-services.yaml ports, sync k8s/kong/kong-config.yaml, and add k8s/sitemap-generator-service. | `make kong-validate && make test-unit` |
| **P2** | `MR-CORE-05-CI-GOVERNANCE-AND-DOC-PARITY` | `WORLD-OF-METARANG/core-microservices` | Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]), remove stray query and .gopls/settings.json, add metarang.dna.json, expand tests/database concurrency coverage, and debounce/cache auth-service last_used_at updates. | `make test-all && make lint` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/core-microservices`** (`REPO-019` با مجوز `GNU AGPL-3.0-only`) **ستون فقرات میکروسرویس‌های Go سطح صفر (Tier-0)** منظومه متارنگ است که در قالب یک فضای کاری چندماژوله Go **1.26.0** (`go.work`) شامل **۱۶ میکروسرویس مستقل** (`auth`، `buildings`، `calendar`، `commercial`، `dynasty`، `features`، `financial`، `health-check`، `levels`، `notifications`، `sitemap-generator`، `social`، `storage`، `support`، `training` و `websocket-gateway`)، ماژول مشترک `shared/` (دارای ۱۴ فایل `.proto` و `openapi.yaml` با تطابق ۱۰۰٪ بایت‌به‌بایت با `shared-contracts`)، دروازه Kong 3.0 و مانیفست‌های Kubernetes/Istio سازمان‌دهی شده است. در **۱٬۳۳۵** فایل ثبت‌شده (`۱۶۹٬۸۹۶` خط کد غیرآزمونی در `۶۴۵` ماژول، **۳٬۷۷۳** نماد و **۵۰۴** فایل آزمون با `۲٬۳۸۸` تست)، با وجود ساختار ماژولار قوی، یافته‌های بحرانی زیر احصا شدند: تولید توکن‌های Bearer با `math/rand` غیررمزنگاری همراه با افشای عمومی `/api/auth/validate`، آپلود فایل دلخواه بدون احراز هویت و XSS ذخیره‌شده در `storage-service`، شرایط مسابقه بازپرداخت/خرج دوباره در `features-service` و نبود بررسی `RowsAffected()` در `UnlockBalance`، نبود یا خطاپذیری باز (Fail-Open) رهگیرهای احراز هویت gRPC در ۱۲ از ۱۳ سرویس، پیاده‌سازی صفر درصدی `CanonicalAuthBridgeService`، عدم انطباق با سیاست `security-http3-api` (gRPC متن‌ساده پیش‌فرض و کف TLS 1.2)، تنظیم `GOSUMDB=off` در هر ۱۶ Dockerfile و تناقض لایسنس در README قبلی.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-019` · `WORLD-OF-METARANG/core-microservices` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `backend-distributed` (معماری بک‌اند و سیستم‌های توزیع‌شده) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Backend-Go-Laravel` (`go-grpc-rest-kong-istio-mesh`) | کاتالوگ و تحلیل کد منبع |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`95%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `0e66b3540b94a59cdce52fe5ea94067404e1f8f3` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **1335** فایل (`169,896` خط کد عملیاتی، `2388` آزمون خودکار، `3773` نماد صادرشده) | اسکن مستقیم AST |
| **گروه کاری بله (Bale)** | `repo:core-microservices (team_chat_id: 5703121948, github-bale-router/kv-seed.json)` | `github-bale-router/kv-seed.json` |
| **همتایان قفل اتمی** | `shared-contracts`, `sso-core`, `security-http3-api`, `ai-mcp-server`, `app-reactjs`, `web-nextjs`, `ci-actions` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی، مسیرهای HTTP/gRPC، لایه‌های احراز هویت/پایگاه‌داده و ورک‌فلوهای مخزن `core-microservices` روی کامیت `0e66b3540b94` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/core-microservices.symbols.json` نمایه‌سازی شده‌اند. نمودارهای `mermaid` بخش اول مسیر واقعی درخواست‌ها، تعامل با `shared-contracts` و همتایان اتمی را مستند می‌کنند.

---

### ۳. یافته‌های ممیزی امنیت، احراز هویت و دروازه‌های CI

1. **SEC-CORE-01 (CRITICAL)** — `services/auth-service/internal/repository/token_repository.go:9,84-98,173-183; services/auth-service/internal/handler/http_auth_account.go:225-255; kong/kong.yml:528; shared/pkg/helpers/id_generator.go:59-66`: Predictable bearer access tokens generated with math/rand seeded from time.Now().UnixNano() instead of crypto/rand, combined with publicly exposed unauthenticated POST /api/auth/validate via Kong acting as a live token oracle; shared/pkg/helpers/id_generator.go also uses non-cryptographic math/rand.
2. **SEC-CORE-02 (CRITICAL)** — `services/storage-service/internal/handler/http_handler.go:57-74,109-202,258-285; services/storage-service/internal/service/chunk_manager.go:112-154,223-240; kong/kong.yml:160-191`: Unauthenticated, unthrottled arbitrary file upload on POST /api/upload with unbounded io.ReadAll(file), zero MIME/magic-byte or extension validation, preserved .html/.svg/.js extensions, and inline http.ServeFile serving on /uploads/ without nosniff or Content-Disposition: attachment (Stored XSS + OOM/disk DoS).
3. **SEC-CORE-03 (CRITICAL)** — `services/features-service/internal/service/marketplace_service.go:180-211,306-330,1261-1355`: Double-refund and double-spend race conditions: RejectBuyRequest and DeleteBuyRequest credit buyer wallets via AddBalance without DB transactions, FOR UPDATE locks, or idempotency keys before deleting locked_assets/buy_requests; handleLimitedFeature and buyFromRGB also execute without transactions or rollback refunds.
4. **SEC-CORE-04 (CRITICAL)** — `services/commercial-service/internal/repository/wallet_repository.go:258-378; services/commercial-service/internal/service/wallet_service.go:127-187`: commercial-service UnlockBalance credits wallets before DELETE FROM locked_assets LIMIT 1 and ignores RowsAffected() (phantom balance minting); LockBalance/UnlockBalance skip decimalFromAmount sign/NaN checks (negative LockBalance credits wallet), and legacy repo methods interpolate asset via fmt.Sprintf without validWalletAsset().
5. **SEC-CORE-05 (HIGH)** — `services/{calendar,dynasty,levels,notifications,social,storage,support,training}-service/cmd/server/main.go; services/{buildings,commercial,features,financial}-service/cmd/server/main.go; shared/pkg/auth/interceptor.go:64-67`: 8 of 13 gRPC servers omit auth.UnaryServerInterceptor completely, 4 fail-open if auth-service dial fails at boot, 0/13 attach StreamServerInterceptor, and a single static INTERNAL_SERVICE_SECRET grants unrestricted impersonation across every RPC.
6. **SEC-CORE-06 (HIGH)** — `shared/pkg/grpc/tls.go:15-32,45-75; services/financial-service/internal/service/order_payment.go:159-182; services/financial-service/internal/sadad/client.go:358-364; services/auth-service/internal/service/auth_service.go:392-395; services/websocket-gateway/internal/hub/hub.go:173-176`: Default plaintext gRPC (GRPC_TLS_ENABLED=false, TLS 1.2 floor) and plaintext HTTP/1.1 non-compliant with security-http3-api; unauthenticated Sadad /api/order/callback allows cancelling any pending order via sequential OrderId + dumps raw payment PII/SignData to logs; bearer tokens passed in URL query strings (?token=) on OAuth redirect & WebSocket handshake + credentialed CORS reflection in websocket-gateway & k8s Kong config.
7. **SEC-CORE-07 (MEDIUM)** — `services/*/Dockerfile (all 16: GOSUMDB=off); services/storage-service/{Dockerfile,docker-entrypoint.sh,internal/ftp/client.go}; k8s/istio/virtual-services.yaml; .github/workflows/metarang-core.yml:37; query; .gopls/settings.json`: Supply-chain & infra gaps: GOSUMDB=off in all 16 Dockerfiles, root storage-service entrypoint with chmod 777 fallback and plaintext FTP without mutex, 0/15 k8s securityContext, missing HTTP server timeouts in 13/16 services, broken Istio VirtualService ports (50051/3000), ai-spec-gate missing security-gate dependency, and stray committed artifacts (query, .gopls/settings.json).

---

### ۴. ارزیابی کارایی فرامقیاس (۱۰۰ میلیون+ کاربر) و بدهی فنی

- خلاصه پوشش آزمون فعلی: ۵۰۴ فایل آزمون در services/* و tests/* (۲٬۳۸۸ تابع آزمون و ۹۵٬۷۶۸ خط کد آزمون)؛ نیازمند تولچین Go 1.26.0 برای اجرا؛ سه سرویس commercial و social و training تست واحد مجاور کد ندارند و tests/database تنها ۲ فایل تست همزمانی دارد.
- تمامی نقاط ضعف کارایی، شکاف‌های امنیتی و انحرافات قراردادی با `shared-contracts`، `security-http3-api` و کلاینت‌های همتا به بسته‌های کاری قابل اندازه‌گیری در جدول زیر تبدیل شده‌اند تا امتیاز آمادگی مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | معیار پذیرش دقیق و قابل آزمون | دستور اعتبارسنجی قطعی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-CORE-01-AUTH-CRYPTO-AND-GRPC-HARDENING` | `MR-ALN-07-CORE` | Replace math/rand with crypto/rand in token_repository.go and id_generator.go; remove public Kong exposure of POST /api/auth/validate; move OAuth/WS tokens out of query strings; enforce fail-closed UnaryServerInterceptor & StreamServerInterceptor across all 13 gRPC services; fix credentialed CORS reflection in websocket-gateway and k8s Kong config. | `make test-unit && make test-services && make lint` |
| **P0** | `MR-CORE-02-FINANCIAL-CONCURRENCY-AND-OUTBOX` | `MR-ALN-07-CORE` | Wrap RejectBuyRequest, DeleteBuyRequest, handleLimitedFeature, and buyFromRGB in MySQL transactions with FOR UPDATE locks and deterministic IdempotencyKey; fix commercial-service UnlockBalance (delete first + require RowsAffected()==1) and enforce validWalletAsset + decimalFromAmount; pass IdempotencyKey in financial-service WalletAdapter; verify Sadad callback Token before failing orders, redact Sadad logs, implement Transactional Outbox, and remove dead buy_request_service.go. | `make test-database && make test-services` |
| **P0** | `MR-CORE-03-STORAGE-UPLOAD-SECURITY` | `MR-ALN-07-CORE` | Require auth & rate limiting on /api/upload, enforce http.MaxBytesReader, chunk bounds, strict magic-byte/extension allowlists, and nosniff + Content-Disposition: attachment on /uploads/; upgrade storage-service FTP to FTPS with mutex safety and path traversal checks; add USER appuser to storage-service/Dockerfile, remove GOSUMDB=off in all 16 Dockerfiles, add k8s securityContext, and configure HTTP timeouts across all 16 services. | `cd services/storage-service && go test ./... -race && make lint` |
| **P1** | `MR-CORE-04-CANONICAL-AUTH-AND-MTLS-HTTP3` | `MR-ALN-07-CORE` | Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) with stateless ES256/RS256 JWTs; upgrade shared/pkg/grpc/tls.go to TLS 1.3 + mandatory mTLS by default, enable GRPC_TLS_ENABLED=true, align Kong/Caddy h3 ingress & Idempotency-Key mutations, fix k8s/istio/virtual-services.yaml ports, sync k8s/kong/kong-config.yaml, and add k8s/sitemap-generator-service. | `make kong-validate && make test-unit` |
| **P2** | `MR-CORE-05-CI-GOVERNANCE-AND-DOC-PARITY` | `MR-ALN-07-CORE` | Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]), remove stray query and .gopls/settings.json, add metarang.dna.json, expand tests/database concurrency coverage, and debounce/cache auth-service last_used_at updates. | `make test-all && make lint` |

</div>
