# WORLD-OF-METARANG / `map-web` (`REPO-017`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7b-gis` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `5484ee3887b0a86144906ce66a37656195f9b864` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/map-web` (`REPO-017`, `meli-map-frontend`, `AGPL-3.0-only`) — Standalone MapLibre GL JS 6.16.0 and Three.js 0.186.1 National Map ('Meli MAP') 3D GIS frontend for World of MetaRang (`map.metarang.com`). Ships a self-hosted 93-layer Positron v8 vector style (`public/styleMap.json`), 16-layer OpenMapTiles TileJSON (`public/tile.json`, `z0..z14`), locally bundled MapLibre Web Worker (`maplibre-gl-worker.mjs`), and a custom Three.js WebGL 3D layer rendering Qazvin `.fbx` landmarks (`public/shahid.fbx`, `public/office.fbx`) at `zoom >= 16` via Mercator coordinate transforms while rewriting tile (`/tiles/{z}/{x}/{y}.mvt`) and glyph (`/fonts/{fontstack}/{range}`) URLs to `WORLD-OF-METARANG/map-api` (`https://api-map.metarang.com`).

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-017` · `WORLD-OF-METARANG/map-web` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Spatial-Unity-GIS` (`container-cluster-horizontal`) |
| **Criticality Tier** | `Tier-2-Core-Domain` |
| **Audit Readiness** | **`83%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `5484ee3887b0a86144906ce66a37656195f9b864` |
| **Footprint** | `21` tracked files · `8` non-test source/config modules · `481` LOC · `0` test files (`0` suites) · `18` indexed symbols |
| **Offline-Sovereignty Status** | **`PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)`** (`external_cdn_urls_in_repo: 0`) |
| **Atomic-Lock Peers** | `map-api, geo-maps, app-reactjs, web-nextjs, ci-actions` |
| **Bale Working Group** | `repo:map-web` (`team_chat_id: 5540189949`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `index.html`
- `src/main.js`
- `src/style.css`
- `vite.config.mjs`
- `public/styleMap.json`
- `public/tile.json`
- `nginx.conf`
- `Dockerfile`
- `docker-compose.yml`

Indexed symbols (full `18`-symbol snapshot archived in `code-graph/snapshots/repos/map-web.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `apiBaseUrl` | `constant` | `src/main.js:15` |
| `resolveApiUrl` | `function` | `src/main.js:23` |
| `modelLocations` | `constant` | `src/main.js:28` |
| `loadMapStyle` | `function` | `src/main.js:48` |
| `showStartupError` | `function` | `src/main.js:77` |
| `initializeMap` | `function` | `src/main.js:85` |
| `addModelLocations` | `function` | `src/main.js:117` |
| `createFbxLayer` | `function` | `src/main.js:161` |
| `createFbxLayer.onAdd` | `method` | `src/main.js:176` |
| `createFbxLayer.render` | `method` | `src/main.js:183` |
| `createFbxLayer.onRemove` | `method` | `src/main.js:205` |
| `createFbxLayer.loadModels` | `function` | `src/main.js:225` |
| `createFbxLayer.addModel` | `function` | `src/main.js:275` |
| `createFbxLayer.reportModelError` | `function` | `src/main.js:311` |
| `viteConfig (default export)` | `config` | `vite.config.mjs:5` |
| `styleMap.json (Positron v8 · 93 layers)` | `map_style` | `public/styleMap.json:1` |
| `tile.json (OpenMapTiles TileJSON 2.0.0 · 16 layers)` | `tilejson` | `public/tile.json:1` |

### 3. Layer-3 Cross-Repository Protocol, Contract & Offline-Sovereignty Verification

- **`map_api_tile_and_glyph_contract`:** `src/main.js:15-26, 48-75` resolves relative `/tiles/{z}/{x}/{y}.mvt` (`public/tile.json:3`) and `/fonts/{fontstack}/{range}` (`public/styleMap.json`) against `api-map.metarang.com` (prod) or `VITE_API_BASE_URL` (local). Zero external CDN URLs exist in `map-web`, but offline operation still fails whenever `map-api` misses its MySQL cache.
- **`portal_shared_map_contract`:** `app-reactjs` (`public/tile.json`, `styleMapDark.json`, `styleMapLight.json`, `MapAttribution.jsx`) and `web-nextjs` (`public/tile.json`, `styleMapDark.json`, `styleMapLight.json`) link attribution to `https://map.metarang.com/` and consume the exact same `https://api-map.metarang.com/tiles/{z}/{x}/{y}.mvt` and `/fonts/{fontstack}/{range}` contract.
- **`geo_maps_and_3d_asset_contract`:** `map-web` currently loads two static `.fbx` models (`public/shahid.fbx` 126 KB, `public/office.fbx` 439 KB) hardcoded to Qazvin coordinates (`[50.063924, 36.327383]`, `[50.028717, 36.306468]`) with zero dynamic ingestion of `geo-maps` GeoJSON parcels or `assets-3d-models` `MR-3D-EXEC-V5.0` GLB/KTX2 assets.
- **`offline_sovereignty_assessment` (`PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)`):** Frontend bundle has zero direct third-party CDN links (local MapLibre worker, local style/TileJSON, local FBX models), but suffers cascading offline failure from `map-api`'s CartoCDN pull-through proxy, lacks Service Worker / IndexedDB tile caching, caps vector tiles at `maxzoom: 14`, and locks projection to `mercator` instead of 3D `globe`.

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-MW-01` | **HIGH** | `nginx.conf:1-16; Dockerfile:1-19; .env:1` | **Missing HTTP security headers (CSP/HSTS/XFO), root Nginx with unpinned tags, and tracked `.env` on `main`** *(Commit: `0ef13ed | 2026-10-28 | parsa | refactor: modernize national map frontend (#7)`)* — `nginx.conf:1-16` omits Content-Security-Policy, Strict-Transport-Security, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, gzip/brotli compression, and immutable `Cache-Control` headers; `Dockerfile:1,13` uses floating `node:22-alpine` and `nginx:alpine` images running as `root`; `.env` (`VITE_API_BASE_URL=http://localhost:3001`) is committed on `origin/main` despite `.gitignore:3`, while `.env.example` referenced in `README.md` is missing. |
| `SEC-MW-02` | **HIGH** | `src/main.js:91,117-159,184,226; public/tile.json:8,11` | **Unrendered clickable marker layer (`fbx-model-location-points`), malformed HTML attribution, `maxzoom: 14` cap, and Mercator-only projection** *(Commit: `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)* — `addModelLocations()` (`src/main.js:117-159`) creates GeoJSON source `fbx-model-locations` and binds `click`/`mouseenter`/`mouseleave` handlers to `fbx-model-location-points`, but never calls `map.addLayer()` for that layer—leaving click-to-fly markers completely dead. `public/tile.json:8` embeds invalid JSX-like HTML `&copy; <p style={color:red}>نقشه ملی </p>` in attribution and caps vector tiles at `maxzoom: 14` (forcing overzoom above z14 where FBX models load at `z >= 16`), while `src/main.js:91` locks `projection: { type: 'mercator' }` instead of 3D `globe`. |
| `SEC-MW-03` | **HIGH** | `src/main.js:205-273; public/office.fbx; public/shahid.fbx` | **Legacy uncompressed `.fbx` binaries (`565 KB`), permanent `modelsLoading` lock on fetch failure, and leaked GPU textures in `onRemove()`** *(Commit: `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)* — `loadModels()` dynamically imports Three.js `FBXLoader` for two legacy `.fbx` files (`office.fbx` 439 KB, `shahid.fbx` 126 KB) rather than `MR-3D-EXEC-V5.0` compressed `.glb`/`.ktx2` models; `modelsLoading = true` (`src/main.js:230`) is never reset when individual `loader.load()` callbacks fail asynchronously (`src/main.js:266`), blocking retry; and `onRemove()` (`src/main.js:205-222`) disposes geometries/materials but leaks embedded GPU textures (`material.map`, `normalMap`, etc.). |
| `SEC-MW-04` | **MEDIUM** | `package.json:5-10; .github/workflows/metarang-core.yml:32-46` | **Zero automated tests/lint, CommonJS/ESM mismatch (`"type": "commonjs"`), `1.07 MB` JS chunk, and CI `ai-spec-gate` missing `security-gate`** *(Commit: `0ef13ed | 2026-10-28 | parsa & 5484ee3 | 2026-12-17 | hosseinqadiri`)* — `package.json` omits `test`, `lint`, and `typecheck` scripts (drifting from `map-web.dna.json`), sets `"type": "commonjs"` even though `src/main.js` uses ESM `import`, emits a `1,070.95 kB` main bundle (`>500 kB` Vite threshold), and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated unit/E2E tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci && npm run build` passes cleanly in `1.55s` (`15` modules transformed, `dist/assets/index-*.js` `1,070.95 kB` > `500 kB` chunk warning); `public/styleMap.json` and `public/tile.json` pass strict JSON validation; `node --check src/main.js` fails because `package.json` declares `"type": "commonjs"`.
- **Primary Stack:** Vite 8.3.5 (ESM bundler), MapLibre GL JS 6.16.0 (WebGL + bundled Web Worker), Three.js 0.186.1 (FBXLoader custom 3D layer), Nginx Alpine, Docker Compose

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-MW-01-SOVEREIGN-GLOBE-Z20` | **P0** | `WORLD-OF-METARANG/map-web (atomic peers: map-api, geo-maps)` | Fix dead `fbx-model-location-points` circle/symbol layer in `src/main.js:117-159`, sanitize `public/tile.json:8` attribution HTML, enable MapLibre 3D `globe` projection toggle and `z0..z20` PMTiles/MVT tile consumption from offline `map-api` v2, migrate legacy `.fbx` models to `GLTFLoader` + KTX2/Draco (`MR-3D-EXEC-V5.0`), and release GPU textures + `modelsLoading` on error. | `npm ci && npm run build && npm test` |
| `MR-MW-02-NGINX-SEC-CI` | **P1** | `WORLD-OF-METARANG/map-web (atomic peer: ci-actions)` | Remove tracked `.env` from Git index and add `.env.example`, harden `nginx.conf` with strict CSP/HSTS/XFO/nosniff/gzip/Cache-Control, pin digest-locked non-root Docker images (`nginxinc/nginx-unprivileged`), switch `package.json` to `"type": "module"` with Vitest + ESLint, and update `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `git ls-files --error-unmatch .env 2>/dev/null && exit 1 || true; npm ci && npm run lint && npm test && npm run build` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/map-web`** (`REPO-017`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Spatial-Unity-GIS`** و سطح حیاتی **`Tier-2-Core-Domain`** با امتیاز آمادگی **`83%`** روی کامیت پایه `5484ee3887b0a86144906ce66a37656195f9b864` ممیزی شد. فرانت‌اند مستقل GIS سه‌بعدی «نقشه ملی متارنگ» (`map.metarang.com`) بر پایه MapLibre GL JS `6.16.0` و Three.js `0.186.1` با باندلر Vite `8.3.5`. شامل استایل برداری ۹۳ لایه‌ای Positron v8 (`public/styleMap.json`)، مشخصات ۱۶ لایه‌ای TileJSON (`public/tile.json` تا زوم ۱۴)، Web Worker محلی MapLibre و لایه سفارشی WebGL سه‌بعدی Three.js برای رندر مدل‌های `.fbx` قزوین (`shahid.fbx` و `office.fbx`) در سطح زوم `>= 16`؛ تمام درخواست‌های تایل برداری و فونت را بدون لینک مستقیم به CDN بیرونی به `WORLD-OF-METARANG/map-api` (`https://api-map.metarang.com`) هدایت می‌کند.

- **ابعاد کد منبع:** `21` فایل ردیابی‌شده، `8` ماژول/پیکربندی غیرتست (`481` خط کد)، `0` فایل تست و `18` نماد استخراج‌شده در `code-graph`.
- **وضعیت حاکمیت آفلاین GIS:** `PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)` (`external_cdn_urls_in_repo = 0`).
- **همسایگان قفل اتمی:** `map-api, geo-maps, app-reactjs, web-nextjs, ci-actions` · **گروه بله:** `5540189949`.

### ۲. یافته‌های کلیدی امنیتی، حاکمیت آفلاین و بدهی فنی
- **`SEC-MW-01` (HIGH) — `nginx.conf:1-16; Dockerfile:1-19; .env:1`** *(منشأ کامیت: `0ef13ed | 2026-10-28 | parsa | refactor: modernize national map frontend (#7)`)*: Missing HTTP security headers (CSP/HSTS/XFO), root Nginx with unpinned tags, and tracked `.env` on `main`.
- **`SEC-MW-02` (HIGH) — `src/main.js:91,117-159,184,226; public/tile.json:8,11`** *(منشأ کامیت: `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)*: Unrendered clickable marker layer (`fbx-model-location-points`), malformed HTML attribution, `maxzoom: 14` cap, and Mercator-only projection.
- **`SEC-MW-03` (HIGH) — `src/main.js:205-273; public/office.fbx; public/shahid.fbx`** *(منشأ کامیت: `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)*: Legacy uncompressed `.fbx` binaries (`565 KB`), permanent `modelsLoading` lock on fetch failure, and leaked GPU textures in `onRemove()`.
- **`SEC-MW-04` (MEDIUM) — `package.json:5-10; .github/workflows/metarang-core.yml:32-46`** *(منشأ کامیت: `0ef13ed | 2026-10-28 | parsa & 5484ee3 | 2026-12-17 | hosseinqadiri`)*: Zero automated tests/lint, CommonJS/ESM mismatch (`"type": "commonjs"`), `1.07 MB` JS chunk, and CI `ai-spec-gate` missing `security-gate`.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-MW-01-SOVEREIGN-GLOBE-Z20` (P0):** Fix dead `fbx-model-location-points` circle/symbol layer in `src/main.js:117-159`, sanitize `public/tile.json:8` attribution HTML, enable MapLibre 3D `globe` projection toggle and `z0..z20` PMTiles/MVT tile consumption from offline `map-api` v2, migrate legacy `.fbx` models to `GLTFLoader` + KTX2/Draco (`MR-3D-EXEC-V5.0`), and release GPU textures + `modelsLoading` on error. — دستور راستی‌آزمایی: `npm ci && npm run build && npm test`
- **`MR-MW-02-NGINX-SEC-CI` (P1):** Remove tracked `.env` from Git index and add `.env.example`, harden `nginx.conf` with strict CSP/HSTS/XFO/nosniff/gzip/Cache-Control, pin digest-locked non-root Docker images (`nginxinc/nginx-unprivileged`), switch `package.json` to `"type": "module"` with Vitest + ESLint, and update `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `git ls-files --error-unmatch .env 2>/dev/null && exit 1 || true; npm ci && npm run lint && npm test && npm run build`

</div>
