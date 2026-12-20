# WORLD-OF-METARANG / `metarang-media` (`REPO-011`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage3-ai-mcp` · **Science Branch:** `ai-mcp-graph`  
> **Baseline Commit SHA (`origin/main`):** `5e358511c219b2df9dbf875371a435de7d4ebe87`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/metarang-media` (`REPO-011` / operational alias `REPO-035`) is the centralized bilingual SEO/GEO knowledge hub, AI-crawler index (`llms.txt`, `llms-full.txt`, `sitemap-discussions.xml`), 16-category GitHub Discussions registry, and Governance Vault #5 (`geo-dossiers/`) for **WORLD-OF-METARANG**. Its zero-dependency Node.js 22 ESM builder (`scripts/build-seo-geo-index.mjs`, `160` LOC) enforces the uncapped `>350` pure-prose-word bilingual depth gate (`MIN_PROSE_WORDS_PER_LANG = 351`), generates `Schema.org TechArticle` JSON-LD + HTML5 Microdata records, and pairs with daily automated `media-status.json` and `specialist-rankings.json` archives (`archives/2026/...`) across `42` tracked files (`220` source/workflow LOC, `1` automated test).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-011` (alias `REPO-035`) · `WORLD-OF-METARANG/metarang-media` | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ai-mcp-graph` (`stage3-ai-mcp`) | Stage-3 Governance Scope |
| **Execution / Deployment Plane** | `AI-Governance-Specs` · `declarative-schema-or-ci` | Direct source & deployment manifest audit |
| **Criticality Tier & Readiness** | `Tier-2-Core-Domain` · **`86%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `5e358511c219b2df9dbf875371a435de7d4ebe87` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only (declared MIT in package.json:6 — drift)` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `package.json`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `42` tracked files · `0` committed `.pyc` · `220` source/workflow LOC (`263` total code LOC) | Deterministic Git tree + AST scan |
| **Symbols & Tests** | `6` indexed AST/workflow symbols · `1` test file(s) (`1` test cases, `43` LOC) | `code-graph/snapshots/repos/metarang-media.symbols.json` |
| **Atomic-Lock Peers** | `task-hub`, `github-bale-router`, `audit-engine`, `repo-topology`, `i18n-engine` | Cross-repo RPC, config & workflow inspection |

### 2. Module-by-Module Source Anatomy & Exported Symbols

| Module Path | Kind | LOC | Key Exported / Top-Level Symbols |
| :--- | :--- | :---: | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `60` | `MetaRang Unified Governance & CI` |
| `scripts/build-seo-geo-index.mjs` | `javascript` | `160` | `MIN_PROSE_WORDS_PER_LANG`, `countPureProseWords`, `validateLongFormDepth`, `buildBilingualSeoGeoRecord`, `main` |

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

- **`exported_functions`:** `["MIN_PROSE_WORDS_PER_LANG", "countPureProseWords", "validateLongFormDepth", "buildBilingualSeoGeoRecord"]`
- **`discussion_categories_count`:** 16
- **`media_channels_count`:** 6
- **`scoring_weights_count`:** 9
- **`crawler_artifacts`:** `["llms.txt", "llms-full.txt", "sitemap-discussions.xml"]`
- **`repo_count_drift`:** 3-way drift: README.md:15 states 29 repos (10/16 categories), config/discussion-categories.json:4 & llms.txt state 39 repos, audit-engine registry has 40 active repos
- **`bale_regex_contract_drift`:** github-bale-router/worker.js:982 expects 'pure prose words' while task-hub staged-publication-queue.js:166 emits 'words (Uncapped Standard)' (silent null match)
- **`reading_time_drift`:** metarang-media computes ceil((en+fa)/190) while staged-publication-queue.js sums ceil(en/190)+ceil(fa/190) (+-1 min drift)
- **`license_and_constitutional_drift`:** package.json:6 declares MIT vs topology AGPL-3.0; missing LICENSE, SECURITY.md, metarang.dna.json, GEMINI.md, AGENTS.md, .gitattributes

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

A total of **5** verified security, contract, and CI governance findings (**3** Critical/High) were confirmed against `origin/main` (`5e358511c219b2df9dbf875371a435de7d4ebe87`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-MED-01` | **HIGH** | `scripts/build-seo-geo-index.mjs:44-97` | Stored XSS & HTML attribute injection in `buildBilingualSeoGeoRecord`: `microdataHtml` interpolates `uid`, `titleEn`, `titleFa`, `publishedAt`, `discussionUrl`, `specialistGithub`, `summaryEn`, and `summaryFa` completely unescaped with no `https://` protocol allowlist (`javascript:`/`data:` accepted), and `jsonLd` omits `<` -> `\u003c` escaping against `</script>` breakout. |
| `SEC-MED-02` | **MEDIUM** | `scripts/build-seo-geo-index.mjs:8-16,107-138` | Unescaped XML & Markdown/prompt-injection in `llms.txt`, `llms-full.txt`, and `sitemap-discussions.xml` (category slugs and channel URLs interpolated raw without XML entity escaping or slug regex); `L125` ignores `c.enabled` publishing disabled channels; `countPureProseWords` does not strip inline HTML tags or invisible Unicode tag/bidi characters. |
| `SEC-MED-03` | **HIGH** | `.github/workflows/metarang-core.yml:11-20,37,48-50 & .github/CODEOWNERS:11` | `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions` sequential AI queueing guardrail); workflow grants global `contents/pull-requests/issues/security-events: write`; missing `paths-ignore: ['archives/**']` triggers `semantic-release` up to ~144 times/day on bot archive pushes; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`. |
| `SEC-MED-04` | **HIGH** | `scripts/build-seo-geo-index.mjs:140-147 & package.json:6-11` | No-op `--check` mode (`npm run lint` / `typecheck`) only tests `fs.existsSync` without verifying content parity or XML validity, while `pretest: 'npm run build'` silently mutates crawler files before tests; `package.json:6` declares `MIT` contradicting `AGPL-3.0`, and `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, and `.gitattributes` are missing. |
| `SEC-MED-05` | **MEDIUM** | `archives/state.json:52-60 & archives/2026/12/W51/19/specialist-rankings.json:18-22` | `last_archive_hash` (`state.json:60`) stores raw stringified JSON (~2.3 KB) instead of a SHA-256 hex digest; `world-of-metarang-governance-app[bot]` pollutes Specialist Rankings at Rank #3 (`80` pts); `sitemap-discussions.xml` mixes org/repo URL prefixes, omits `<lastmod>`, and indexes 0 individual discussions. |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-MED-01` | **HIGH** | `archives/2026/** & archives/state.json` | Unbounded 3-commit/30-min git bloat from transient `429`/`999` media channel flaps (~144 commits/day, ~52,560 commits/year) with non-atomic sequential commits racing webhook updates (`409 Conflict`); unbounded `activity_events` in `state.json` will hit GitHub's 1 MB Contents API cap at ~2K-5K contributors. |
| `DEBT-MED-01` | **MEDIUM** | `tests/media-seo-geo.test.mjs:1-43, README.md:11-22, llms-full.txt:1-39` | Only 1 test case (missing XSS/XML/CLI/`--check`/error-path tests); `llms-full.txt` adds only 2 lines over `llms.txt`; JSON-LD vs Microdata field divergence (duplicate `itemprop='articleBody'`, missing `publisher`/`isPartOf`); unused config keys (`external_api_base`, 3/9 scoring weights). |

#### Mandatory Local Verification Commands
```bash
npm run lint
npm test
```

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Task UID | Priority | Initiative | Acceptance Criteria & Scope |
| :--- | :---: | :--- | :--- |
| `MR-MED-01` | **P0** | Harden SEO/GEO Microdata, JSON-LD, XML & `llms.txt` Sanitization | Escape all HTML/attribute values in `microdataHtml`, escape `<` as `\u003c` for JSON-LD, validate `https://` URLs and slug/repo allowlists, XML-escape `sitemap-discussions.xml`, filter `c.enabled`, strip invisible Unicode/HTML tags, and achieve JSON-LD/Microdata parity. |
| `MR-MED-02` | **P0** | Fix CI Sequential AI Gate, Archive Path-Ignore & Missing Constitutional Files | Set `ai-spec-gate.needs: [governance, security-gate]`, add `paths-ignore: ['archives/**']` on `push.main`, scope job permissions, reconcile `AGPL-3.0` license, add `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, `.gitattributes`, and fix `.github/CODEOWNERS:11`. |
| `MR-MED-03` | **P1** | Enforce Byte-Exact `--check` Drift Gate & Sync 40-Repo GEO Artifacts | Upgrade `--check` to compare generated vs disk bytes + validate XML/JSON schemas, remove mutating `pretest`, update `total_repositories` to `40`, expand `llms-full.txt` and `sitemap-discussions.xml` (`<lastmod>` + individual discussions). |
| `MR-MED-04` | **P1** | Eliminate Git Bloat, Bot Leaderboard Pollution & `state.json` 1 MB Ceiling | Store SHA-256 digest in `last_archive_hash`, exclude `*[bot]` from XP rankings, debounce `429`/`999` channel flaps, and commit atomic snapshots via Git Trees API or move 30-min telemetry to R2/KV with monthly rollups. |
| `MR-MED-05` | **P2** | Unify Cross-Repo Discussion/Bale/Sheet Contracts & Expand Tests to >=95% | Consolidate `staged-publication-queue.js` and `github-bale-router` (`pure prose words` regex + 22-col Sheet channel mapping) on `metarang-media` schemas and add comprehensive unit, security/XSS, CLI drift, and schema tests. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/metarang-media`** (`REPO-011` / شناسه عملیاتی `REPO-035`) قطب مرکزی رسانه دوزبانه SEO/GEO، نمایه‌ساز خزنده‌های هوش مصنوعی (`llms.txt`, `llms-full.txt`, `sitemap-discussions.xml`)، رجیستری ۱۶ دسته دیسکاشن گیت‌هاب و خزانه حاکمیتی شماره ۵ (`geo-dossiers/`) در **متاورس رنگ (متارنگ)** است. موتور ESM مبتنی بر Node.js 22 بدون وابستگی خارجی (`scripts/build-seo-geo-index.mjs`، `۱۶۰` خط) دروازه عمق نثر خالص بیش از `۳۵۰` کلمه در هر زبان (`MIN_PROSE_WORDS_PER_LANG = 351`) را اعمال کرده، رکوردهای `Schema.org TechArticle` (JSON-LD و Microdata) را تولید می‌کند و در کنار آرشیوهای روزانه `media-status.json` و `specialist-rankings.json` در `۴۲` فایل (`۲۲۰` خط کد/ورک‌فلو و `۱` تست واحد) عمل می‌نماید.

- **شناسه مخزن و شاخه علمی:** `REPO-011` · `ai-mcp-graph` · سطح بحرانیت `Tier-2-Core-Domain` · امتیاز آمادگی **`86%`**
- **هش کامیت پایه (`origin/main`):** `5e358511c219b2df9dbf875371a435de7d4ebe87`
- **ابعاد کدبیس:** `42` فایل ثبت‌شده (`0` فایل `.pyc` کامیت‌شده)، `220` خط کد منبع و ورک‌فلو (`263` خط کل کد)، `6` نماد نمایه‌شده و `1` آزمون خودکار در `1` فایل تست.

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

همتایان قفل اتمی این مخزن شامل `task-hub`, `github-bale-router`, `audit-engine`, `repo-topology`, `i18n-engine` هستند. تمامی قراردادهای RPC، اسکیماهای D1/JSON-LD/LiveKit و فایل‌های ورک‌فلو با اسنپ‌شات `code-graph/snapshots/repos/metarang-media.symbols.json` و `technical-analysis.json` (`schema_version: 2.3.0`) تطبیق داده شده‌اند.

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

- **`SEC-MED-01` (HIGH) — `scripts/build-seo-geo-index.mjs:44-97`:** Stored XSS & HTML attribute injection in `buildBilingualSeoGeoRecord`: `microdataHtml` interpolates `uid`, `titleEn`, `titleFa`, `publishedAt`, `discussionUrl`, `specialistGithub`, `summaryEn`, and `summaryFa` completely unescaped with no `https://` protocol allowlist (`javascript:`/`data:` accepted), and `jsonLd` omits `<` -> `\u003c` escaping against `</script>` breakout.
- **`SEC-MED-02` (MEDIUM) — `scripts/build-seo-geo-index.mjs:8-16,107-138`:** Unescaped XML & Markdown/prompt-injection in `llms.txt`, `llms-full.txt`, and `sitemap-discussions.xml` (category slugs and channel URLs interpolated raw without XML entity escaping or slug regex); `L125` ignores `c.enabled` publishing disabled channels; `countPureProseWords` does not strip inline HTML tags or invisible Unicode tag/bidi characters.
- **`SEC-MED-03` (HIGH) — `.github/workflows/metarang-core.yml:11-20,37,48-50 & .github/CODEOWNERS:11`:** `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions` sequential AI queueing guardrail); workflow grants global `contents/pull-requests/issues/security-events: write`; missing `paths-ignore: ['archives/**']` triggers `semantic-release` up to ~144 times/day on bot archive pushes; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`.
- **`SEC-MED-04` (HIGH) — `scripts/build-seo-geo-index.mjs:140-147 & package.json:6-11`:** No-op `--check` mode (`npm run lint` / `typecheck`) only tests `fs.existsSync` without verifying content parity or XML validity, while `pretest: 'npm run build'` silently mutates crawler files before tests; `package.json:6` declares `MIT` contradicting `AGPL-3.0`, and `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, and `.gitattributes` are missing.
- **`SEC-MED-05` (MEDIUM) — `archives/state.json:52-60 & archives/2026/12/W51/19/specialist-rankings.json:18-22`:** `last_archive_hash` (`state.json:60`) stores raw stringified JSON (~2.3 KB) instead of a SHA-256 hex digest; `world-of-metarang-governance-app[bot]` pollutes Specialist Rankings at Rank #3 (`80` pts); `sitemap-discussions.xml` mixes org/repo URL prefixes, omits `<lastmod>`, and indexes 0 individual discussions.

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

برای دستیابی به مقیاس **بیش از ۱۰۰ میلیون شهروند هم‌زمان** در متاورس رنگ (متارنگ)، رفع گلوگاه‌های ذخیره‌سازی محلی/محدودیت نرخ غیرتوزیع‌شده، تکمیل تست‌های منفی امنیتی و قراردادهای بین‌مخزنی و اصلاح تخطی‌های صف‌بندی متوالی هوش مصنوعی در `ci-actions@v2` الزامی است.

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-MED-01` — Harden SEO/GEO Microdata, JSON-LD, XML & `llms.txt` Sanitization):** Escape all HTML/attribute values in `microdataHtml`, escape `<` as `\u003c` for JSON-LD, validate `https://` URLs and slug/repo allowlists, XML-escape `sitemap-discussions.xml`, filter `c.enabled`, strip invisible Unicode/HTML tags, and achieve JSON-LD/Microdata parity.
- **اولویت P0 (`MR-MED-02` — Fix CI Sequential AI Gate, Archive Path-Ignore & Missing Constitutional Files):** Set `ai-spec-gate.needs: [governance, security-gate]`, add `paths-ignore: ['archives/**']` on `push.main`, scope job permissions, reconcile `AGPL-3.0` license, add `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, `.gitattributes`, and fix `.github/CODEOWNERS:11`.
- **اولویت P1 (`MR-MED-03` — Enforce Byte-Exact `--check` Drift Gate & Sync 40-Repo GEO Artifacts):** Upgrade `--check` to compare generated vs disk bytes + validate XML/JSON schemas, remove mutating `pretest`, update `total_repositories` to `40`, expand `llms-full.txt` and `sitemap-discussions.xml` (`<lastmod>` + individual discussions).
- **اولویت P1 (`MR-MED-04` — Eliminate Git Bloat, Bot Leaderboard Pollution & `state.json` 1 MB Ceiling):** Store SHA-256 digest in `last_archive_hash`, exclude `*[bot]` from XP rankings, debounce `429`/`999` channel flaps, and commit atomic snapshots via Git Trees API or move 30-min telemetry to R2/KV with monthly rollups.
- **اولویت P2 (`MR-MED-05` — Unify Cross-Repo Discussion/Bale/Sheet Contracts & Expand Tests to >=95%):** Consolidate `staged-publication-queue.js` and `github-bale-router` (`pure prose words` regex + 22-col Sheet channel mapping) on `metarang-media` schemas and add comprehensive unit, security/XSS, CLI drift, and schema tests.

</div>
