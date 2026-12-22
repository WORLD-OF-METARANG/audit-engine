<!-- METARANG-7LANG-HEADER-START -->
<div dir="rtl" lang="fa-IR" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (۷/۷):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **نقش معماری (`devops-cybersecurity` · `REPO-040`):** موتور خودکار ممیزی دوصفحه‌ای سازمانی (۴۰۸ سیگنال = ۴۰۰ شاخص ساختاری + ۸ جریان عملیاتی زنده)، ارکستراتور خودترمیمی ضددومینو، سرور MCP چندمخزنی و همگام‌ساز مستندات ۷ زبانه برای متاورس رنگ (متارنگ).
<!-- METARANG-7LANG-HEADER-END -->

# متاورس رنگ (متارنگ) / `audit-engine` (`REPO-040`)

مخزن **`WORLD-OF-METARANG/audit-engine`** (`REPO-040` با مجوز `AGPL-3.0-only`) دیده‌بان چندمخزنی در سطح بحرانیت `Tier-0-Constitutional` و موتور خودکار کالبدشکافی فنی برای تمامی **مخازن فعال (۴۱ مخزن با مدیریت پویا) فعال** در **متاورس رنگ (متارنگ)** است. این موتور در هر چرخه بازرسی **۴۰۸ سیگنال ترکیبی** را ارزیابی می‌کند—**صفحه A** (`مخازن فعال (۴۱ مخزن با مدیریت پویا) × ۱۰ لایه ساختاری = ۴۰۰` بررسی قطعی) و **صفحه B** (`۸` کاوشگر زنده جریان عملیاتی بین‌مخزنی)—قفل‌های مدارشکن ضدحلقه و ضددومینو را اعمال می‌کند، نشان‌های وضعیت SVG تخت تولید می‌نماید، بسته‌های شواهد پایه (Ground-Truth Evidence Packs) را از طریق سرور MCP مبتنی بر JSON-RPC 2.0 STDIO ارائه می‌دهد و همگام‌سازی مرحله‌ای مستندات ۷ زبانه مبتنی بر Gemini CLI را هم‌راستا با **احراز هویت یکپارچه تونل زمان (SSO)**، **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** و **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** راهبری می‌کند.

---

## ۱. نقش معماری و طبقه‌بندی حاکمیتی چهاربعدی (4D Governance Taxonomy)

تمامی شاخص‌های جدول زیر مستقیماً از روی کامیت پایه `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`) و اسنپ‌شات `code-graph/snapshots/repos/audit-engine.symbols.json` راستی‌آزمایی شده‌اند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و اسلاگ مخزن** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | `catalog/index-40-repos.json` |
| **بُعد ۲ — صفحه اجرا** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **بُعد ۳ — سطح بحرانیت** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **بُعد ۴ — نسخه ممیزی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`87%`** | خط پایه `audit-engine` |
| **هش کامیت پایه (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **سیگنال‌های ترکیبی** | **`408`** (`400` ساختاری صفحه A + `8` جریان صفحه B) | `engine/ten_layer_auditor.py` |
| **گروه هشدار بله (Bale)** | **`6129972728`** (تحمل خطای ۳ بات `github-bale-router`) | `engine/operational_flow_probes.py` |
| **مجوز و مالکیت** | `AGPL-3.0-only` · مالک سراسری `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **ابعاد مخزن** | **`47`** فایل (`9` فایل `.pyc`) · **`1,371`** خط کد/ورک‌فلو (`1,417` کل) | اسکن مستقیم AST و درخت Git |
| **نمادها و آزمون‌های واحد** | **`71`** نماد نمایه‌شده · **`2`** فایل تست (`46` خط، **`3`** آزمون واحد) | `code-graph` و `unittest` |
| **همتایان قفل اتمی** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | گراف وابستگی بین‌مخزنی |

---

## ۲. معماری بین‌مخزنی و جریان‌های اجرایی

مخزن `audit-engine` تمامی مخازن فعال (۴۱ مخزن با مدیریت پویا) سازمان، روتر `github-bale-router` (گروه `6129972728`)، رجیستری ۷ زبانه `i18n-engine` و ۵ خزانه حاکمیتی (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`) را در قالب ۸ یال شعاع انفجار (blast-radius) به یکدیگر متصل می‌کند.

### ۲.۱ فلوچارت توپولوژی بین‌مخزنی و شعاع انفجار

```mermaid
flowchart LR
    subgraph Targets["40 WORLD-OF-METARANG Repositories"]
        R40["40 Org Repos\n(8 Science Branches)"]
        BALE["github-bale-router\n(Group 6129972728 · /audit/bale-receipts)"]
        I18N["i18n-engine\n(7 Official Locales)"]
    end

    subgraph Engine["audit-engine (Tier-0 · REPO-040)"]
        PA["ten_layer_auditor.py\n(400 Structural Signals)"]
        PB["operational_flow_probes.py\n(8 Operational Flows)"]
        SH["self_healing_orchestrator.py\n(Anti-Loop & Anti-Domino Gate)"]
        BG["badge_generator.py +\nreadme_7lang_synchronizer.py"]
        MCP["mcp/polyrepo-stdio-server.mjs\n(JSON-RPC 2.0 STDIO · 4 Tools)"]
        CW["cloud_gemini_7lang_worker.py\n(Staged Multi-Vault Worker)"]
    end

    subgraph Vaults["5 Governance Vaults & AI Agents"]
        V["audit-engine · code-graph · repo-topology\nexecutive-specs · metarang-media"]
        CLI["Gemini CLI / Autonomous Agents"]
    end

    R40 -->|"10-layer scan"| PA
    BALE -->|"live health & receipts"| PB
    I18N -->|"7-locale parity"| BG
    PA --> SH
    PB --> SH
    SH -->|"circuit-open escalations"| BALE
    PA --> BG
    MCP -->|"static evidence packs"| CLI
    CW -->|"dossiers, symbols & 7-lang PRs"| V
```

### ۲.۲ نمودار توالی ممیزی چرخه‌ای و خودترمیمی ضددومینو

```mermaid
sequenceDiagram
    autonumber
    participant Cron as GitHub Actions (cyclic-audit-loop.yml)
    participant PA as ten_layer_auditor.py (Plane A)
    participant PB as operational_flow_probes.py (Plane B)
    participant SH as self_healing_orchestrator.py
    participant Bale as github-bale-router (Group 6129972728)
    participant Vault as 5 Governance Vaults

    Cron->>PA: Execute 400 structural checks across active repositories (41 via `repo-registry.json`)
    PA-->>Cron: Stability scores & SHA-256 catalog telemetry
    Cron->>PB: Probe 8 live operational flows
    PB->>Bale: Verify 3-bot health & delivery receipts
    PB-->>Cron: Operational flow health % (8/8)
    Cron->>SH: evaluate_repair_eligibility(SHA-256 fingerprint)
    alt >= 2 attempts in 24h or blast-radius regression
        SH-->>Bale: Escalate CIRCUIT_OPEN / ROLLED_BACK_DOMINO_PREVENTED
    else Pre-merge blast-radius green
        SH-->>Vault: Update audits/*.json, badges/*.svg & catalog dossiers
    end
```

---

## ۳. کالبدشکافی کدبیس و جدول کامل نمادهای صادرشده

تمامی ماژول‌های منبع، ورک‌فلوها و فایل‌های آزمون موجود روی `origin/main` (`93f32ec`) در جدول زیر نمایه‌سازی شده‌اند (`1,371` خط کد/ورک‌فلو + `46` خط تست = `1,417` خط کد کل؛ `71` نماد نمایه‌شده):

| مسیر فایل | خطوط (LOC) | نوع | نمادهای نمایه‌شده و نقش هسته‌ای |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | نشانگر فضای نام بسته `engine`. |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — ۴۰۰ بررسی ساختاری، محاسبه امتیاز ترکیبی (`0.60*struct + 0.40*flows`) و ذخیره اسنپ‌شات‌ها. |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — ۸ کاوشگر زنده جریان، دروازه عنوان دوزبانه EN/FA و قفل HTTP 423. |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H` (`2`), `SELF_HEAL_COMMIT_PREFIX` (`chore(self-heal):`), `compute_fault_fingerprint` (SHA-256), `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — مدارشکن ضدحلقه و ضددومینو. |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — تولید `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg`. |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` (به‌همراه `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`) — بارگذار زبان‌های `i18n-engine` و سازنده سربرگ `Schema.org`. |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — بارگذاری و اعتبارسنجی `catalog/index-40-repos.json`. |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`. |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — سرور MCP روی JSON-RPC 2.0 STDIO (`v2.1.1`). |
| `perf_k6/__init__.py` و `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — فعال‌سازی مدارشکن تله‌متری در CPU >= 90% یا RAM >= 90%. |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` (`workflow_dispatch`، مهلت ۴۵ دقیقه). |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` (`cron: "30 3 * * *"`). |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` (فراخواننده نسخه v2.3.0 برای `ci-actions@v2`). |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate` (`2` آزمون واحد: ۴۰۸ سیگنال، تشخیص عنوان EN/FA و دروازه‌های ضدحلقه/ضددومینو). |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog` (`1` آزمون واحد روی `origin/main`: مخازن فعال (۴۱ مخزن با مدیریت پویا) در ۸ شاخه علمی). |

---

## ۴. قراردادها، ابزارهای MCP JSON-RPC 2.0 و ماتریس ۴۰۸ سیگنال

### ۴.۱ ماتریس امتیازدهی دوصفحه‌ای ۴۰۸ سیگنال (`composite = 0.60 * struct + 0.40 * flows`)

| صفحه A — ۱۰ لایه ساختاری (`40 × 10 = 400`) | وزن | صفحه B — ۸ جریان عملیاتی (`8` کاوشگر) | وزن |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance` (`ci-actions@v2`, `CODEOWNERS`) | 15 | `FLOW_01_task_hub_fanout_parity` (`SPLIT_PER_REPO`) | 18 |
| `L02_supply_chain_sha_sbom` (پین SHA چهل کاراکتری) | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance` (`LICENSE` و DCO) | 8 | `FLOW_03_pr_merge_xp_settlement` (تسویه XP) | 14 |
| `L04_cross_repo_contract_drift` (Proto/OpenAPI/ABI) | 15 | `FLOW_04_ci_actions_40repo_drift` (`metarang-core.yml`) | 12 |
| `L05_build_test_parity` (مانیفست ساخت + مجموعه تست) | 15 | `FLOW_05_workers_rpc_3bot_health` (`/health` + ۳ بات) | 12 |
| `L06_sast_secret_hygiene` (اسرار + `.gitignore`) | 10 | `FLOW_06_contracts_abi_sdk_i18n` (SDK و زبان‌ها) | 10 |
| `L07_code_health_complexity` (خط پایه سلامت کد) | 5 | `FLOW_07_topology_codegraph_mcp` (`metarang.dna.json`) | 8 |
| `L08_readme_7lang_seo` (۷ زبان + `Schema.org`) | 8 | `FLOW_08_sheet_lock_and_http423` (قفل HTTP 423) | 8 |
| `L09_ai_native_readiness` (`GEMINI.md` + `docs/tasks`) | 6 | **جمع صفحه B** | **100** |
| `L10_operational_sla_hygiene` (خط پایه SLA) | 6 | **جمع صفحه A (برای هر مخزن)** | **100** |

### ۴.۲ ابزارهای سرور MCP مبتنی بر JSON-RPC 2.0 STDIO (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

این سرور تنها فایل‌های کاتالوگ ایستا را سرو می‌کند و هرگونه درخواست حاوی `..`، `.env*`، `.pem` و `.key` را با خطای `FORBIDDEN_PATH` رد می‌کند:

| نام ابزار MCP | آرگومان‌ها | خروجی تأییدشده (Ground-Truth) |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | طبقه‌بندی ۴بعدی، متریک‌های AST، نقاط ورود، اسکریپت‌ها، قراردادها، کلیدهای محیطی و امتیاز آمادگی. |
| `list_org_40_taxonomy` | *(ندارد)* | فهرست کامل مخازن فعال (۴۱ مخزن با مدیریت پویا) دسته‌بندی‌شده در ۸ شاخه علمی و ۴ بُعد حاکمیتی. |
| `get_i18n_glossary` | *(ندارد)* | زبان‌های رسمی فعال ۷+N و واژه‌نامه معیار چندزبانه. |
| `read_repo_source_file` | `repo_slug`, `relative_path` | نقاط ورود، اسکریپت‌های ساخت/آزمون، قراردادها و سرتیترهای README نمایه‌شده در کاتالوگ. |

**یادداشت انحراف قرارداد:** فایل `registry/repos-40.json` در ورودی‌های ۱ تا ۳۹ از کلید `name` و در ورودی ۴۰ از `repo_slug` استفاده می‌کند (`DEBT-AE-01`) و `badge_generator.py` مقدار `95%` را به‌جای امتیاز محاسبه‌شده `87%` روی `audit-engine.svg` سخت‌کد کرده است (`SEC-AE-05`).

### ۴.۳ نمونه کدهای واقعی اجرا (ممیزی و فراخوانی STDIO MCP)

```bash
# ۱. اعتبارسنجی آفلاین اسنپ‌شات‌های ۴۰۸ سیگنالی
python3 engine/ten_layer_auditor.py --validate-only

# ۲. اجرای کامل ممیزی دوصفحه‌ای روی فضای کاری محلی مخازن فعال (۴۱ مخزن با مدیریت پویا)ی
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# ۳. فراخوانی مستقیم سرور JSON-RPC 2.0 STDIO MCP
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## ۵. دستورات دقیق نصب، ممیزی، MCP و آزمون

هسته اجرایی تنها از **کتابخانه استاندارد Python 3.12+** و **Node.js 20+ ESM بومی** بدون وابستگی خارجی استفاده می‌کند:

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# اجرای آزمون‌های واحد بدون تولید فایل‌های بایت‌کد .pyc
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# اعتبارسنجی اسنپ‌شات‌های ثبت‌شده مخازن فعال (۴۱ مخزن با مدیریت پویا) / ۴۰۸ سیگنال
python3 engine/ten_layer_auditor.py --validate-only

# دریافت فهرست ابزارهای صادرشده MCP از طریق STDIO
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# اجرای کارگر مرحله‌ای کالبدشکافی و مستندسازی ۷ زبانه
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## ۶. ماتریس متغیرهای محیطی و پیکربندی زمان اجرا

| متغیر محیطی | مصرف‌کننده | الزامی | پیش‌فرض / رفتار | ملاحظات امنیتی |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | اختیاری | پوشه والد (`../..`) | مسیر `.metarang-intel-cache`، `catalog/index-40-repos.json` و `i18n-engine/registry/locales.json` را تعیین می‌کند. |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | مشروط | خالی | به‌صورت صریح از طریق GitHub Secrets تزریق می‌شود؛ هرگز کامیت یا چاپ نمی‌شود. |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | اختیاری | بازگشت به `GEMINI_API_KEY` | کلید ایزوله سهمیه برای اجراهای کالبدشکافی؛ در زیرپردازش‌ها جایگزین `GEMINI_API_KEY` می‌شود. |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | اختیاری | آبشار: `gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | ورک‌فلو فعلاً `gemini-3.8-flash` را ست می‌کند (در `SEC-AE-01` برای اصلاح ثبت شده است). |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | مشروط | خالی | توکن کوتاه‌عمر GitHub App صادرشده توسط `actions/create-github-app-token`. |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | اختیاری | `$RUNNER_TEMP/metarang-forensic-stage` | پوشه خروجی پرونده‌های کالبدشکافی و بسته‌های ۷ زبانه. |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | راز CI | ندارد | شناسه عددی GitHub App برای صدور توکن در سطح سازمان. |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | راز CI | ندارد | کلید خصوصی PEM نگهداری‌شده صرفاً در GitHub Actions Secrets. |

---

## ۷. دروازه‌های چهارگانه بدون استثنای ci-actions@v2 و یافته‌های فعال ممیزی

تمامی Pull Requestهای این مخزن از **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** در `.github/workflows/metarang-core.yml` عبور می‌کنند:

1. **`governance`**: الزام Conventional Commits، امضای DCO (`git commit -s`)، شناسه `Task-UID` در `task-hub`، شناسه `Citizen-ID` و ارجاع به Issue.
2. **`auto-ci` و `domain-pr-gates`**: اجرای آزمون‌های واحد، پایش خط‌پایان LF و اعتبارسنجی اسکیماهای ساختاری.
3. **`security-gate`**: اجرای Gitleaks، Semgrep SAST، Trivy، پین ۴۰ کاراکتری Commit SHA، ارسال صریح اسرار (ممنوعیت `secrets: inherit`) و ممنوعیت کامل هرگونه برچسب دورزدن اسکنر درون کد.
4. **`ai-spec-gate`** (`needs: [governance, security-gate]`): دروازه صف‌بندی‌شده انطباق مشخصات فنی با هوش مصنوعی.

### ۷.۱ یافته‌های فعال ممیزی کالبدشکافی (`AUDIT-v2026.12.19-R3`)

| شناسه یافته | شدت | موقعیت | یافته مستند و تسک اصلاحی ثبت‌شده |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | نصب غیرپین‌شده `npm install -g @google/gemini-cli`، ناهماهنگی SHAهای ۴۰ کاراکتری checkout/setup-python، مقدار غیراستاندارد `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'` و پوش اجباری `--force` (`MR-AE-02-CLOUD-WORKFLOW-PIN`، اولویت P0). |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | ۹ فایل باینری `.pyc` پایتون ۳.۱۴ به‌دلیل نبود `.gitignore` در `origin/main` کامیت شده‌اند (`MR-AE-01-GITIGNORE-PYC`، اولویت P0). |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | کاوشگرهای HTTP بدون احراز هویت در `_http_json()` خطای عمومی `Exception` را بدون اعتبارسنجی سخت‌گیرانه اسکیما یا هدر `X-Audit-Key` می‌بلعند (`MR-AE-05-PROBE-AUTH`، اولویت P2). |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | اجرای `gh auth setup-git` و `gemini` CLI از طریق `subprocess.run` با `CROSS_REPO_TOKEN` در محیط مشترک بدون محدودسازی مسیر فراتر از `SAFE_SLUG_RE`. |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | سخت‌کد کردن `95%` در `badges/audit-engine.svg` به‌جای خواندن مقدار واقعی `87%` از `audits/latest-audit-report.json` (`MR-AE-03-REGISTRY-PARITY`، اولویت P1). |

موارد تکمیلی در صف `EP-ORG-AUDIT-00`: **`PERF-AE-01`** (خطر انقضای مهلت ۴۵ دقیقه‌ای حلقه ترتیبی ۸ مرحله‌ای Gemini برای بیش از ۴ تا ۵ مخزن)، **`DEBT-AE-01`** (ناهماهنگی کلید ردیف ۴۰ در `registry/repos-40.json` و برچسب `ci_profile` در `security-http3-api`) و **`TEST-AE-01`** (`MR-AE-04-TEST-COVERAGE-90` با هدف ارتقای آمادگی به `96%+`).

---

## ۸. گردش‌کار Issue-First در `task-hub`، تخصیص XP و ارجاعات خزانه‌های حاکمیتی

1. **ثبت پیشینی تسک:** دریافت یا ثبت `Task-UID` تأییدشده در [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) متصل به `Citizen-ID` تأییدشده در **احراز هویت یکپارچه تونل زمان (SSO)**.
2. **کامیت‌های امضاشده و همگامی ۷ زبانه:** انشعاب از `main`، امضای DCO (`git commit -s`)، رعایت LF، همگامی هر ۷ زبان `README` و مستندسازی تحویل در `docs/tasks/<TASK-UID>/README.md`.
3. **ادغام بدون استثنا و تسویه XP:** پس از عبور از **دروازه‌های چهارگانه بدون استثنای ci-actions@v2** و ادغام PR، جریان `FLOW_03_pr_merge_xp_settlement` امتیاز معتبر را در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت می‌کند.

| خزانه حاکمیتی / مخزن همتا | مصنوع همگام‌شده / رابط فنی |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json` (۷۱ نماد و ۸ یال شعاع انفجار) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | منشورهای معماری بنیادی و استانداردهای حاکمیتی مخازن فعال (۴۱ مخزن با مدیریت پویا) |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | صف انتشار دوزبانه EN/FA و پرونده‌های مهندسی GEO |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | دروازه‌های `@v2` قابل استفاده مجدد و رجیستری SHA چهل کاراکتری |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | روتر ۳ بات با تحمل خطا، `/audit/bale-receipts` و گروه بله `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json` (`en, fa, ar, ru, zh, tr, ja`) |

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** ندارد (گره مستقل یا صفحهٔ کنترل)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
