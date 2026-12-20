# WORLD-OF-METARANG / `geo-maps` (`REPO-027`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7b-gis` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `45114abc79b801ee7a3ccc1b6b4adaaf7e85c334` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/geo-maps` (`REPO-027`, `Metaverse-Rang-Geographical-Maps`, `AGPL-3.0-only`) — Official open-source offline-sovereign geospatial polygon archive for World of MetaRang (`REPO-027`), housing `356` tracked files including `176` `.geojson` feature collections (`6.21 MB`, `9,386` `MultiPolygon` features across 10 standardized parcel attributes: `id`, `owner`, `karbari`, `Region`, `stability`, `rgb`, `density`, `date`, `area`, `address`) and `176` paired QGIS `3.26.0` `.qmd` metadata sidecars for Ariana Island (`Airport`, `Park`, `Tejari`, `ArianaTower F1..F40`, `OneTower F0..F51`, `ZeroTower F1..F12`, `MiddleTower F1..F7`). Forensic scan revealed critical CRS non-conformance (`174/176` files in projected `EPSG:32640` UTM 40N meters vs. `2/176` in RFC 7946 `CRS84`), `124` exact SHA-256 duplicate files between root directories and `Earh/AryanaIsland/`, and `1` non-UTF-8 `.qmd` XML failure (`TowerOne_F0.qmd`).

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-027` · `WORLD-OF-METARANG/geo-maps` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Spatial-Unity-GIS` (`declarative-schema-or-ci`) |
| **Criticality Tier** | `Tier-2-Core-Domain` |
| **Audit Readiness** | **`86%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `45114abc79b801ee7a3ccc1b6b4adaaf7e85c334` |
| **Footprint** | `356` tracked files · `1` non-test source/config modules · `60` LOC · `0` test files (`0` suites) · `16` indexed symbols |
| **Offline-Sovereignty Status** | **`SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION`** (`external_cdn_urls_in_repo: 0`) |
| **Atomic-Lock Peers** | `map-web, map-api, core-microservices, world-3d-client, ci-actions` |
| **Bale Working Group** | `repo:geo-maps` (`team_chat_id: 4677517077`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `Earh/AryanaIsland/Airport/airport.geojson`
- `Earh/AryanaIsland/ArianaTower/ArianaTower_F1.geojson`
- `Earh/AryanaIsland/MiddleTower/MiddleTower_F1.geojson`
- `Earh/AryanaIsland/OneTower/TowerOne_F0.geojson`
- `Earh/AryanaIsland/Park/park.geojson`
- `Earh/AryanaIsland/Tejari/tejari.geojson`
- `Earh/AryanaIsland/ZeroTower/ZeroTower_F1.geojson`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `16`-symbol snapshot archived in `code-graph/snapshots/repos/geo-maps.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `Dataset::Earh/AryanaIsland/Airport (1 layer · CRS84)` | `geojson_dataset` | `Earh/AryanaIsland/Airport/airport.geojson:1` |
| `Dataset::Earh/AryanaIsland/ArianaTower (40 floors · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/ArianaTower/ArianaTower_F1.geojson:1` |
| `Dataset::Earh/AryanaIsland/MiddleTower (7 floors · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/MiddleTower/MiddleTower_F1.geojson:1` |
| `Dataset::Earh/AryanaIsland/OneTower (52 floors · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/OneTower/TowerOne_F0.geojson:1` |
| `Dataset::Earh/AryanaIsland/Park (1 layer · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/Park/park.geojson:1` |
| `Dataset::Earh/AryanaIsland/Tejari (1 layer · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/Tejari/tejari.geojson:1` |
| `Dataset::Earh/AryanaIsland/ZeroTower (12 floors · EPSG:32640)` | `geojson_dataset` | `Earh/AryanaIsland/ZeroTower/ZeroTower_F1.geojson:1` |
| `LegacyDuplicate::airport (1 file · SHA-256 dup)` | `geojson_dataset` | `airport/airport.geojson:1` |
| `LegacyDuplicate::aryana-tower (40 files · SHA-256 dup)` | `geojson_dataset` | `aryana-tower/F1.geojson:1` |
| `LegacyDuplicate::middle-tower (7 files · SHA-256 dup)` | `geojson_dataset` | `middle-tower/F1.geojson:1` |
| `LegacyDuplicate::park (1 file · SHA-256 dup)` | `geojson_dataset` | `park/park.geojson:1` |
| `LegacyDuplicate::tejari (1 file · SHA-256 dup)` | `geojson_dataset` | `tejari/tejari.geojson:1` |
| `LegacyDuplicate::zero-tower (12 files · SHA-256 dup)` | `geojson_dataset` | `zero-tower/F1.geojson:1` |
| `ParcelSchema::{id,owner,karbari,Region,stability,rgb,density,date,area,address}` | `property_schema` | `Earh/AryanaIsland/ArianaTower/ArianaTower_F1.geojson:5` |
| `QGISMetadataSidecar::*.qmd (176 XML files)` | `qmd_metadata` | `Earh/AryanaIsland/ArianaTower/ArianaTower_F1.qmd:1` |

### 3. Layer-3 Cross-Repository Protocol, Contract & Offline-Sovereignty Verification

- **`parcel_property_contract`:** Every single one of the `9,386` `MultiPolygon` features across all `176` `.geojson` files exposes a uniform 10-field parcel schema (`id`, `owner='rgb'`, `karbari` in `{'t':9368,'n':14,'g':2,'s':2}`, `Region='1'`, `stability`, `rgb` in `{'h':5668,'k':1892,'i':1808,'nr':14,'gl':2,'fx':2}`, `density`, `date`, `area`, `address`), matching MetaRang VOD land-use codes.
- **`web_and_vector_tile_ingestion_contract`:** BROKEN FOR 174/176 FILES: `map-web` (MapLibre GL JS), `app-reactjs`, `web-nextjs`, and Tippecanoe PMTiles compilers expect RFC 7946 WGS84 lon/lat (`EPSG:4326`), whereas `174` datasets store UTM Zone 40N projected coordinates (`EPSG:32640`, `[217853..221823, 2791948..2795638]`) and only `airport.geojson` (`2` files) uses `OGC:1.3:CRS84` (`[54.228015, 25.210513, 54.240532, 25.217893]`).
- **`core_microservices_and_unity_contract`:** Provides authoritative static polygon geometry for Ariana Island (`ar-`) multi-story towers (`111` tower floors across 4 towers) and land-use zones intended for `core-microservices/features-service` and `world-3d-client`; planned `qa31` (Qazvin) and `to11` (Greater Tunb) datasets are not yet committed.
- **`offline_sovereignty_assessment` (`SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION`):** 100% self-contained offline geospatial dataset (`6.21 MB`, zero external network/API dependencies), ready for local QGIS/PostGIS/Tippecanoe pipelines once `174` `EPSG:32640` files are reprojected to RFC 7946 `EPSG:4326`, `124` root duplicates are deduplicated, and `Earh/` is migrated to `Earth/`.

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-GM-01` | **HIGH** | `Earh/AryanaIsland/{ArianaTower,MiddleTower,OneTower,Park,Tejari,ZeroTower}/*.geojson (174/176 files)` | **RFC 7946 CRS violation — `174` of `176` GeoJSON files are projected in `EPSG:32640` (UTM 40N meters) instead of WGS84 (`EPSG:4326`)** *(Commit: `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15); 299a22b | 2026-11-06 | theAwmin`)* — Only `2` files (`Earh/AryanaIsland/Airport/airport.geojson` and `airport/airport.geojson`) use WGS84 `OGC:1.3:CRS84` (`[54.228015, 25.210513, 54.240532, 25.217893]`). The remaining `174` GeoJSON files declare legacy `urn:ogc:def:crs:EPSG::32640` with meter coordinates (`[217853.42, 2791948.52, 221822.68, 2795637.51]`), violating RFC 7946 §4 and breaking direct Leaflet, MapLibre GL JS, and Tippecanoe ingestion. |
| `SEC-GM-02` | **HIGH** | `Earh/AryanaIsland/ vs. {airport,aryana-tower,middle-tower,park,tejari,zero-tower}/` | **Canonical directory typo (`Earh/` instead of `Earth/`) and `124` byte-identical SHA-256 duplicate files (`1,859` parcels, `34.8%` bloat)** *(Commit: `299a22b | 2026-11-06 | theAwmin | feat: add frist files (#11); 8875a1b | 2026-11-19 | marzieh`)* — All `62` `.geojson` and `62` `.qmd` files under root `airport/`, `aryana-tower/`, `middle-tower/`, `park/`, `tejari/`, and `zero-tower/` are `100%` byte-for-byte SHA-256 duplicates of `Earh/AryanaIsland/*`, while `OneTower/` (`52` floors) exists only inside `Earh/AryanaIsland/OneTower/`. Maintaining two parallel trees causes silent parcel divergence. |
| `SEC-GM-03` | **MEDIUM** | `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23; 175/176 *.qmd files` | **Malformed non-UTF-8 XML in `TowerOne_F0.qmd` (`0xb0` byte) and empty `<wkt>` CRS metadata across `175` of `176` `.qmd` files** *(Commit: `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15)`)* — `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd` fails UTF-8 / XML parsing at line 23 col 1273 due to raw Latin-1 degree byte `0xb0` (`Between 54\xb0E and 60\xb0E`), and `175` of `176` `.qmd` sidecars contain empty `<wkt></wkt><proj4></proj4>` tags (`151/176` also have empty `<title>`). |
| `SEC-GM-04` | **MEDIUM** | `.github/workflows/metarang-core.yml:32-46; README.md:6-9,86,193` | **Zero automated GeoJSON/RFC 7946 validation or Tippecanoe PMTiles pipeline, legacy `iranpsc` links, and CI `ai-spec-gate` missing `security-gate`** *(Commit: `45114ab | 2026-12-17 | hosseinqadiri; c3e240e | 2026-12-04 | Hossein Ghadiri`)* — No Python/GDAL CI script validates RFC 7946 WGS84 coordinates, right-hand winding order, unique parcel `id`s, or UTF-8 `.qmd` XML; no Tippecanoe script compiles `.geojson` layers into `.pmtiles` for `map-api`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated GIS/CI validation scripts (`0` test files); forensic Python scan verified `176/176` `.geojson` files parse as valid JSON (`9,386` `MultiPolygon` features, `0` empty collections, `0` missing `.qmd` pairs), while detecting `174/176` projected `EPSG:32640` RFC 7946 CRS violations, `124` byte-identical SHA-256 duplicates, and `1/176` invalid non-UTF-8 `.qmd` XML (`Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23`).
- **Primary Stack:** GeoJSON (`176` files, `6.21 MB`, `9,386` MultiPolygon parcel features: `7,527` canonical + `1,859` legacy duplicates) + QGIS `3.26.0-Buenos Aires` XML Metadata (`.qmd`, `176` paired files)

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-GM-01-RFC7946-DEDUP` | **P0** | `WORLD-OF-METARANG/geo-maps (atomic peers: map-api, map-web, core-microservices)` | Reproject all `174` `EPSG:32640` `.geojson` layers to strict RFC 7946 WGS84 (`EPSG:4326`, removing deprecated `crs` member), rename `Earh/` to `Earth/` with migration manifest, remove the `124` duplicate legacy root files, and fix non-UTF-8 `0xb0` byte in `TowerOne_F0.qmd` + populate `<wkt>` across all `.qmd` sidecars. | `python3 scripts/validate_geojson_rfc7946.py --strict-wgs84 --check-qmd-xml --forbid-duplicates` |
| `MR-GM-02-PMTILES-CI-GATE` | **P1** | `WORLD-OF-METARANG/geo-maps (atomic peers: map-api, ci-actions)` | Add automated GeoJSON/QMD validator (`scripts/validate_geojson_rfc7946.py`) and Tippecanoe `.pmtiles` (`z0..z20`) build script producing SHA-256 signed parcel tile archives for `map-api`, add `qa31`/`to11` schema templates, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `python3 -m unittest discover -s tests -v && python3 scripts/validate_geojson_rfc7946.py` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/geo-maps`** (`REPO-027`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Spatial-Unity-GIS`** و سطح حیاتی **`Tier-2-Core-Domain`** با امتیاز آمادگی **`86%`** روی کامیت پایه `45114abc79b801ee7a3ccc1b6b4adaaf7e85c334` ممیزی شد. آرشیو رسمی، متن‌باز و ۱۰۰٪ آفلاین پالیگان‌های جغرافیایی و طبقات برج‌های جهان متارنگ (`REPO-027`) شامل `356` فایل ردیابی‌شده (`176` فایل `.geojson` با حجم `6.21 MB` و `9,386` عارضه `MultiPolygon` شامل `7,527` عارضه اصلی در `Earh/AryanaIsland/` و `1,859` عارضه تکراری در ریشه مخزن، به همراه `176` فایل متادیتای جفت QGIS `3.26.0` با پسوند `.qmd`) برای جزیره آریانا (`Airport`، `Park`، `Tejari`، `ArianaTower F1..F40`، `OneTower F0..F51`، `ZeroTower F1..F12` و `MiddleTower F1..F7`). کالبدشکافی دقیق نشان داد `174` از `176` فایل دارای سیستم مختصات متریک `EPSG:32640` (مغایر با استاندارد RFC 7946 WGS84) هستند، `124` فایل کپی دقیق SHA-256 در ریشه مخزن با خطای املایی `Earh/` وجود دارد و فایل `TowerOne_F0.qmd` خطای رمزگذاری غیر UTF-8 (`0xb0`) دارد.

- **ابعاد کد منبع:** `356` فایل ردیابی‌شده، `1` ماژول/پیکربندی غیرتست (`60` خط کد)، `0` فایل تست و `16` نماد استخراج‌شده در `code-graph`.
- **وضعیت حاکمیت آفلاین GIS:** `SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION` (`external_cdn_urls_in_repo = 0`).
- **همسایگان قفل اتمی:** `map-web, map-api, core-microservices, world-3d-client, ci-actions` · **گروه بله:** `4677517077`.

### ۲. یافته‌های کلیدی امنیتی، حاکمیت آفلاین و بدهی فنی
- **`SEC-GM-01` (HIGH) — `Earh/AryanaIsland/{ArianaTower,MiddleTower,OneTower,Park,Tejari,ZeroTower}/*.geojson (174/176 files)`** *(منشأ کامیت: `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15); 299a22b | 2026-11-06 | theAwmin`)*: RFC 7946 CRS violation — `174` of `176` GeoJSON files are projected in `EPSG:32640` (UTM 40N meters) instead of WGS84 (`EPSG:4326`).
- **`SEC-GM-02` (HIGH) — `Earh/AryanaIsland/ vs. {airport,aryana-tower,middle-tower,park,tejari,zero-tower}/`** *(منشأ کامیت: `299a22b | 2026-11-06 | theAwmin | feat: add frist files (#11); 8875a1b | 2026-11-19 | marzieh`)*: Canonical directory typo (`Earh/` instead of `Earth/`) and `124` byte-identical SHA-256 duplicate files (`1,859` parcels, `34.8%` bloat).
- **`SEC-GM-03` (MEDIUM) — `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23; 175/176 *.qmd files`** *(منشأ کامیت: `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15)`)*: Malformed non-UTF-8 XML in `TowerOne_F0.qmd` (`0xb0` byte) and empty `<wkt>` CRS metadata across `175` of `176` `.qmd` files.
- **`SEC-GM-04` (MEDIUM) — `.github/workflows/metarang-core.yml:32-46; README.md:6-9,86,193`** *(منشأ کامیت: `45114ab | 2026-12-17 | hosseinqadiri; c3e240e | 2026-12-04 | Hossein Ghadiri`)*: Zero automated GeoJSON/RFC 7946 validation or Tippecanoe PMTiles pipeline, legacy `iranpsc` links, and CI `ai-spec-gate` missing `security-gate`.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-GM-01-RFC7946-DEDUP` (P0):** Reproject all `174` `EPSG:32640` `.geojson` layers to strict RFC 7946 WGS84 (`EPSG:4326`, removing deprecated `crs` member), rename `Earh/` to `Earth/` with migration manifest, remove the `124` duplicate legacy root files, and fix non-UTF-8 `0xb0` byte in `TowerOne_F0.qmd` + populate `<wkt>` across all `.qmd` sidecars. — دستور راستی‌آزمایی: `python3 scripts/validate_geojson_rfc7946.py --strict-wgs84 --check-qmd-xml --forbid-duplicates`
- **`MR-GM-02-PMTILES-CI-GATE` (P1):** Add automated GeoJSON/QMD validator (`scripts/validate_geojson_rfc7946.py`) and Tippecanoe `.pmtiles` (`z0..z20`) build script producing SHA-256 signed parcel tile archives for `map-api`, add `qa31`/`to11` schema templates, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `python3 -m unittest discover -s tests -v && python3 scripts/validate_geojson_rfc7946.py`

</div>
