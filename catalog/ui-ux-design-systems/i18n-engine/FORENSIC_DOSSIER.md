# WORLD-OF-METARANG / `i18n-engine` (`REPO-024`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage4-ui-i18n` · **Science Branch:** `ui-ux-design-systems`  
> **Baseline Commit SHA (`origin/main`):** `6ad6bca3cdce71ce09eab2c80c6aa106544b5541`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`) · **Wave Hub:** `MR-README-02-WAVE2` (`task-hub#101`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/i18n-engine` (`REPO-024`, `@world-of-metarang/i18n-engine@1.1.0`, `AGPL-3.0-only`) is the canonical 7-language localization registry (`fa-IR`, `en-US`, `ar-SA`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`), deterministic key-parity synchronizer (`scripts/sync-i18n-keys.mjs`, `149` LOC), SHA-256 contract manifest generator (`dist/i18n-manifest.json`), and SVG flag asset repository (`flags/`) for **WORLD-OF-METARANG**. With **Persian (`fa-IR`, RTL)** locked as the default baseline locale (`isDefault: true`), it governs `1,819` synchronized translation keys across all 7 dictionaries (`678.9 KB` total) and feeds byte-verified manifests into `shared-contracts/i18n/locales-manifest.json` and `shared-sdk/src/i18n/locales.ts`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-024` · `WORLD-OF-METARANG/i18n-engine` (`@world-of-metarang/i18n-engine@1.1.0`) | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ui-ux-design-systems` (`stage4-ui-i18n`) | `index-40-repos.json` (`repo-topology` drift noted below) |
| **Execution / Deployment Plane** | `AI-Governance-Specs` · `npm-package-and-contract-registry` | `package.json`, `scripts/sync-i18n-keys.mjs` |
| **Criticality Tier & Readiness** | `Tier-1-Mission-Critical` · **`89%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `6ad6bca3cdce71ce09eab2c80c6aa106544b5541` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `package.json`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `293` tracked files (`272` flag SVGs, `7` JSON dicts, `0` `.pyc`) · `313` script/config/workflow LOC (`339` total code LOC) | Deterministic Git tree + AST scan |
| **Symbols & Tests** | `11` indexed AST/workflow/registry symbols · `1` test file (`2` test cases, `26` LOC, `100%` pass) | `code-graph/snapshots/repos/i18n-engine.symbols.json` |
| **Atomic-Lock Peers** | `shared-contracts`, `shared-sdk`, `ui-ux`, `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`, `audit-engine`, `ci-actions` | Cross-repo SHA-256 contract & consumer verification |

### 2. Module-by-Module Source Anatomy & Exported Symbols

| Module Path | Kind | LOC | Key Exported / Top-Level Symbols |
| :--- | :--- | :---: | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `61` | `MetaRang Unified Governance & CI` |
| `scripts/sync-i18n-keys.mjs` | `javascript` | `149` | `ROOT`, `DIST_DIR`, `LOCALE_FILES`, `sha256Hex` (CLI `--check` & generator) |
| `dist/index.mjs` | `javascript-generated` | `113` | `I18N_MANIFEST`, `SUPPORTED_LOCALES`, `RTL_LOCALES`, `isRtlLocale`, `loadLocaleDictionary` |
| `dist/index.d.ts` | `typescript-declaration` | `30` | `LocaleCode`, `LocaleManifestEntry`, `I18nManifest` |
| `registry/locales.json` | `json-registry` | `71` | `schema_version: "1.1.0"`, `default_locale: "fa"`, `total_locales: 7`, `locales[]` |
| `dist/i18n-manifest.json` | `json-manifest` | `94` | `bundle_sha256`, `key_count_per_locale: 1819`, per-locale `sha256` digests |
| `lang/{fa,en,ar,ru,zh,tr,ja}.json` | `json-dictionaries` | `12,747` | `1,819` flat numeric string keys (`"1"`–`"1929"`) per locale (`678.9 KB` combined) |
| `flags/*.svg` | `svg-assets` | — | `272` SVG flag icons (`1.84 MB` total; `7` active in registry, `265` unreferenced, `1` corrupted `flags/svg.svg`) |
| `tests/i18n-parity.test.mjs` | `test` | `26` | 2 `node:test` parity & RTL/LTR direction tests (`139 ms`) |

### 3. Cross-Repository Contract Parity & Blast-Radius Verification

Direct cryptographic reconciliation across `i18n-engine`, `shared-contracts/i18n/locales-manifest.json`, and `shared-sdk/src/i18n/locales.ts` confirms **100% byte-for-byte parity** on `bundle_sha256` and every individual locale digest:

- **`bundle_sha256` (`i18n-engine` == `shared-contracts` == `shared-sdk`):** `dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9` (**EXACT MATCH**)
- **Per-Locale SHA-256 Parity Matrix (`1,819` keys each, zero empty key `""`, zero raw JSON duplicate keys, zero CRLF):**
  - `fa` (`fa-IR`, `rtl`, default, `flags/ir.svg`): `5a15534b574d107817e48adf4497d05f0c5dd407d141e84349d415df3c141738` (**MATCH**)
  - `en` (`en-US`, `ltr`, `flags/gb.svg`): `5870d8bd04d149865d73f830be0c26aa65519da1fd9b97cd2156b2b4d1d53e5d` (**MATCH**)
  - `ar` (`ar-SA`, `rtl`, `flags/arab.svg`): `90cc31a3238e6d0d4b8f1c16c45a7c793198a1280898328826bb274f02b2baa3` (**MATCH**)
  - `ru` (`ru-RU`, `ltr`, `flags/ru.svg`): `d0d1aac5c2af076f0840e20481d711ef4a541f6aad3c996384633d9750f44825` (**MATCH**)
  - `zh` (`zh-CN`, `ltr`, `flags/cn.svg`): `fd921d439c6de4c0dea06dfdb2e2aa59a7a29fe0d4f0a63c768c9dc2a7451ac9` (**MATCH**)
  - `tr` (`tr-TR`, `ltr`, `flags/tr.svg`): `4a4492edc69cf019d40c0e7a8d887bd0b2c20f51cef3a64a71ed2b161e44e3bf` (**MATCH**)
  - `ja` (`ja-JP`, `ltr`, `flags/jp.svg`): `bcb605a2612fc8d018be11d5aea7dac347098470c87614af527e2f91ff17a585` (**MATCH**)
- **ICU / XSS / Placeholder Scan:** `0` ICU MessageFormat strings, `0` placeholder tokens (`{{}}`, `{}`, `%s`, `:param`), `0` HTML tags or `javascript:` URIs currently present across all `12,733` (`7 x 1,819`) strings — **however, zero preventive validator exists in `sync-i18n-keys.mjs` to block future regressions**.
- **Topology Metadata Drift:** `repo-topology/topology/repos.json` misclassifies `i18n-engine` under `science_branch: "backend-distributed"` with an outdated Redis V3 description (zero Redis code exists; authoritative branch in `audit-engine/catalog/index-40-repos.json` is `ui-ux-design-systems`).

### 4. Security, Interpolation, Supply-Chain & CI Gate Audit

A total of **6** verified security, integrity, and CI governance findings (**3** High, **3** Medium) were confirmed against `origin/main` (`6ad6bca3cdce71ce09eab2c80c6aa106544b5541`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-I18N-01` | **HIGH** | `scripts/sync-i18n-keys.mjs:9,101-113` & `dist/index.mjs:101-112` | Prototype-chain lookup bug in `loadLocaleDictionary(code)`: `SAFE_PATHS` uses `Object.freeze({...})` inheriting `Object.prototype` instead of `Object.create(null)` / `Object.hasOwn()`, so `loadLocaleDictionary("constructor")` or `"toString"` resolves to a `Function` and crashes `path.join()` with `ERR_INVALID_ARG_TYPE`; meanwhile, zero XSS/HTML-tag sanitizer, zero ICU/placeholder parity validator, and zero SVG security scanner exist. |
| `SEC-I18N-02` | **HIGH** | `.github/workflows/metarang-core.yml:16-20,37` & `.github/CODEOWNERS:11` | `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions@v2` sequential AI queueing guardrail against Gemini 429 collisions); top-level `permissions: write` grants broad write scopes to all jobs; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`. |
| `SEC-I18N-03` | **HIGH** | `scripts/sync-i18n-keys.mjs:75-88` & `package.json:26-30` | `--check` mode (`npm run lint` / `typecheck`) ONLY compares `dist/i18n-manifest.json`'s `bundle_sha256` without verifying `dist/index.mjs` or `dist/index.d.ts` byte parity (tampered generated JS/TS passes lint silently) or enforcing `typeof v === "string"` and non-empty values; `pretest: "npm run build"` mutates tracked `dist/` before tests run. |
| `SEC-I18N-04` | **MEDIUM** | `flags/` (`272` SVGs, `1.84 MB`) & `flags/svg.svg` (`1 byte`) | `265` of `272` committed flag SVGs (`97.4%`, `~1.83 MB`, including `flags/rs.svg` at `181.6 KB`) are unreferenced by `registry/locales.json` yet published in `package.json` `"files"`, and `flags/svg.svg` is a corrupted `1-byte` (`"\n"`) non-SVG file with no SVGO/XSS validation gate. |
| `SEC-I18N-05` | **MEDIUM** | `lang/{fa,en,ar,ru,zh,tr,ja}.json` (key `"1000"` & `"1859"`..`"1895"`) | Untranslated localization leakage passes CI undetected: key `"1000"` contains untranslated Persian `"انتخاب کنید"` across all 6 non-Persian locales (`en`, `ar`, `ru`, `zh`, `tr`, `ja`); `lang/fa.json` contains `29` untranslated pure-Latin English strings (`"1859"`..`"1895"`); `lang/en.json` retains legacy `"MetaRGB"` naming drift (`"148"`, `"257"`). |
| `SEC-I18N-06` | **MEDIUM** | `readme.md` (lowercase) & missing constitutional files | Root `readme.md` is lowercase and severely stale (claims 5 languages, `1,817` keys, legacy `json-EN.json` filenames, and legacy `iranpsc` org URLs); `GEMINI.md`, `AGENTS.md`, `SECURITY.md`, `metarang.dna.json`, and `.gitattributes` are absent on `origin/main`. |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-I18N-01` | **HIGH** | `dist/index.mjs:108-112` & `lang/*.json` (`678.9 KB` total) | `loadLocaleDictionary()` performs synchronous blocking `fs.readFileSync()` + `JSON.parse()` on every call with zero memoization and a hard `node:fs` import incompatible with browsers, `web-nextjs` client bundles, and Cloudflare Edge Workers; monolithic flat numeric IDs (`"1"`–`"1929"`) prevent route/domain namespace chunking at `100M+` concurrent scale. |
| `DEBT-I18N-01` | **HIGH** | `scripts/sync-i18n-keys.mjs:9-17` & `tests/i18n-parity.test.mjs` (`26` LOC) | `7+N` locale extensibility is blocked by hardcoded `LOCALE_FILES`, `SUPPORTED_LOCALES`, `RTL_LOCALES`, `SAFE_PATHS`, and `index.d.ts` instead of dynamic derivation from `registry/locales.json`; zero ICU MessageFormat / pluralization / HTML-escape runtime helper exists; only `2` tests exist with zero negative-path security coverage. |

#### Mandatory Local Verification Commands
```bash
npm run lint
npm run build
npm test
```

### 6. Prioritized `task-hub`-Ready Work Packages (`WORLD-OF-METARANG/task-hub`)

| Proposed `Task-UID` | Priority | Target Repo | Acceptance Criteria | Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-I18N-01` | **P0** | `WORLD-OF-METARANG/i18n-engine` | Replace `SAFE_PATHS` with `Object.freeze(Object.assign(Object.create(null), ...))` + `Object.hasOwn()` guard; add XSS/HTML tag rejection (`<script`, `on*=`, `javascript:`), ICU/placeholder parity checks, `typeof v === "string"` non-empty value checks, and full byte-exact `--check` verification of `dist/index.mjs`, `dist/index.d.ts`, and `dist/i18n-manifest.json`; decouple mutating `pretest` from `npm test`. | `npm run lint && npm test` (with negative-path unit tests passing for `"constructor"`, `"__proto__"`, XSS payloads, and drifted `dist/index.mjs`) |
| `MR-I18N-02` | **P0** | `WORLD-OF-METARANG/i18n-engine` | Set `ai-spec-gate.needs: [governance, security-gate]` and least-privilege job-scoped permissions in `.github/workflows/metarang-core.yml`; fix `.github/CODEOWNERS:11` (`/CODEOWNERS` -> `/.github/CODEOWNERS`); add `SECURITY.md`, `metarang.dna.json`, `AGENTS.md`, and `.gitattributes` (`* text=auto eol=lf`). | `python3 -c 'import yaml; d=yaml.safe_load(open(".github/workflows/metarang-core.yml")); assert set(d["jobs"]["ai-spec-gate"]["needs"])=={"governance","security-gate"}'` |
| `MR-I18N-03` | **P1** | `WORLD-OF-METARANG/i18n-engine` + `shared-contracts` + `shared-sdk` | Remediate key `"1000"` (`"انتخاب کنید"`) across `en/ar/ru/zh/tr/ja`, localize the `29` untranslated English keys (`"1859"`..`"1895"`) in `lang/fa.json`, harmonize legacy `"MetaRGB"` -> `"MetaRang"`, regenerate `bundle_sha256`, and atomically sync `shared-contracts/i18n/locales-manifest.json` and `shared-sdk/src/i18n/locales.ts`. | `npm run build && npm test && node -e 'const d=JSON.parse(require("fs").readFileSync("lang/en.json","utf8")); if(/[\u0600-\u06FF]/.test(d["1000"])) process.exit(1)'` |
| `MR-I18N-04` | **P1** | `WORLD-OF-METARANG/i18n-engine` | Add memoized dictionary caching + isomorphic browser/Edge-safe ESM entry (`./edge` without `node:fs`), implement a safe ICU/interpolation formatter with automatic HTML escaping and Unicode bidi isolation (`<bdi>` / `FSI..PDI`), and dynamically derive all locale lists from `registry/locales.json` for true `7+N` extensibility. | `npm run build && npm test` (verifying zero `node:fs` import in `./edge` and `>= 90%` test coverage) |
| `MR-I18N-05` | **P2** | `WORLD-OF-METARANG/i18n-engine` + `repo-topology` | Remove corrupted `flags/svg.svg`, prune or archive the `265` unreferenced flag SVGs (`1.83 MB` package bloat) with an SVGO + SVG XSS CI gate, and reconcile `repo-topology/topology/repos.json` (`science_branch: "ui-ux-design-systems"`, accurate Node.js 22 stack description). | `test ! -e flags/svg.svg && npm run lint && npm test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/i18n-engine`** (`REPO-024`، بسته `@world-of-metarang/i18n-engine@1.1.0` با مجوز `AGPL-3.0-only`) رجیستری مرجع ۷ زبانه (`fa-IR`، `en-US`، `ar-SA`، `ru-RU`، `zh-CN`، `tr-TR`، `ja-JP`)، همگام‌ساز قطعی برابری کلیدها (`scripts/sync-i18n-keys.mjs`، `۱۴۹` خط)، مولد مانیفست رمزنگاری‌شده `SHA-256` و مخزن دارایی‌های SVG پرچم‌ها برای **متاورس رنگ (متارنگ)** است. با **فارسی (`fa-IR`، راست‌به‌چپ RTL)** به‌عنوان خط مبنای پیش‌فرض (`isDefault: true`)، این مخزن `۱٬۸۱۹` کلید هم‌تراز را در هر ۷ دیکشنری (`۶۷۸.۹ کیلوبایت`) مدیریت کرده و تطابق ۱۰۰٪ بایت‌به‌بایت (`bundle_sha256: dce100d2e74e3609...`) با `shared-contracts/i18n/locales-manifest.json` و `shared-sdk/src/i18n/locales.ts` برقرار می‌کند.

- **شناسه مخزن و شاخه علمی:** `REPO-024` · `ui-ux-design-systems` · سطح بحرانیت `Tier-1-Mission-Critical` · امتیاز آمادگی **`89%`**
- **هش کامیت پایه (`origin/main`):** `6ad6bca3cdce71ce09eab2c80c6aa106544b5541`
- **ابعاد کدبیس:** `293` فایل ثبت‌شده (`272` پرچم SVG، `7` فایل JSON ترجمه، `0` فایل `.pyc`)، `313` خط اسکریپت/کانفیگ/ورک‌فلو (`339` خط کل کد)، `11` نماد نمایه‌شده و `2` آزمون خودکار (`100%` موفق).

### ۲. کالبدشکافی قراردادهای بین‌مخزنی و شعاع انفجار

تمامی ۷ هش `SHA-256` محلی (`fa` تا `ja`) و هش تجمیعی `bundle_sha256` (`dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9`) میان `i18n-engine`، `shared-contracts` و `shared-sdk` تطابق ۱۰۰٪ دارند. همتایان قفل اتمی این مخزن شامل `shared-contracts`, `shared-sdk`, `ui-ux`, `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`, `audit-engine` و `ci-actions` هستند.

### ۳. یافته‌های ممیزی امنیت، بومی‌سازی و دروازه‌های CI

- **`SEC-I18N-01` (HIGH) — `scripts/sync-i18n-keys.mjs:9,101-113`:** آسیب‌پذیری جستجوی زنجیره پروتوتایپ (`SAFE_PATHS["constructor"]` / `"toString"`) در `loadLocaleDictionary` که باعث کرش `ERR_INVALID_ARG_TYPE` می‌شود؛ نبود اعتبارسنج XSS/تگ HTML، ICU/Placeholder و اسکنر امنیتی SVG.
- **`SEC-I18N-02` (HIGH) — `.github/workflows/metarang-core.yml:16-20,37`:** حذف `security-gate` از `ai-spec-gate.needs` (نقض صف‌بندی متوالی هوش مصنوعی)، مجوزهای `write` سراسری و ارجاع خراب `/CODEOWNERS` در خط ۱۱ `.github/CODEOWNERS`.
- **`SEC-I18N-03` (HIGH) — `scripts/sync-i18n-keys.mjs:75-88`:** حالت `--check` صرفاً `bundle_sha256` را چک می‌کند و دستکاری `dist/index.mjs` و `dist/index.d.ts` یا مقادیر خالی/غیررشته‌ای را تشخیص نمی‌دهد؛ `pretest` فایل‌های `dist/` را هنگام تست بازنویسی می‌کند.
- **`SEC-I18N-04` (MEDIUM) — `flags/`:** وجود `265` پرچم بلااستفاده (`1.83 MB`) در بسته npm و فایل خراب `1` بایتی `flags/svg.svg`.
- **`SEC-I18N-05` (MEDIUM) — `lang/*.json`:** نشت ترجمه‌نشده کلید `"1000"` (`"انتخاب کنید"`) در هر ۶ زبان غیرفارسی، وجود `29` رشته انگلیسی ترجمه‌نشده در `lang/fa.json` (`"1859"`..`"1895"`) و بقایای نام قدیمی `MetaRGB`.
- **`SEC-I18N-06` (MEDIUM) — ریشه مخزن:** فایل `readme.md` با حروف کوچک و اطلاعات منسوخ (۵ زبان، `1,817` کلید، لینک‌های `iranpsc`) و نبود فایل‌های حاکمیتی `GEMINI.md`، `AGENTS.md`، `SECURITY.md`، `metarang.dna.json` و `.gitattributes`.

### ۴. ارزیابی مقیاس ۱۰۰ میلیون+ شهروند و بدهی فنی

فراخوانی همگام و بدون کش `fs.readFileSync()` در `loadLocaleDictionary` (ناسازگار با مرورگر و Cloudflare Edge Workers)، ساختار تخت کلیدهای عددی بدون تقسیم‌بندی فضای نام (Namespace Chunking) و سخت‌کد شدن ۷ زبان به‌جای خوانش پویا از `registry/locales.json` مهم‌ترین موانع مقیاس‌پذیری فرامقیاس هستند.

### ۵. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-I18N-01`):** ایمن‌سازی `SAFE_PATHS` با `Object.create(null)`، افزودن گارد XSS/HTML/ICU و مقایسه بایت‌به‌بایت `--check` برای `dist/index.mjs` و `dist/index.d.ts` (`npm run lint && npm test`).
- **اولویت P0 (`MR-I18N-02`):** اصلاح `ai-spec-gate.needs: [governance, security-gate]`، محدودسازی مجوزها، اصلاح `.github/CODEOWNERS:11` و افزودن فایل‌های حاکمیتی پایه.
- **اولویت P1 (`MR-I18N-03`):** ترجمه کلید `"1000"` در ۶ زبان و `29` کلید انگلیسی در `fa.json` و همگام‌سازی اتمی `bundle_sha256` با `shared-contracts` و `shared-sdk`.
- **اولویت P1 (`MR-I18N-04`):** افزودن ورودی ایزومورفیک لبه/مرورگر بدون `node:fs` با کش حافظه، فرمت‌ساز ایمن ICU/Bidi و پشتیبانی پویا از `7+N` زبان.
- **اولویت P2 (`MR-I18N-05`):** حذف فایل خراب `flags/svg.svg`، پاک‌سازی `265` پرچم بلااستفاده با گیت SVGO و همگام‌سازی شاخه علمی در `repo-topology`.

</div>
