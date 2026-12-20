# WORLD-OF-METARANG / `world-3d-server` (`REPO-029`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7a-spatial` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `d9c507b86296a2f5469cfc8c12427370d3596cd1` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/world-3d-server` (`REPO-029`, `metaverse-grpc-server`, `AGPL-3.0-only`) — Production monorepo for the MetaRang 3D Metaverse backend, native gRPC & bidirectional gRPC-Streaming realtime engine (`metaverse.v1.AuthService`, `HealthService`, `RealtimeStreamService.Open`), WebSocket gameplay router, Dedicated Linux Game Server allocator & warm-pool manager (`gameServerControl` + single-use client tickets + service tokens), RS256 JWT + `/.well-known/jwks.json` authority, AES-256-GCM encrypted `sso-core`/microservice OAuth bridge, Envoy `1.32.2` gRPC-Web & Nginx Brotli WebGL edge configs, and a 77-module Voice V4–V8 + Directional Routing + NPC Voice Publisher (`metaverse.voice.npc.v1.VoiceNpcPublisher`) subsystem.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-029` · `WORLD-OF-METARANG/world-3d-server` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Spatial-Unity-GIS` (`nodejs-grpc-envoy-dedicated-gameserver`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`95%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `d9c507b86296a2f5469cfc8c12427370d3596cd1` |
| **Footprint** | `300` tracked files · `211` non-test modules · `53,392` non-test LOC · `24` test files (`9` executable suites) · `785` indexed exported symbols |
| **Atomic-Lock Peers** | `world-3d-client, shared-contracts, core-microservices, sso-core, ai-npc-engine, ci-actions` |
| **Bale Working Group** | `repo:world-3d-server` (`team_chat_id: 4662887635`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `server/src/index.js`
- `server/src/transport/grpc/server.js`
- `server/src/realTime/index.js`
- `server/src/gameServerControl/attachGameServerControl.js`
- `server/src/gameServerControl/tools/warmPoolKeepAlive.js`
- `server/src/http/jwks.js`
- `server/src/voice/bootstrap/createVoiceRuntimeServices.js`
- `server/src/voice/directional/voiceDirectionalRoutingExtension.js`
- `server/src/voice/npc/voiceNpcPublisher.proto`
- `infrastructure/envoy/envoy.vps.yaml`
- `infrastructure/nginx/sites-available/metaverse-server`
- `infrastructure/pm2/ecosystem.config.cjs`
- `infrastructure/systemd/pm2-world3d.service`
- `infrastructure/systemd/envoy-metaverse.service`

Representative indexed symbols (full `785`-symbol snapshot archived in `code-graph/snapshots/repos/world-3d-server.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `AuthService` | `proto_service` | `server/protos/auth/auth.proto:8` |
| `RegisterRequest` | `proto_message` | `server/protos/auth/auth.proto:26` |
| `LoginRequest` | `proto_message` | `server/protos/auth/auth.proto:32` |
| `RefreshRequest` | `proto_message` | `server/protos/auth/auth.proto:37` |
| `GetUserDataRequest` | `proto_message` | `server/protos/auth/auth.proto:41` |
| `LogoutRequest` | `proto_message` | `server/protos/auth/auth.proto:46` |
| `LogoutAllDevicesRequest` | `proto_message` | `server/protos/auth/auth.proto:50` |
| `RegisterResponse` | `proto_message` | `server/protos/auth/auth.proto:59` |
| `LoginResponse` | `proto_message` | `server/protos/auth/auth.proto:68` |
| `RefreshResponse` | `proto_message` | `server/protos/auth/auth.proto:77` |
| `GetUserDataResponse` | `proto_message` | `server/protos/auth/auth.proto:86` |
| `LogoutResponse` | `proto_message` | `server/protos/auth/auth.proto:92` |
| `GetMicroserviceUserDataRequest` | `proto_message` | `server/protos/auth/auth.proto:97` |
| `MicroserviceUserProfile` | `proto_message` | `server/protos/auth/auth.proto:100` |
| `GetMicroserviceUserDataResponse` | `proto_message` | `server/protos/auth/auth.proto:109` |
| `Empty` | `proto_message` | `server/protos/common/common.proto:7` |
| `Error` | `proto_message` | `server/protos/common/common.proto:9` |
| `User` | `proto_message` | `server/protos/common/user.proto:7` |
| `HealthService` | `proto_service` | `server/protos/health.proto:9` |
| `HealthReply` | `proto_message` | `server/protos/health.proto:13` |
| `RealtimeEnvelope` | `proto_message` | `server/protos/realtime/realtime.proto:5` |
| `RealtimeService` | `proto_service` | `server/protos/realtime/realtime.proto:14` |
| `RealtimeStreamService` | `proto_service` | `server/protos/realtime/realtime_stream.proto:9` |
| `RealtimeRawJson` | `proto_message` | `server/protos/realtime/realtime_stream.proto:15` |
| `VoiceNpcPublisher` | `proto_service` | `server/src/voice/npc/voiceNpcPublisher.proto:4` |
| `VoiceNpcListener` | `proto_message` | `server/src/voice/npc/voiceNpcPublisher.proto:11` |
| `VoiceNpcSessionRequest` | `proto_message` | `server/src/voice/npc/voiceNpcPublisher.proto:16` |
| `VoiceNpcSessionResult` | `proto_message` | `server/src/voice/npc/voiceNpcPublisher.proto:26` |
| `VoiceNpcFrame` | `proto_message` | `server/src/voice/npc/voiceNpcPublisher.proto:32` |

### 3. Layer-3 Cross-Repository Protocol & Contract Verification

- **`shared_contracts_world3d_parity`:** 100% BYTE-FOR-BYTE SHA-256 PARITY verified across all 7 `.proto` files (`auth.proto` `dbb26f24e4979c3f`, `common.proto` `4193d2082d527b41`, `user.proto` `a99814c6567768b9`, `health.proto` `5d2345cee1f5a742`, `realtime.proto` `810307fb889d83b7`, `realtime_stream.proto` `fcdb4be38b274794`, `voiceNpcPublisher.proto` `19010f8031b7ff9e`) against `WORLD-OF-METARANG/shared-contracts/proto/world3d/**`.
- **`ai_npc_engine_voice_bridge`:** `server/src/voice/npc/voiceNpcPublisher.proto` (`metaverse.voice.npc.v1.VoiceNpcPublisher`: `AuthorizeSession`, `Publish`, `SetRecordingConsent`, `CloseSession`) defines the Opus streaming ingress contract for `ai-npc-engine` LiveKit/voice agents.
- **`sso_and_core_microservices_bridge`:** `server/src/integrations/microservice/microservice.config.js` integrates with `accounts.irpsc.com` (`/oauth/token`, `/api/me`, `/api/features/build/completed`) encrypting cached OAuth tokens at rest via `scryptSync` + `AES-256-GCM` (`microserviceToken.crypto.js`).
- **`world_3d_client_edge_bridge`:** Nginx (`infrastructure/nginx/sites-available/metaverse-server`) terminates TLS for `dev-world-3d.metarang.com`, serves Unity WebGL Brotli assets (`/game/*.wasm.br`, `*.data.br`, `*.js.br`), proxies `/metaverse.v1.*` through Envoy (`127.0.0.1:8081`), and proxies `/health` + WebSocket to Node.js (`127.0.0.1:8080`).

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics

| Finding ID | Severity | File / Line Anchor | Forensic Evidence & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-W3S-01` | **HIGH** | `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13` | **Production Envoy CORS allows plaintext `http://localhost:3000/3001` & Nginx serves `/completed-buildings.json` with wildcard `*`** — The production VPS Envoy configuration whitelists four local HTTP origins (`http://localhost:3000`, `http://127.0.0.1:3000`, `http://localhost:3001`, `http://127.0.0.1:3001`) alongside `https://dev-world-3d.metarang.com`, while Nginx exposes `/completed-buildings.json` with `Access-Control-Allow-Origin "*"`. |
| `SEC-W3S-02` | **HIGH** | `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js` | **7/7 `gameServerControl` selftests fail due to 64-char secret policy drift & missing `npm test` script in `server/package.json`** — `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars`, breaking all 7 committed `gameServerControl/*.selftest.js` suites (which pass 26-char secrets like `phase1_selftest_secret_123`). Furthermore, `server/package.json:7-9` defines only `"start": "nodemon src/index.js"` with no `test` script, so `ci-actions@v2` `ci-node` cannot execute either the passing voice suites or the broken control-plane selftests. |
| `SEC-W3S-03` | **MEDIUM** | `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3` | **Hardcoded staging/legacy host defaults (`dev-world-3d.metarang.com`, `accounts.irpsc.com`) and single static JWKS key without key-ring rotation** — Nginx server config targets `dev-world-3d.metarang.com` and microservice defaults point to `accounts.irpsc.com`; `server/src/http/jwks.js` exposes a single static RSA public key from disk without dual-key zero-downtime rotation. |
| `SEC-W3S-04` | **HIGH** | `.github/workflows/metarang-core.yml:16-36` | **CI workflow `ai-spec-gate` missing `security-gate` dependency & overly broad top-level `write` permissions** — `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, risking concurrent Gemini `429` rate-limit collisions with `security-gate/ai-redteam`, and top-level permissions grant `contents/pull-requests/issues/security-events: write` across all jobs. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 24 test/selftest JS scripts across voice & gameServerControl: 2/2 Voice suites (`runVoiceProtocolV1Tests.js`, `runVoiceCompleteRoadmapTests.js`) PASS (`rc=0`), while 7/7 `gameServerControl/*.selftest.js` scripts FAIL (`rc=1`) because `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars` whereas selftest fixtures still pass 26-char secrets; `server/package.json` omits a `test` script entirely.
- **Primary Stack:** Node.js 22.22.3 (ESM), @grpc/grpc-js ^1.12.0, @grpc/proto-loader ^0.7.13, ws ^8.19.0, Mongoose ^9.1.5 (MongoDB 8.0.23), jsonwebtoken ^9.0.2 (RS256 + JWKS), bcryptjs ^2.4.3, Envoy 1.32.2 (gRPC-Web), Nginx 1.18.0 (Brotli WebGL), PM2 7.0.1, Unity Linux Dedicated Game Server

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-W3S-01-TEST-RUNNER` | **P0** | `WORLD-OF-METARANG/world-3d-server` | Update all 7 `server/src/gameServerControl/*.selftest.js` test fixtures to >=64-char test secrets and wire `npm test` in `server/package.json` to execute both `gameServerControl` selftests and `src/voice/tests/runVoice*Tests.js` cleanly in CI. | `cd server && npm test` |
| `MR-W3S-02-EDGE-HARDEN` | **P1** | `WORLD-OF-METARANG/world-3d-server (atomic peer: world-3d-client, ci-actions)` | Remove `http://localhost:*` / `127.0.0.1:*` CORS origins from `infrastructure/envoy/envoy.vps.yaml`, restrict Nginx `/completed-buildings.json` CORS to MetaRang origins, implement multi-key JWKS rotation in `server/src/http/jwks.js`, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). | `! grep -q 'http://localhost' infrastructure/envoy/envoy.vps.yaml && grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/world-3d-server`** (`REPO-029`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Spatial-Unity-GIS`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`95%`** روی کامیت پایه `d9c507b86296a2f5469cfc8c12427370d3596cd1` ممیزی شد. مونوریپوی تولیدی سرور متاورس سه‌بعدی متارنگ شامل بک‌اند Node.js 22 ESM، موتور gRPC نیتیو و استریم دوطرفه بلادرنگ (`AuthService`، `HealthService` و `RealtimeStreamService.Open`)، مسیریاب WebSocket، سامانه تخصیص و استخر گرم سرور اختصاصی لینوکس (`gameServerControl` با تیکت یک‌بارمصرف و توکن سرویس)، مرجع `RS256 JWT` و `/.well-known/jwks.json`، پل رمزنگاری‌شده AES-256-GCM با `sso-core`/میکروسرویس‌ها، پیکربندی Envoy `1.32.2` (gRPC-Web) و Nginx (سرو WebGL با Brotli) و زیرسامانه ۷۷ ماژولی صوت V4–V8، مسیریابی جهت‌دار و ناشر صوت NPC (`VoiceNpcPublisher`).

- **ابعاد کد منبع:** `300` فایل ردیابی‌شده، `211` ماژول غیرتست (`53,392` خط کد)، `24` فایل تست/خودآزمون و `785` نماد استخراج‌شده در `code-graph`.
- **همسایگان قفل اتمی:** `world-3d-client, shared-contracts, core-microservices, sso-core, ai-npc-engine, ci-actions` · **گروه بله:** `4662887635`.

### ۲. یافته‌های کلیدی امنیتی، پروتکلی و بدهی فنی
- **`SEC-W3S-01` (HIGH) — `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13`:** Production Envoy CORS allows plaintext `http://localhost:3000/3001` & Nginx serves `/completed-buildings.json` with wildcard `*`.
- **`SEC-W3S-02` (HIGH) — `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js`:** 7/7 `gameServerControl` selftests fail due to 64-char secret policy drift & missing `npm test` script in `server/package.json`.
- **`SEC-W3S-03` (MEDIUM) — `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3`:** Hardcoded staging/legacy host defaults (`dev-world-3d.metarang.com`, `accounts.irpsc.com`) and single static JWKS key without key-ring rotation.
- **`SEC-W3S-04` (HIGH) — `.github/workflows/metarang-core.yml:16-36`:** CI workflow `ai-spec-gate` missing `security-gate` dependency & overly broad top-level `write` permissions.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-W3S-01-TEST-RUNNER` (P0):** Update all 7 `server/src/gameServerControl/*.selftest.js` test fixtures to >=64-char test secrets and wire `npm test` in `server/package.json` to execute both `gameServerControl` selftests and `src/voice/tests/runVoice*Tests.js` cleanly in CI. — دستور راستی‌آزمایی: `cd server && npm test`
- **`MR-W3S-02-EDGE-HARDEN` (P1):** Remove `http://localhost:*` / `127.0.0.1:*` CORS origins from `infrastructure/envoy/envoy.vps.yaml`, restrict Nginx `/completed-buildings.json` CORS to MetaRang origins, implement multi-key JWKS rotation in `server/src/http/jwks.js`, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `! grep -q 'http://localhost' infrastructure/envoy/envoy.vps.yaml && grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml`

</div>
