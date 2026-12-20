# WORLD-OF-METARANG / `ui-ux` (`REPO-018`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage4-ui-i18n` · **Science Branch:** `ui-ux-design-systems`  
> **Baseline Commit SHA (`origin/main`):** `83a0c9e74d475974c7270535ecc4d067c0ca9e25`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`) · **Wave Hub:** `MR-README-02-WAVE2` (`task-hub#101`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/ui-ux` (`REPO-018`, `AGPL-3.0-only`) is the official open-source **Design System, Design Tokens Registry, Spatial HUD Specification Archive, and DesignOps Governance Hub** for **WORLD-OF-METARANG** across Web (`metarang.com`, `world.metarang.com`), Mobile, Unity WebGL 3D, and VR Headset surfaces. MetaRang's canonical UI baseline standard mandates **Dark Mode (`#090D16`, `colors-dark.json` `base_standard: true`) + RTL Persian (`fa-IR`, `Vazirmatn`/`IRANSansX`) as the primary reference baseline**, followed by clean theming and localization to **Light Mode (`#F8FAFC`)** and **LTR locales (`en-US`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`)** as well as **RTL Arabic (`ar-SA`)**.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-018` · `WORLD-OF-METARANG/ui-ux` | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ui-ux-design-systems` (`stage4-ui-i18n`) | `index-40-repos.json` & `repo-topology/topology/repos.json` |
| **Execution / Deployment Plane** | `Web-Portal-SSR-SPA` · `design-tokens-and-designops-registry` | Direct directory & token audit |
| **Criticality Tier & Readiness** | `Tier-2-Core-Domain` · **`88%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `83a0c9e74d475974c7270535ecc4d067c0ca9e25` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `218` tracked files (`107` PNG, `12` JPG = `13.07 MB`, `53` MD, `27` `.gitkeep`, `6` YML, `5` JSON) · `358` config/token/workflow LOC | Deterministic Git tree scan |
| **Symbols & Tests** | `11` indexed token/workflow/form symbols · `0` test files (`0` tests, `0` Storybook stories, `0` CSS/Tailwind build scripts) | `code-graph/snapshots/repos/ui-ux.symbols.json` |
| **Atomic-Lock Peers** | `i18n-engine`, `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`, `world-3d-client`, `ci-actions`, `task-hub` | Cross-repo frontend & DesignOps dependency audit |

### 2. Directory, Token & Workflow Anatomy

| Path / Artifact | Kind | LOC / Count | Key Contents & Verified Forensic State |
| :--- | :--- | :---: | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `61` LOC | Only active workflow on `main`; `issue-scaffold.yml` & `pr-guard.yml` are **MISSING** |
| `.github/ISSUE_TEMPLATE/*.yml` | `issue-forms` | `4` YAML forms | `ui-task.yml` (`100` LOC), `design-system-update.yml`, `design-bug.yml`, `ux-improvement.yml`, `config.yml`, `ISSUE-STANDARD.md` |
| `00-design-system/tokens/colors-dark.json` | `dtcg-json` | `23` LOC | `10` color tokens (`brand.*`, `surface.*`, `text.*`); `meta.base_standard: true` (`#090D16` dark baseline) |
| `00-design-system/tokens/colors-light.json` | `dtcg-json` | `23` LOC | `10` color tokens (`brand.*`, `surface.*`, `text.*`); `meta.base_standard: false` (`#F8FAFC` light theme) |
| `00-design-system/tokens/typography.json` | `token-json` | `10` LOC | `3` font families (`rtl_persian_arabic`, `ltr_latin_cyrillic`, `ltr_cjk`); omits `ja-JP`, sizes, weights, line-heights |
| `00-design-system/{components,foundations,icons-and-assets}/` | `stubs` | `3` `.gitkeep` | Empty shells — zero component specs, spacing/radius scales, or SVG icon sets |
| `01-external-index/` & `02-internal-index/` | `stubs` | `16` `.gitkeep` | Zero design deliverables for `metarang.com` (`web-nextjs`) or `world.metarang.com` (`app-reactjs`) |
| `03-3d-environments/{web-desktop,web-mobile,vr-headset}/` | `assets+docs` | `119` imgs + `48` MDs | **100% (`119/119`) of images exist ONLY in `light/ltr/.../en/` (`0` in `dark/rtl/fa`)**; all `48` READMEs have blank spec sections |
| `05-contributors/TEMPLATE-contributor.json` | `json-template` | `22` LOC | Citizen profile schema (`HM-0000000`); zero actual contributor profiles registered |
| `scaffold_result.json` | `orphan-artifact` | `1` line (`1,275 B`) | Leftover bot output from `chore/issue-3-post-avatar-inworld-hud` committed directly to repo root |

### 3. Dark+RTL Baseline Audit, WCAG 2.1 Contrast & Cross-Repo Consumption Contracts

#### 3.1 Adherence to MetaRang's Dark Mode + RTL Persian (`fa-IR`) Baseline Standard
Although `00-design-system/tokens/colors-dark.json` declares `"base_standard": true`, `ui-task.yml` locks `dir:rtl` as mandatory default, and issues `#1` and `#15` specifically requested Dark/RTL specs:
- **`dark/rtl/fa` (Primary Reference Baseline):** **`0` visual assets (`0%` compliance)**
- **`dark/ltr/en`:** **`0` visual assets**
- **`light/rtl/fa`:** **`0` visual assets**
- **`light/ltr/en`:** **`119` visual assets (`100%` of all visual files, `13.07 MB`)** across `avatar-selection-screen` and `post-avatar-inworld-hud`

#### 3.2 WCAG 2.1 AA/AAA Color Contrast Audit (Exact Computed Luminance Ratios)
- **Dark Mode (`colors-dark.json` vs `#090D16`):**
  - `text.primary` (`#F8FAFC`): **`18.57:1`** (PASS AAA) · `text.secondary` (`#94A3B8`): **`7.58:1`** (PASS AAA)
  - `brand.cyan` (`#00D2FF`): **`10.79:1`** (PASS AAA) · `brand.sky` (`#38BDF8`): **`9.07:1`** (PASS AAA) · `brand.turquoise` (`#14B8A6`): **`7.81:1`** (PASS AAA) · `brand.champagne_gold` (`#F3E5AB`): **`15.37:1`** (PASS AAA)
  - `brand.deep_purple` (`#4C1D95`): **`1.77:1`** (**CRITICAL FAIL** — fails WCAG 2.1 AA normal text `4.5:1`, large text `3.0:1`, and non-text UI `3.0:1`)
- **Light Mode (`colors-light.json` vs `#F8FAFC`):**
  - `text.primary` (`#0F172A`): **`17.06:1`** (PASS AAA) · `text.secondary` (`#475569`): **`7.24:1`** (PASS AAA) · `brand.deep_purple` (`#5B21B6`): **`8.59:1`** (PASS AAA)
  - `brand.sky` (`#0EA5E9`): **`2.65:1`** (**FAIL** normal, large & non-text)
  - `brand.cyan` (`#0284C7`, **`3.91:1`**), `brand.turquoise` (`#0D9488`, **`3.58:1`**), `brand.champagne_gold` (`#D97706`, **`3.04:1`**): **ALL FAIL WCAG 2.1 AA normal text (`< 4.5:1`)**

#### 3.3 Cross-Repo Consumption Contracts (6 Web Frontend Consumers)
None of the 6 MetaRang frontend consumers (`web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, `faqhub-web`) can programmatically import tokens from `ui-ux` today because `ui-ux` publishes **zero** `package.json`, **zero** Style Dictionary CSS custom properties (`--mr-*`), **zero** Tailwind CSS v4 `@theme` preset, and **zero** TypeScript/JSON token exports. Consequently, each web application defines disconnected color palettes, glassmorphism values, and RTL rules independently.

### 4. Security, Accessibility, Governance & CI Gate Audit

A total of **6** verified security, accessibility, and governance findings (**1** Critical, **3** High, **2** Medium) were confirmed against `origin/main` (`83a0c9e74d475974c7270535ecc4d067c0ca9e25`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-UI-01` | **CRITICAL** | `.github/workflows/` & `scaffold_result.json` | Advertised DesignOps merge-protection gatekeeper (`pr-guard.yml`) and auto-scaffolder (`issue-scaffold.yml`) are **completely absent** from `.github/workflows/`, leaving `main` unprotected against unauthorized directories, asset deletions, oversized binaries, or invalid JSON; orphaned `scaffold_result.json` (`1,275 B`) is committed in repository root. |
| `SEC-UI-02` | **HIGH** | `03-3d-environments/`, `01-external-index/`, `02-internal-index/` | `100%` inversion of MetaRang's **Dark Mode + RTL Persian (`fa-IR`)** primary reference baseline (`0/119` assets in `dark/rtl/fa`, `119/119` in `light/ltr/en`); `01-external-index/` and `02-internal-index/` have zero deliverables; all `48` scaffolded `README.md` files have empty specification sections. |
| `SEC-UI-03` | **HIGH** | `00-design-system/tokens/{colors-dark.json,colors-light.json,typography.json}` | WCAG 2.1 AA contrast failures (`dark.deep_purple` `1.77:1`, `light.sky` `2.65:1`, `light.cyan`/`turquoise`/`gold` `< 4.5:1`); zero semantic status/focus-ring/reduced-motion/ARIA/spacing/elevation tokens; `typography.json` omits `ja-JP` (`Noto Sans JP`) and `CHANGELOG.md:5` still cites "6 languages" instead of 7. |
| `SEC-UI-04` | **HIGH** | `.github/workflows/metarang-core.yml:16-20,37`, `.github/CODEOWNERS:11`, `README.md` | `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions@v2` sequential AI queueing guardrail); top-level global `permissions: write`; `.github/CODEOWNERS:11` references non-existent `/CODEOWNERS`; docs and 48 sub-READMEs cite legacy `@iranpsc/ui-ux-manager` and `github.com/iranpsc/Metaverse-Rang-UI-UX`. |
| `SEC-UI-05` | **MEDIUM** | `00-design-system/` & repository root | Zero machine-consumable token package (`package.json`, CSS variables, Tailwind v4 `@theme` preset, or TS types) for `web-nextjs`, `app-reactjs`, `sso-web`, `admin-panel`, `shop-3d-web`, and `faqhub-web`; `GEMINI.md`, `AGENTS.md`, `SECURITY.md`, and `metarang.dna.json` are absent on `origin/main`. |
| `SEC-UI-06` | **MEDIUM** | `.gitattributes` & `03-3d-environments/.../en/` (`13.07 MB`, `7` typos) | `.gitattributes` lacks `* text=auto eol=lf` and raster LFS rules (`13.07 MB` raw PNG/JPG up to `1.71 MB` each directly in Git); `7` filenames have typos (`jepg` x2, `lable` x4, `joysyick` x1); `05-contributors/` has zero real `HM-xxxx.json` citizen files. |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-UI-01` | **HIGH** | `03-3d-environments/` (`119` raster files, `13.07 MB`) | Duplicate uncompressed PNG + JPG exports (`1.71 MB` PNG + `0.95 MB` JPG per screen) in raw Git history without WebP/AVIF compression, CDN offloading, or Git LFS create unsustainable repository clone bloat as `01-external-index`, `02-internal-index`, and 4 theme/direction quadrants scale. |
| `DEBT-UI-01` | **HIGH** | `00-design-system/{components,foundations,icons-and-assets}` (`0` tests) | Component library, foundations, and icon folders are empty `.gitkeep` shells; zero W3C DTCG schema validator, zero automated WCAG contrast check, zero Storybook/Playwright RTL visual regression harness, and `0` tests exist. |

#### Mandatory Local Verification Commands
```bash
python3 -m json.tool 00-design-system/tokens/colors-dark.json > /dev/null
python3 -m json.tool 00-design-system/tokens/colors-light.json > /dev/null
python3 -m json.tool 00-design-system/tokens/typography.json > /dev/null
python3 -m json.tool 05-contributors/TEMPLATE-contributor.json > /dev/null
```

### 6. Prioritized `task-hub`-Ready Work Packages (`WORLD-OF-METARANG/task-hub`)

| Proposed `Task-UID` | Priority | Target Repo | Acceptance Criteria | Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-UI-01` | **P0** | `WORLD-OF-METARANG/ui-ux` | Implement and deploy `.github/workflows/pr-guard.yml` and `.github/workflows/issue-scaffold.yml` (40-char SHA pinned actions, zero `github.event.*` shell injection, enforcing kebab-case, Dark+RTL baseline requirement, JSON validity, and 5 MB/LFS caps); remove orphaned root `scaffold_result.json`; fix `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`, scoped permissions) and `.github/CODEOWNERS:11`. | `python3 -c 'import pathlib,yaml; assert pathlib.Path(".github/workflows/pr-guard.yml").exists() and pathlib.Path(".github/workflows/issue-scaffold.yml").exists() and not pathlib.Path("scaffold_result.json").exists()'` |
| `MR-UI-02` | **P0** | `WORLD-OF-METARANG/ui-ux` + `web-nextjs` + `app-reactjs` + `sso-web` + `admin-panel` + `shop-3d-web` + `faqhub-web` | Create `@world-of-metarang/ui-tokens` (`package.json` + Style Dictionary build script) exporting W3C DTCG tokens to CSS Custom Properties (`[data-theme="dark"]` default + `[data-theme="light"]`, logical RTL/LTR tokens), Tailwind CSS v4 `@theme` preset, and TypeScript definitions consumable by all 6 web frontends and `shared-sdk`. | `npm run build && npm test` (verifying CSS/Tailwind/TS outputs and zero broken token references) |
| `MR-UI-03` | **P1** | `WORLD-OF-METARANG/ui-ux` + `i18n-engine` | Remediate WCAG 2.1 AA contrast failures (`dark.deep_purple` `>= 4.5:1` or dedicated `accent_surface` role; `light.cyan`/`sky`/`turquoise`/`champagne_gold` `>= 4.5:1` for text), add semantic status/focus-ring/reduced-motion/spacing/radius/elevation tokens, add `ja-JP` (`Noto Sans JP`) + typography scale in `typography.json`, and add automated Node.js WCAG 2.1 contrast & DTCG schema tests. | `npm test` (asserting `>= 4.5:1` AA contrast for all text/interactive tokens and 7-locale font parity) |
| `MR-UI-04` | **P1** | `WORLD-OF-METARANG/ui-ux` | Deliver missing **Dark Mode + RTL Persian (`fa-IR`)** primary reference baseline assets for `avatar-selection-screen`, `post-avatar-inworld-hud`, and `ui-studio-hud-customizer`, populate `01-external-index/` and `02-internal-index/`, complete empty specification sections across the `48` scaffolded READMEs, and replace all legacy `@iranpsc` references with `WORLD-OF-METARANG`. | `python3 -c 'import pathlib; assert any(pathlib.Path("03-3d-environments").glob("**/dark/rtl/**/fa/*.png"))'` |
| `MR-UI-05` | **P2** | `WORLD-OF-METARANG/ui-ux` | Launch Storybook 8 + Playwright RTL/LTR & Dark/Light visual + `axe-core` accessibility testing for core primitives in `00-design-system/components/`, configure `.gitattributes` (`* text=auto eol=lf` + raster Git LFS / WebP pipeline), add `SECURITY.md` & `metarang.dna.json`, and normalize the `7` misspelled filenames via non-destructive `-v2` versioning. | `npm run build-storybook && npm run test:a11y` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/ui-ux`** (`REPO-018` با مجوز `AGPL-3.0-only`) مرجع رسمی متن‌باز **سیستم دیزاین (Design System)**، **توکن‌های طراحی (W3C DTCG)**، **آرشیو مشخصات HUD سه‌بعدی** و **حاکمیت DesignOps** برای کل اکوسیستم **متاورس رنگ (متارنگ)** در بسترهای وب (`metarang.com` و `world.metarang.com`)، موبایل، Unity WebGL و هدست VR است. استاندارد مرجع رابط کاربری متارنگ **حالت تاریک (`Dark Mode`، پس‌زمینه `#090D16` با `base_standard: true`) + راست‌به‌چپ فارسی (`fa-IR`، فونت `Vazirmatn`/`IRANSansX`)** را به‌عنوان خط مبنای اصلی تعریف می‌کند و سپس تم‌دهی تمیز به حالت روشن (`Light Mode`) و زبان‌های چپ‌به‌راست (`LTR`) را الزامی می‌داند.

- **شناسه مخزن و شاخه علمی:** `REPO-018` · `ui-ux-design-systems` · سطح بحرانیت `Tier-2-Core-Domain` · امتیاز آمادگی **`88%`**
- **هش کامیت پایه (`origin/main`):** `83a0c9e74d475974c7270535ecc4d067c0ca9e25`
- **ابعاد مخزن:** `218` فایل ثبت‌شده (`107` PNG و `12` JPG با حجم `13.07 MB`، `53` فایل Markdown، `27` فایل `.gitkeep`، `6` YAML، `5` JSON)، `358` خط پیکربندی/توکن/ورک‌فلو، `11` نماد نمایه‌شده و **`0` تست خودکار**.

### ۲. ارزیابی خط مبنای Dark+RTL، کنتراست WCAG 2.1 و قرارداد مصرف ۶ فرانت‌اند

- **وارونگی کامل خط مبنای Dark Mode + RTL فارسی (`fa-IR`):** علی‌رغم الزام صریح `colors-dark.json` (`base_standard: true`) و فرم `ui-task.yml`، دقیقاً **`0` از `119` دارایی بصری (`0%`)** در مسیر `dark/rtl/fa` وجود دارد و **`100%` (`119/119` تصویر، `13.07 MB`)** صرفاً در `light/ltr/en` ذخیره شده‌اند. پوشه‌های `01-external-index/` و `02-internal-index/` کاملاً خالی هستند و بخش توضیحات تمامی `48` فایل `README.md` ساخته‌شده خالی رها شده است.
- **خطاهای کنتراست WCAG 2.1 AA:** در حالت تاریک (`#090D16`) رنگ `brand.deep_purple` (`#4C1D95`) دارای نسبت کنتراست بحرانی **`1.77:1`** است؛ در حالت روشن (`#F8FAFC`) رنگ `brand.sky` (`#0EA5E9`) با **`2.65:1`** مردود کامل و رنگ‌های `cyan` (`3.91:1`)، `turquoise` (`3.58:1`) و `champagne_gold` (`3.04:1`) برای متن عادی زیر آستانه `4.5:1` هستند. فونت ژاپنی (`ja-JP` / `Noto Sans JP`) نیز در `typography.json` وجود ندارد.
- **نبود قرارداد مصرف ماشینی برای ۶ مخزن وب:** هیچ `package.json`، متغیر CSS (`--mr-*`) یا پریست Tailwind v4 برای مصرف در `web-nextjs`، `app-reactjs`، `sso-web`، `admin-panel`، `shop-3d-web` و `faqhub-web` صادر نشده است.

### ۳. یافته‌های ممیزی امنیت، دسترسی‌پذیری و دروازه‌های CI

- **`SEC-UI-01` (CRITICAL) — `.github/workflows/` و `scaffold_result.json`:** ورک‌فلوهای تبلیغ‌شده `pr-guard.yml` و `issue-scaffold.yml` اصلاً در `.github/workflows/` وجود ندارند و فایل خروجی ربات `scaffold_result.json` در ریشه مخزن کامیت شده است.
- **`SEC-UI-02` (HIGH) — `03-3d-environments/`:** نقض کامل خط مبنای `Dark + RTL (fa-IR)` (`0/119` دارایی) و خالی بودن بخش مشخصات `48` فایل `README.md`.
- **`SEC-UI-03` (HIGH) — `00-design-system/tokens/`:** نقض کنتراست WCAG 2.1 AA، نبود توکن‌های وضعیت/فوکوس/ARIA/فاصله‌گذاری و حذف زبان ژاپنی (`ja-JP`).
- **`SEC-UI-04` (HIGH) — `.github/workflows/metarang-core.yml` و `.github/CODEOWNERS:11`:** حذف `security-gate` از `ai-spec-gate.needs`، مجوزهای `write` سراسری، مسیر خراب `/CODEOWNERS` و ارجاعات قدیمی `@iranpsc/ui-ux-manager`.
- **`SEC-UI-05` (MEDIUM) — `00-design-system/`:** نبود بسته قابل‌نصب npm/CSS/Tailwind برای ۶ فرانت‌اند و نبود فایل‌های حاکمیتی `GEMINI.md`، `AGENTS.md`، `SECURITY.md` و `metarang.dna.json`.
- **`SEC-UI-06` (MEDIUM) — `.gitattributes` و دارایی‌های `13.07 MB`:** نبود سیاست LF و Git LFS برای تصاویر سنگین (`1.71 MB` به ازای هر فایل)، `7` غلط املایی در نام فایل‌ها (`jepg`، `lable`، `joysyick`) و نبود پرونده شهروندی واقعی در `05-contributors/`.

### ۴. بسته‌های کاری آماده ثبت در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-UI-01`):** پیاده‌سازی امن `pr-guard.yml` و `issue-scaffold.yml` با Actionهای SHA-40، حذف `scaffold_result.json` و اصلاح `metarang-core.yml` و `.github/CODEOWNERS`.
- **اولویت P0 (`MR-UI-02`):** ایجاد بسته `@world-of-metarang/ui-tokens` (خروجی CSS Custom Properties با پیش‌فرض Dark+RTL، پریست Tailwind v4 و تایپ‌های TS) برای ۶ مخزن وب.
- **اولویت P1 (`MR-UI-03`):** رفع خطاهای کنتراست WCAG 2.1 AA، افزودن توکن‌های دسترسی‌پذیری و فونت `ja-JP` همراه با تست خودکار کنتراست.
- **اولویت P1 (`MR-UI-04`):** تکمیل دارایی‌های خط مبنای `Dark + RTL (fa-IR)`، پر کردن `01-external-index/` و `02-internal-index/` و جایگزینی ارجاعات `@iranpsc`.
- **اولویت P2 (`MR-UI-05`):** استقرار Storybook 8 + Playwright RTL/Dark/axe-core، بهینه‌سازی تصاویر به WebP/AVIF با Git LFS و افزودن فایل‌های حاکمیتی.

</div>
