<!-- METARANG-7LANG-HEADER-START -->
<div dir="rtl" lang="ar-SA" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (٧/٧):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **الدور المعماري (`devops-cybersecurity` · `REPO-040`):** محرك التدقيق المؤسسي المستقل ثنائي المستوى (٤٠٨ إشارات = ٤٠٠ فحص هيكلي + ٨ تدفقات تشغيلية حية)، ومنسق الإصلاح الذاتي المضاد لتأثير الدومينو، وخادم MCP متعدد المستودعات، ومزامن الوثائق بسبع لغات لمنظومة عالم متارنغ (ميتافيرس الألوان).
<!-- METARANG-7LANG-HEADER-END -->

# عالم متارنغ (ميتافيرس الألوان) / `audit-engine` (`REPO-040`)

يمثل المستودع **`WORLD-OF-METARANG/audit-engine`** (`REPO-040` بترخيص `AGPL-3.0-only`) المرصد التأسيسي من المستوى `Tier-0-Constitutional` ومحرك التحليل الجنائي البرمجي المستقل الذي يحكم جميع **المستودعات الأربعين النشطة** في **عالم متارنغ (ميتافيرس الألوان)**. يقوم في كل دورة مسح بتقييم **٤٠٨ إشارات مركّبة** عبر مستويين متعامدين—**المستوى A** (`41 مستودعاً نشطاً × 10 طبقات هيكلية = 400` فحص حتمي) و**المستوى B** (`8` مجسات حية للتدفقات التشغيلية عبر المستودعات)—ويفرض قواطع الدائرة المضادة للحلقات اللانهائية وتأثير الدومينو، ويولّد شارات SVG مسطحة، ويقدّم حزم الأدلة المرجعية عبر خادم MCP ببروتوكول JSON-RPC 2.0 STDIO، ويدير مزامنة الوثائق بسبع لغات عبر Gemini CLI بتكامل مباشر مع **بوابة الدخول الموحد نفق الزمن (SSO)** و**بوابات الجودة والأمان الأربع ci-actions@v2** و**سجل نقاط الخبرة XP والسيرة الدولية**.

---

## ١. الدور المعماري والتصنيف الحوكمي رباعي الأبعاد (4D Governance Taxonomy)

جرى التحقق من جميع المقاييس أدناه مباشرةً مقابل الالتزام المرجعي `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`) ولقطة `code-graph/snapshots/repos/audit-engine.symbols.json`.

| بُعد الحوكمة | القيمة المعتمدة من الشيفرة المصدرية (Ground-Truth) | مصدر الدليل |
| :--- | :--- | :--- |
| **معرّف المستودع والاسم المختصر** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **البُعد ١ — الفرع العلمي** | `devops-cybersecurity` (عمليات التطوير والأمن السيبراني) | `catalog/index-40-repos.json` |
| **البُعد ٢ — مستوى التنفيذ** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **البُعد ٣ — فئة الأهمية الحرجة** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **البُعد ٤ — إصدار التدقيق والجاهزية** | `AUDIT-v2026.12.19-R3` · درجة الجاهزية **`87%`** | خط أساس `audit-engine` |
| **تجزئة الالتزام المرجعي (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **إجمالي الإشارات المركّبة** | **`408`** (`400` هيكلية في المستوى A + `8` تدفقات في المستوى B) | `engine/ten_layer_auditor.py` |
| **مجموعة تصعيد Bale** | **`6129972728`** (تجاوز الفشل عبر ٣ بوتات في `github-bale-router`) | `engine/operational_flow_probes.py` |
| **الترخيص والملكية** | `AGPL-3.0-only` · المالك العام `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **بصمة المستودع** | **`47`** ملفاً (`9` ملفات `.pyc`) · **`1,371`** سطر شيفرة/سير عمل (`1,417` إجمالي) | مسح AST وشجرة Git |
| **الرموز واختبارات الوحدة** | **`71`** رمزاً مفهرساً · **`2`** ملفي اختبار (`46` سطراً، **`3`** اختبارات وحدة) | `code-graph` و`unittest` |
| **أقران القفل الذري** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | شبكة الاعتماديات المتقاطعة |

---

## ٢. البنية المعمارية العابرة للمستودعات وتدفقات التنفيذ

يربط `audit-engine` جميع المستودعات الأربعين وموجّه `github-bale-router` (`6129972728`) وسجل اللغات السبع `i18n-engine` وخزائن الحوكمة الخمس (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`) عبر ٨ حواف لنطاق التأثير (blast-radius).

### ٢.١ مخطط تدفق الطوبولوجيا العابرة للمستودعات ونطاق التأثير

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

### ٢.٢ مخطط تسلسل التدقيق الدوري والإصلاح الذاتي المضاد للدومينو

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

## ٣. تشريح قاعدة الشيفرة وجدول الرموز المصدّرة الكامل

فُهرست كل وحدة مصدرية وسير عمل وملف اختبار على `origin/main` (`93f32ec`) في الجدول التالي (`1,371` سطر مصدر/سير عمل + `46` سطر اختبار = `1,417` سطراً؛ `71` رمزاً مفهرساً):

| مسار الملف | الأسطر | النوع | الرموز المفهرسة والدور الأساسي |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | مُعرّف نطاق الحزمة `engine`. |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — ٤٠٠ فحص هيكلي وحساب النتيجة المركّبة (`0.60*struct + 0.40*flows`) وحفظ اللقطات. |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — ٨ مجسات تشغيلية حية وبوابة العناوين ثنائية اللغة EN/FA وفحص قفل HTTP 423. |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H` (`2`), `SELF_HEAL_COMMIT_PREFIX` (`chore(self-heal):`), `compute_fault_fingerprint` (SHA-256), `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — قاطع الدائرة المضاد للحلقات والدومينو. |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — توليد شارات `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg`. |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` (مع `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`) — محمّل لغات `i18n-engine` ومنشئ ترويسة `Schema.org`. |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — تحميل والتحقق من `catalog/index-40-repos.json`. |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`. |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — خادم MCP على JSON-RPC 2.0 STDIO (`v2.1.1`). |
| `perf_k6/__init__.py` و`perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — فصل التحميل عند وصول CPU >= 90% أو RAM >= 90%. |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` (`workflow_dispatch`، مهلة ٤٥ دقيقة). |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` (`cron: "30 3 * * *"`). |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` (مستدعي `ci-actions@v2` إصدار v2.3.0). |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate` (اختبارا وحدة: ٤٠٨ إشارات وكاشف العناوين وبوابات منع الحلقات والدومينو). |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog` (اختبار وحدة على `origin/main`: ٤٠ مستودعاً عبر ٨ فروع علمية). |

---

## ٤. العقود وأدوات MCP JSON-RPC 2.0 ومصفوفة التحقق لـ ٤٠٨ إشارات

### ٤.١ مصفوفة التقييم ثنائية المستوى (`composite = 0.60 * struct + 0.40 * flows`)

| المستوى A — ١٠ طبقات هيكلية (`40 × 10 = 400`) | الوزن | المستوى B — ٨ تدفقات تشغيلية (`8` مجسات) | الوزن |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance` (`ci-actions@v2`, `CODEOWNERS`) | 15 | `FLOW_01_task_hub_fanout_parity` (`SPLIT_PER_REPO`) | 18 |
| `L02_supply_chain_sha_sbom` (تثبيت SHA من ٤٠ محرفاً) | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance` (`LICENSE` وتوقيع DCO) | 8 | `FLOW_03_pr_merge_xp_settlement` (تسوية XP) | 14 |
| `L04_cross_repo_contract_drift` (Proto/OpenAPI/ABI) | 15 | `FLOW_04_ci_actions_40repo_drift` (`metarang-core.yml`) | 12 |
| `L05_build_test_parity` (ملف البناء ومجموعة الاختبار) | 15 | `FLOW_05_workers_rpc_3bot_health` (`/health` + ٣ بوتات) | 12 |
| `L06_sast_secret_hygiene` (الأسرار و`.gitignore`) | 10 | `FLOW_06_contracts_abi_sdk_i18n` (SDK واللغات) | 10 |
| `L07_code_health_complexity` (خط أساس جودة الشيفرة) | 5 | `FLOW_07_topology_codegraph_mcp` (`metarang.dna.json`) | 8 |
| `L08_readme_7lang_seo` (٧ لغات + `Schema.org`) | 8 | `FLOW_08_sheet_lock_and_http423` (قفل HTTP 423) | 8 |
| `L09_ai_native_readiness` (`GEMINI.md` + `docs/tasks`) | 6 | **إجمالي المستوى B** | **100** |
| `L10_operational_sla_hygiene` (خط أساس SLA) | 6 | **إجمالي المستوى A (لكل مستودع)** | **100** |

### ٤.٢ أدوات خادم MCP JSON-RPC 2.0 STDIO (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

يخدم الخادم ملفات الكتالوج الثابتة فقط ويرفض مسارات `..` و`.env*` و`.pem` و`.key` بالرمز `FORBIDDEN_PATH`:

| اسم الأداة | المعاملات | الحمولة المرجعية المرجَعة |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | التصنيف رباعي الأبعاد ومقاييس AST ونقاط الدخول والسكربتات والعقود ومفاتيح البيئة والجاهزية. |
| `list_org_40_taxonomy` | *(لا يوجد)* | جرد جميع المستودعات الأربعين عبر ٨ فروع علمية و٤ أبعاد حوكمية. |
| `get_i18n_glossary` | *(لا يوجد)* | اللغات الرسمية النشطة ٧+N والمسرد المصطلحي المعتمد متعدد اللغات. |
| `read_repo_source_file` | `repo_slug`, `relative_path` | نقاط الدخول وسكربتات البناء/الاختبار والعقود وعناوين README المفهرسة في الكتالوج. |

**ملاحظة انحراف العقد:** يستخدم `registry/repos-40.json` المفتاح `name` في الإدخالات ١–٣٩ مقابل `repo_slug` في الإدخال ٤٠ (`DEBT-AE-01`)، ويُثبّت `badge_generator.py` القيمة `95%` على `audit-engine.svg` مقابل `87%` المحسوبة (`SEC-AE-05`).

### ٤.٣ مقتطفات استخدام فعلية (المدقق واستدعاء STDIO MCP)

```bash
# ١. التحقق غير المتصل من لقطات ٤٠٨ إشارات
python3 engine/ten_layer_auditor.py --validate-only

# ٢. تنفيذ مسح تدقيق ثنائي المستوى كامل عبر مساحة عمل محلية لـ ٤٠ مستودعاً
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# ٣. استدعاء خادم JSON-RPC 2.0 STDIO MCP مباشرةً
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## ٥. أوامر التثبيت والتدقيق وMCP والاختبار الدقيقة

تعتمد النواة التشغيلية على **مكتبة Python 3.12+ القياسية** و**Node.js 20+ ESM الأصلي** دون أي تبعيات تشغيل خارجية:

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# تشغيل اختبارات الوحدة دون إنشاء ملفات بايت كود .pyc
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# التحقق من لقطات التدقيق الملتزم بها (٤٠ مستودعاً / ٤٠٨ إشارات)
python3 engine/ten_layer_auditor.py --validate-only

# استعراض أدوات MCP المصدّرة عبر STDIO
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# تشغيل عامل التحليل الجنائي المرحلي والوثائق بسبع لغات
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## ٦. مصفوفة متغيرات البيئة وتكوين وقت التشغيل

| المتغير | المستهلك | إلزامي | الافتراضي / السلوك | المعالجة الأمنية |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | اختياري | المجلد الأب (`../..`) | يحدد مسارات `.metarang-intel-cache` و`catalog/index-40-repos.json` و`i18n-engine/registry/locales.json`. |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | مشروط | فارغ | يُمرَّر صراحةً عبر GitHub Secrets ولا يُلتزم به أو يُطبع مطلقاً. |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | اختياري | يعود إلى `GEMINI_API_KEY` | مفتاح معزول الحصة لجولات التحليل الجنائي؛ يطغى على `GEMINI_API_KEY` داخل العمليات الفرعية. |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | اختياري | تسلسل: `gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | يضبط سير العمل حالياً `gemini-3.8-flash` (مُدرج في `SEC-AE-01` للمواءمة). |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | مشروط | فارغ | رمز GitHub App قصير العمر يُصدر عبر `actions/create-github-app-token`. |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | اختياري | `$RUNNER_TEMP/metarang-forensic-stage` | مجلد إخراج ملفات التحليل الجنائي وحزم اللغات السبع. |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | سر CI | لا يوجد | المعرّف الرقمي لتطبيق GitHub App لإصدار رموز على مستوى المنظمة. |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | سر CI | لا يوجد | مفتاح PEM خاص محفوظ حصراً في GitHub Actions Secrets. |

---

## ٧. بوابات الجودة والأمان الأربع ci-actions@v2 وملاحظات التدقيق الجنائي النشطة

يمر كل طلب سحب (PR) عبر **بوابات الجودة والأمان الأربع ci-actions@v2** المعرّفة في `.github/workflows/metarang-core.yml`:

1. **`governance`**: الالتزام بـ Conventional Commits، وتوقيع DCO (`git commit -s`)، ومعرّف `Task-UID` في `task-hub`، و`Citizen-ID`، وروابط الإغلاق.
2. **`auto-ci` و`domain-pr-gates`**: اختبارات الوحدة، وفرض نهايات الأسطر LF، والتحقق الهيكلي للمخططات.
3. **`security-gate`**: فحوص Gitleaks وSemgrep SAST وTrivy، وتثبيت Commit SHA من ٤٠ محرفاً، وتمرير الأسرار صراحةً (منع `secrets: inherit`)، وحظر أي تعليقات لتجاوز الفاحصات داخل الشيفرة.
4. **`ai-spec-gate`** (`needs: [governance, security-gate]`): بوابة مطابقة المواصفات بالذكاء الاصطناعي بالتتابع.

### ٧.١ نتائج التدقيق الجنائي النشطة (`AUDIT-v2026.12.19-R3`)

| معرّف النتيجة | الخطورة | الموقع | الملاحظة الموثّقة ومهمة المعالجة |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | تثبيت غير مقيّد لـ `npm install -g @google/gemini-cli`، وعدم تطابق SHA لـ checkout/setup-python، وقيمة غير معيارية `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'`، ودفع `--force` غير مشروط (`MR-AE-02-CLOUD-WORKFLOW-PIN`، P0). |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | التزام ٩ ملفات ثنائية `.pyc` لبايثون 3.14 على `origin/main` لغياب `.gitignore` (`MR-AE-01-GITIGNORE-PYC`، P0). |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | مجسات HTTP غير مصادَق عليها في `_http_json()` تبتلع استثناء `Exception` العام دون تحقق صارم من المخطط أو ترويسة `X-Audit-Key` (`MR-AE-05-PROBE-AUTH`، P2). |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | استدعاء `gh auth setup-git` و`gemini` CLI عبر `subprocess.run` مع `CROSS_REPO_TOKEN` في بيئة مشتركة دون عزل مسار/إخراج إضافي يتجاوز `SAFE_SLUG_RE`. |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | تثبيت `95%` في `badges/audit-engine.svg` بدلاً من قراءة `87%` من `audits/latest-audit-report.json` (`MR-AE-03-REGISTRY-PARITY`، P1). |

عناصر إضافية ضمن `EP-ORG-AUDIT-00`: **`PERF-AE-01`** (خطر تجاوز مهلة ٤٥ دقيقة في الحلقة المتسلسلة ذات ٨ تمريرات عند تجاوز ٤–٥ مستودعات)، و**`DEBT-AE-01`** (تباين مفتاح الإدخال ٤٠ في `registry/repos-40.json` وتصنيف `ci_profile` في `security-http3-api`)، و**`TEST-AE-01`** (`MR-AE-04-TEST-COVERAGE-90` لرفع الجاهزية إلى `96%+`).

---

## ٨. سير عمل `task-hub` (المهمة أولاً) وتسوية XP ومراجع خزائن الحوكمة

1. **التسجيل المسبق للمهمة:** احجز `Task-UID` معتمداً في [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) مرتبطاً بـ `Citizen-ID` الموثق عبر **بوابة الدخول الموحد نفق الزمن (SSO)**.
2. **التزامات موقّعة وتكافؤ ٧ لغات:** أنشئ فرعاً من `main`، ووقّع الالتزامات (`git commit -s`)، وحافظ على LF، وزامن لغات `README` السبع، وحدّث `docs/tasks/<TASK-UID>/README.md`.
3. **الدمج بلا استثناء وتسوية XP:** فور اجتياز **بوابات الجودة والأمان الأربع ci-actions@v2** ودمج طلب السحب، يسجّل التدفق `FLOW_03_pr_merge_xp_settlement` النقاط الموثّقة في **سجل نقاط الخبرة XP والسيرة الدولية**.

| خزينة الحوكمة / المستودع النظير | المخرجات المتزامنة / الواجهة |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json` (٧١ رمزاً و٨ حواف لنطاق التأثير) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | المواثيق المعمارية التأسيسية ومعايير حوكمة ٤٠ مستودعاً |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | قائمة النشر ثنائية اللغة EN/FA والملفات الهندسية لـ GEO |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | بوابات `@v2` القابلة لإعادة الاستخدام وسجل SHA من ٤٠ محرفاً |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | موجّه ٣ بوتات لتجاوز الفشل و`/audit/bale-receipts` ومجموعة Bale `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json` (`en, fa, ar, ru, zh, tr, ja`) |

---

<!-- METARANG-GOV-GRAPH:START -->
## مخطط الحوكمة الحي وطوبولوجيا المستودعات وجدول البيانات المركزي

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **الدور المعماري والطبقة:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **مسار التسليم GOV-STAGE-11:** مسار قياسي محكوم بالبوابات `PR -> main` (`dokploy_stage_enabled: false`)
- **مستودعات مستوى التحكم الحوكمي:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [الدستور الحي `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **المزودون الأعلى (Upstream):** لا يوجد (عقدة مستقلة أو مستوى تحكم)
- **المستهلكون الأدنى (أقران `LOCKSTEP`):** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **الخوارزميات الأساسية المسجلة (`GOV-ALGO-10`):** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [السجل المركزي](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **جدول Google المركزي ذو 10 علامات تبويب (روابط مباشرة للتعليق):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
