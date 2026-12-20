# WORLD-OF-METARANG / `map-api` (`REPO-026`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7b-gis` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `108f670422c3023347e1a740f1a659674b07b696` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/map-api` (`REPO-026`, `map-api (Meli MAP Backend)`, `AGPL-3.0-only`) — Vector tile (`.mvt`) and font glyph (`.pbf`) HTTP caching gateway (`api-map.metarang.com`) serving `map-web`, `app-reactjs`, and `web-nextjs` across World of MetaRang. Implemented as a `200`-LOC Node.js 22 Express service (`index.js`) backed by a 2-table MySQL `8.4` `LONGBLOB` cache (`schema.sql`: `tiles`, `fonts`). Critically, despite `.github/readme.md` describing an aspirational 100% local Go/PostGIS/PMTiles zoom-20 architecture, the deployed runtime performs pull-through fetches against external CartoCDN endpoints (`tiles-a.basemaps.cartocdn.com` & `tiles.basemaps.cartocdn.com`) on cache miss, failing offline sovereignty during international internet disruptions.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-026` · `WORLD-OF-METARANG/map-api` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Backend-Go-Laravel` (`container-cluster-horizontal`) |
| **Criticality Tier** | `Tier-2-Core-Domain` |
| **Audit Readiness** | **`83%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `108f670422c3023347e1a740f1a659674b07b696` |
| **Footprint** | `18` tracked files · `6` non-test source/config modules · `344` LOC · `0` test files (`0` suites) · `12` indexed symbols |
| **Offline-Sovereignty Status** | **`CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)`** (`external_cdn_urls_in_repo: 2`) |
| **Atomic-Lock Peers** | `map-web, geo-maps, app-reactjs, web-nextjs, shared-contracts, ci-actions` |
| **Bale Working Group** | `repo:map-api` (`team_chat_id: 5540189949`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `index.js`
- `schema.sql`
- `Dockerfile`
- `docker-compose.yml`
- `vercel.json`
- `.env.example`

Indexed symbols (full `12`-symbol snapshot archived in `code-graph/snapshots/repos/map-api.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `allowedOrigins` | `constant` | `index.js:6` |
| `scheduleReconnect` | `function` | `index.js:16` |
| `handleDisconnect` | `function` | `index.js:27` |
| `query` | `function` | `index.js:53` |
| `baseUrl (CartoCDN upstream)` | `constant` | `index.js:67` |
| `downloadTile` | `function` | `index.js:70` |
| `GET /health` | `http_endpoint` | `index.js:80` |
| `GET /tiles/:zoom/:x/:y` | `http_endpoint` | `index.js:84` |
| `downloadFontData` | `function` | `index.js:124` |
| `GET /fonts/:fontStack/:fontRange` | `http_endpoint` | `index.js:171` |
| `map_main.{tiles,fonts}` | `sql_schema` | `schema.sql:4` |

### 3. Layer-3 Cross-Repository Protocol, Contract & Offline-Sovereignty Verification

- **`active_consumer_mesh`:** Actively consumed in production by `map-web` (`src/main.js`), `app-reactjs` (`public/tile.json`, `styleMapDark.json`, `styleMapLight.json`), and `web-nextjs` (`public/tile.json`, `styleMapDark.json`, `styleMapLight.json`, `tests/e2e/crawl.spec.ts`) via `GET /tiles/{z}/{x}/{y}.mvt` and `GET /fonts/{fontstack}/{range}`.
- **`shared_contracts_drift`:** Zero OpenAPI 3.1 or `.proto` definitions for `map-api` exist in `WORLD-OF-METARANG/shared-contracts`; `.github/readme.md` specifies `/api/v1/tiles/{z}/{x}/{y}.pbf`, `/api/v1/metadata`, `/api/v1/sprites/{sprite}.json`, `/api/v1/geocode/search`, `/api/v1/geocode/reverse`, and `/api/v1/health`, none of which are implemented in `index.js`.
- **`upstream_external_dependency`:** `index.js:67-78` hardcodes `https://tiles-a.basemaps.cartocdn.com/vectortiles/carto.streets/v1/` and `index.js:155` hardcodes `https://tiles.basemaps.cartocdn.com/fonts/`—breaking offline sovereignty whenever uncached tiles or glyph ranges are requested.
- **`offline_sovereignty_assessment` (`CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)`):** CRITICAL offline-sovereignty gap: uncached tiles and font glyphs require live egress to CartoCDN (`basemaps.cartocdn.com`). Zero local PMTiles/MBTiles reader, zero local glyph/sprite disk store, zero PostGIS spatial DB, and zero zoom-0..20 pre-baked archive exist in runtime code.

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-MA-01` | **CRITICAL** | `index.js:67-78, 84-122, 154-195; .github/readme.md:1-130` | **Hard runtime dependency on external CartoCDN (zero offline sovereignty) & complete spec-to-code divergence vs `.github/readme.md`** *(Commit: `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9); fbce50e | 2026-11-16 | Hossein Ghadiri`)* — `downloadTile()` (`index.js:67-78`) and `downloadFontData()` (`index.js:154-169`) fetch uncached MVT vector tiles and PBF glyphs from external `tiles-a.basemaps.cartocdn.com` / `tiles.basemaps.cartocdn.com`. During international internet outages or CDN blocks, every cache miss returns HTTP `500` across `map-web`, `app-reactjs`, and `web-nextjs`. Meanwhile `.github/readme.md` documents a non-existent 100% offline Go/PostGIS/PMTiles zoom-20 architecture (`cmd/`, `internal/`, `data/tiles/`, `/api/v1/geocode/*`). |
| `SEC-MA-02` | **HIGH** | `index.js:70-122, 171-195` | **Unbounded tile coordinates (`z/x/y`), missing rate limiting, missing `timeout`/`maxRedirects` in `downloadTile()`, and MySQL disk-exhaustion DoS** *(Commit: `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9)`)* — `GET /tiles/:zoom/:x/:y` (`index.js:84-99`) checks only `/^\d+$/` and `Number.isSafeInteger`, never bounding `0 <= zoom <= 20` or `0 <= x,y < 2^zoom`; `downloadTile()` (`index.js:72-76`) calls `axios()` with NO `timeout` and NO `maxRedirects: 0` (unlike `downloadFontData()` at lines 164-165); there is zero rate limiting (`express-rate-limit` absent) and no storage quota/eviction on MySQL `LONGBLOB` tables, allowing unauthenticated attackers to exhaust upstream quotas and fill the MySQL disk. |
| `SEC-MA-03` | **HIGH** | `index.js:11-65, 80-82; .env.example:3` | **Single non-pooled MySQL connection, fake `/health` probe, malformed `CORS_ORIGIN` token (`5175`), and missing HTTP security/cache headers** *(Commit: `00cdb48 | 2026-10-28 | parsa & eeda109 | 2026-11-16 | parsa | fix: cors (#23)`)* — `handleDisconnect()` (`index.js:27-51`) opens a single `mysql.createConnection()` instead of `mysql.createPool()`, serializing all concurrent spatial tile queries across 3 frontend apps and risking dropped queries during reconnect; `GET /health` (`index.js:80-82`) never pings MySQL; `.env.example:3` contains a broken bare origin `5175` and insecure `http://` production origins (`http://map.metarang.com`, `http://world.metarang.com`); Express omits `helmet`, `X-Powered-By` removal, `Cache-Control`, `ETag`, and `Content-Encoding`. |
| `SEC-MA-04` | **MEDIUM** | `package.json:1-14; Dockerfile:1-14; vercel.json:1-16; .github/workflows/metarang-core.yml:32-46` | **Zero automated tests, unnamed `package.json`, root unpinned Docker container, stale `vercel.json`, and CI `ai-spec-gate` missing `security-gate`** *(Commit: `66e7a23 | 2026-11-17 | parsa; f6267ba | 2026-06-20 | root; 108f670 | 2026-12-17 | hosseinqadiri`)* — `package.json` lacks `name`, `version`, `test`, and `lint` scripts; `Dockerfile:1` uses floating `docker.arvancloud.ir/node:22-alpine` as `root` without `HEALTHCHECK`; legacy `vercel.json` is incompatible with stateful MySQL caching; no OpenAPI 3.1 contract exists in `shared-contracts`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated unit/integration tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci --omit=dev` installs `96` lockfile packages cleanly and `node --check index.js` exits `0`; `package.json` and `vercel.json` pass `python3 -m json.tool`.
- **Primary Stack:** Node.js 22 (Express 4.22.3, Axios 1.21.0, MySQL2 3.24.6, CORS 2.8.5), MySQL 8.4 LONGBLOB cache (`schema.sql`), Docker Compose (`docker.arvancloud.ir/node:22-alpine`)

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-MA-01-OFFLINE-PMTILES-Z20` | **P0** | `WORLD-OF-METARANG/map-api (atomic peers: map-web, geo-maps, shared-contracts)` | Eliminate hard CartoCDN runtime egress by introducing a 100% local PMTiles/MBTiles (`z0..z20`) + local glyph/sprite disk engine (with explicit `OFFLINE_ONLY=true` sovereign mode), publish OpenAPI 3.1 spec in `shared-contracts/openapi/map-api/openapi.yaml`, and reconcile `.github/readme.md` with actual implemented routes (`/tiles`, `/fonts`, `/api/v1/*`). | `OFFLINE_ONLY=true npm test && ! grep -q 'basemaps.cartocdn.com' index.js` |
| `MR-MA-02-POOL-RATELIMIT-HARDEN` | **P1** | `WORLD-OF-METARANG/map-api (atomic peer: ci-actions)` | Replace `mysql.createConnection` with `mysql.createPool`, enforce `0 <= zoom <= 20` and `0 <= x,y < 2^zoom`, add `express-rate-limit`, `helmet`, `Cache-Control`/`ETag`, `timeout` + `maxRedirects: 0` on upstream fetches, real DB ping on `/health`, remove invalid `5175` from `.env.example`, remove stale `vercel.json`, add Node `node:test` unit suite, and fix `metarang-core.yml` `needs: [governance, security-gate]`. | `npm ci && npm test && node --check index.js` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/map-api`** (`REPO-026`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Backend-Go-Laravel`** و سطح حیاتی **`Tier-2-Core-Domain`** با امتیاز آمادگی **`83%`** روی کامیت پایه `108f670422c3023347e1a740f1a659674b07b696` ممیزی شد. درگاه HTTP سرویس‌دهی و کشینگ تایل‌های برداری (`.mvt`) و گلیف‌های فونت (`.pbf`) نقشه ملی متارنگ (`api-map.metarang.com`) که مصرف‌کنندگان `map-web`، `app-reactjs` و `web-nextjs` را تغذیه می‌کند. پیاده‌سازی واقعی مخزن یک سرویس ۲۰۰ خطی Node.js 22 / Express (`index.js`) متصل به کش دو جدولی MySQL `8.4` (`schema.sql`: `tiles` و `fonts`) است. نکته بحرانی اینکه برخلاف سند آرمانی `.github/readme.md` (معماری ۱۰۰٪ محلی Go + PostGIS + PMTiles تا زوم ۲۰)، کد اجرایی فعلی هنگام Cache Miss به CDN خارجی Carto (`basemaps.cartocdn.com`) متصل می‌شود و در قطعی اینترنت بین‌الملل، حاکمیت آفلاین نقشه را نقض می‌کند.

- **ابعاد کد منبع:** `18` فایل ردیابی‌شده، `6` ماژول/پیکربندی غیرتست (`344` خط کد)، `0` فایل تست و `12` نماد استخراج‌شده در `code-graph`.
- **وضعیت حاکمیت آفلاین GIS:** `CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)` (`external_cdn_urls_in_repo = 2`).
- **همسایگان قفل اتمی:** `map-web, geo-maps, app-reactjs, web-nextjs, shared-contracts, ci-actions` · **گروه بله:** `5540189949`.

### ۲. یافته‌های کلیدی امنیتی، حاکمیت آفلاین و بدهی فنی
- **`SEC-MA-01` (CRITICAL) — `index.js:67-78, 84-122, 154-195; .github/readme.md:1-130`** *(منشأ کامیت: `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9); fbce50e | 2026-11-16 | Hossein Ghadiri`)*: Hard runtime dependency on external CartoCDN (zero offline sovereignty) & complete spec-to-code divergence vs `.github/readme.md`.
- **`SEC-MA-02` (HIGH) — `index.js:70-122, 171-195`** *(منشأ کامیت: `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9)`)*: Unbounded tile coordinates (`z/x/y`), missing rate limiting, missing `timeout`/`maxRedirects` in `downloadTile()`, and MySQL disk-exhaustion DoS.
- **`SEC-MA-03` (HIGH) — `index.js:11-65, 80-82; .env.example:3`** *(منشأ کامیت: `00cdb48 | 2026-10-28 | parsa & eeda109 | 2026-11-16 | parsa | fix: cors (#23)`)*: Single non-pooled MySQL connection, fake `/health` probe, malformed `CORS_ORIGIN` token (`5175`), and missing HTTP security/cache headers.
- **`SEC-MA-04` (MEDIUM) — `package.json:1-14; Dockerfile:1-14; vercel.json:1-16; .github/workflows/metarang-core.yml:32-46`** *(منشأ کامیت: `66e7a23 | 2026-11-17 | parsa; f6267ba | 2026-06-20 | root; 108f670 | 2026-12-17 | hosseinqadiri`)*: Zero automated tests, unnamed `package.json`, root unpinned Docker container, stale `vercel.json`, and CI `ai-spec-gate` missing `security-gate`.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-MA-01-OFFLINE-PMTILES-Z20` (P0):** Eliminate hard CartoCDN runtime egress by introducing a 100% local PMTiles/MBTiles (`z0..z20`) + local glyph/sprite disk engine (with explicit `OFFLINE_ONLY=true` sovereign mode), publish OpenAPI 3.1 spec in `shared-contracts/openapi/map-api/openapi.yaml`, and reconcile `.github/readme.md` with actual implemented routes (`/tiles`, `/fonts`, `/api/v1/*`). — دستور راستی‌آزمایی: `OFFLINE_ONLY=true npm test && ! grep -q 'basemaps.cartocdn.com' index.js`
- **`MR-MA-02-POOL-RATELIMIT-HARDEN` (P1):** Replace `mysql.createConnection` with `mysql.createPool`, enforce `0 <= zoom <= 20` and `0 <= x,y < 2^zoom`, add `express-rate-limit`, `helmet`, `Cache-Control`/`ETag`, `timeout` + `maxRedirects: 0` on upstream fetches, real DB ping on `/health`, remove invalid `5175` from `.env.example`, remove stale `vercel.json`, add Node `node:test` unit suite, and fix `metarang-core.yml` `needs: [governance, security-gate]`. — دستور راستی‌آزمایی: `npm ci && npm test && node --check index.js`

</div>
