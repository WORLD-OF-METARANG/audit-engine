<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="tr-TR" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Resmî Diller (7/7):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **Mimari Rol (`devops-cybersecurity` · `REPO-040`):** Metarang Açık Kaynak Metaverse için Otonom Çift Düzlemli Kurumsal Denetim Motoru (408 sinyal = 400 yapısal kontrol + 8 canlı operasyonel akış), Domino Önleyici Öz-İyileştirme Orkestratörü, Çoklu Depo MCP Sunucusu ve 7 Dilli Dokümantasyon Senkronizatörü.
<!-- METARANG-7LANG-HEADER-END -->

# Metarang Açık Kaynak Metaverse / `audit-engine` (`REPO-040`)

**`WORLD-OF-METARANG/audit-engine`** (`REPO-040`, `AGPL-3.0-only` lisanslı), **Metarang Açık Kaynak Metaverse** ekosistemindeki **40 aktif deponun** tamamını yöneten `Tier-0-Constitutional` düzeyindeki çoklu depo gözlemevi ve otonom adli analiz motorudur. Her döngüsel taramada iki dikey düzlem boyunca **408 birleşik sinyali** değerlendirir—**Düzlem A** (`40 depo × 10 yapısal katman = 400` deterministik kontrol) ve **Düzlem B** (`8` canlı depolar arası operasyonel akış probu)—döngü ve domino önleyici devre kesicileri uygular, düz SVG durum rozetleri üretir, JSON-RPC 2.0 STDIO MCP üzerinden statik Gerçeklik Kanıt Paketleri (Ground-Truth Evidence Packs) sunar ve **Zaman Tüneli Tekli Oturum Açma (SSO)**, **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** ile **XP Katkı Defteri ve Uluslararası Özgeçmiş** sistemlerine bağlı kademeli Gemini CLI 7 dilli dokümantasyon senkronizasyonunu orkestre eder.

---

## 1. Mimari Rol ve 4 Boyutlu Yönetişim Taksonomisi

Aşağıdaki tüm metrikler doğrudan `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`) temel commit'i ve `code-graph/snapshots/repos/audit-engine.symbols.json` anlık görüntüsü üzerinden doğrulanmıştır.

| Yönetişim Boyutu | Kaynak Koddan Doğrulanmış Değer (Ground-Truth) | Kanıt Kaynağı |
| :--- | :--- | :--- |
| **Depo Kimliği ve Slug** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **Boyut 1 — Bilim Dalı** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Boyut 2 — Yürütme Düzlemi** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Boyut 3 — Kritiklik Düzeyi** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Boyut 4 — Denetim Sürümü ve Hazırlık** | `AUDIT-v2026.12.19-R3` · **`87%`** Denetim Hazırlık Puanı | `audit-engine` temeli |
| **Temel Commit SHA (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **Birleşik Sinyaller** | **`408`** (`400` Düzlem A yapısal + `8` Düzlem B akış) | `engine/ten_layer_auditor.py` |
| **Bale Eskalasyon Grubu** | **`6129972728`** (`github-bale-router` 3 botlu yedeklilik) | `engine/operational_flow_probes.py` |
| **Lisans ve Sahiplik** | `AGPL-3.0-only` · Küresel CODEOWNER `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Depo Ayak İzi** | **`47`** dosya (`9` `.pyc`) · **`1,371`** kaynak+iş akışı LOC (`1,417` toplam) | AST ve Git ağacı taraması |
| **Semboller ve Birim Testleri** | **`71`** dizinlenmiş sembol · **`2`** test dosyası (`46` LOC, **`3`** birim testi) | `code-graph` ve `unittest` |
| **Atomik Kilit Eşleri** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | Bağımlılık ağı |

---

## 2. Depolar Arası Mimari ve Yürütme Akışları

`audit-engine`, 40 organizasyon deposunu, `github-bale-router` (`6129972728`), `i18n-engine` (7 resmî dil) ve 5 Yönetişim Kasasını (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`) 8 etki yarıçapı (blast-radius) kenarı üzerinden birbirine bağlar.

### 2.1 Depolar Arası Topoloji ve Etki Yarıçapı Akış Şeması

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

### 2.2 Döngüsel Denetim ve Domino Önleyici Öz-İyileştirme Sıra Diyagramı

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

## 3. Kod Tabanı Anatomisi ve Eksiksiz Dışa Aktarılan Semboller Tablosu

`origin/main` (`93f32ec`) üzerindeki her kaynak modül, iş akışı ve test dosyası aşağıda dizinlenmiştir (`1,371` kaynak+iş akışı LOC + `46` test LOC = `1,417` toplam LOC; `71` sembol):

| Dosya Yolu | LOC | Tür | Dizinlenmiş Semboller ve Temel Görev |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | `engine` paket ad alanı işaretleyicisi. |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — 400 yapısal kontrol, bileşik puan (`0.60*struct + 0.40*flows`), anlık görüntü kaydı. |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — 8 canlı akış probu, EN/FA İki Dilli Başlık Kapısı ve HTTP 423 kilit kontrolü. |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H` (`2`), `SELF_HEAL_COMMIT_PREFIX` (`chore(self-heal):`), `compute_fault_fingerprint` (SHA-256), `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — döngü ve domino önleyici devre kesici. |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg` dosyalarını yazar. |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` (ek olarak `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`) — `i18n-engine` dil yükleyici ve `Schema.org` başlık oluşturucu. |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — `catalog/index-40-repos.json` dosyasını yükler ve doğrular. |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`. |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — JSON-RPC 2.0 STDIO MCP sunucusu (`v2.1.1`). |
| `perf_k6/__init__.py` ve `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — CPU >= 90% veya RAM >= 90% olduğunda devre kesiciyi açar. |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` (`workflow_dispatch`, 45 dk zaman aşımı). |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` (`cron: "30 3 * * *"`). |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` (v2.3.0 `ci-actions@v2` çağırıcısı). |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate` (`2` birim testi: 408 sinyal, EN/FA başlık dedektörü, döngü/domino kapıları). |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog` (`origin/main` üzerinde `1` birim testi: 8 bilim dalında 40 depo). |

---

## 4. Sözleşmeler, MCP JSON-RPC 2.0 Araçları ve 408 Sinyallik Doğrulama Matrisi

### 4.1 Çift Düzlemli 408 Sinyal Matrisi (`composite = 0.60 * struct + 0.40 * flows`)

| Düzlem A — 10 Yapısal Katman (`40 × 10 = 400`) | Ağır. | Düzlem B — 8 Operasyonel Akış (`8` prob) | Ağır. |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance` (`ci-actions@v2`, `CODEOWNERS`) | 15 | `FLOW_01_task_hub_fanout_parity` (`SPLIT_PER_REPO`) | 18 |
| `L02_supply_chain_sha_sbom` (40 karakterlik Action SHA) | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance` (`LICENSE` ve DCO) | 8 | `FLOW_03_pr_merge_xp_settlement` (XP Defteri mutabakatı) | 14 |
| `L04_cross_repo_contract_drift` (Proto/OpenAPI/ABI) | 15 | `FLOW_04_ci_actions_40repo_drift` (`metarang-core.yml`) | 12 |
| `L05_build_test_parity` (derleme manifestosu + testler) | 15 | `FLOW_05_workers_rpc_3bot_health` (`/health` + 3 bot) | 12 |
| `L06_sast_secret_hygiene` (sırlar + `.gitignore`) | 10 | `FLOW_06_contracts_abi_sdk_i18n` (SDK ve diller) | 10 |
| `L07_code_health_complexity` (kod sağlığı temeli) | 5 | `FLOW_07_topology_codegraph_mcp` (`metarang.dna.json`) | 8 |
| `L08_readme_7lang_seo` (7 dil + `Schema.org`) | 8 | `FLOW_08_sheet_lock_and_http423` (HTTP 423 kilidi) | 8 |
| `L09_ai_native_readiness` (`GEMINI.md` + `docs/tasks`) | 6 | **Düzlem B Toplamı** | **100** |
| `L10_operational_sla_hygiene` (SLA temeli) | 6 | **Düzlem A Toplamı (depo başına)** | **100** |

### 4.2 MCP JSON-RPC 2.0 STDIO Araçları (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

Yalnızca önceden hesaplanmış statik katalog dosyalarını sunar ve `..`, `.env*`, `.pem`, `.key` yollarını `FORBIDDEN_PATH` ile reddeder:

| MCP Araç Adı | Argümanlar | Döndürülen Doğrulanmış Veri Yükü |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | 4D taksonomi, AST metrikleri, giriş noktaları, betikler, sözleşmeler, ortam anahtarları ve hazırlık puanı. |
| `list_org_40_taxonomy` | *(yok)* | 8 bilim dalı ve 4 yönetişim boyutu boyunca sınıflandırılmış 40 deponun envanteri. |
| `get_i18n_glossary` | *(yok)* | Aktif 7+N resmî dil ve standart çok dilli terminoloji sözlüğü. |
| `read_repo_source_file` | `repo_slug`, `relative_path` | Katalogda dizinlenen giriş noktaları, derleme/test betikleri, sözleşmeler ve README başlıkları. |

**Sözleşme Sapması Notu:** `registry/repos-40.json`, 1–39. kayıtlarda `name` anahtarını kullanırken 40. kayıtta `repo_slug` kullanır (`DEBT-AE-01`); `badge_generator.py`, hesaplanan `87%` yerine `audit-engine.svg` üzerinde `95%` değerini sabit kodlar (`SEC-AE-05`).

### 4.3 Gerçek Kullanım Örnekleri (Denetleyici ve MCP STDIO)

```bash
# 1. Kayıtlı 408 sinyallik anlık görüntüleri çevrimdışı doğrula
python3 engine/ten_layer_auditor.py --validate-only

# 2. Yerel aktif (41 depoluk) çalışma alanında tam Çift Düzlemli tarama çalıştır
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# 3. mcp/polyrepo-stdio-server.mjs sunucusunu doğrudan JSON-RPC 2.0 STDIO ile çağır
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## 5. Kesin Kurulum, Denetim, MCP ve Test Komutları

Çekirdek çalışma zamanı yalnızca **Python 3.12+ standart kütüphanesi** ve **yerel Node.js 20+ ESM** kullanır (sıfır harici çalışma zamanı bağımlılığı):

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# .pyc bayt kodu üretmeden birim testlerini çalıştır
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# Kayıtlı 40 depo / 408 sinyal anlık görüntülerini doğrula
python3 engine/ten_layer_auditor.py --validate-only

# STDIO üzerinden dışa aktarılan MCP araçlarını listele
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# Kademeli adli analiz ve 7 dilli dokümantasyon işçisini çalıştır
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## 6. Ortam ve Çalışma Zamanı Yapılandırma Matrisi

| Ortam Değişkeni | Tüketici | Zorunlu | Varsayılan / Davranış | Güvenlik İşleme |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | İsteğe bağlı | Üst dizin (`../..`) | `.metarang-intel-cache`, `catalog/index-40-repos.json` ve `i18n-engine/registry/locales.json` yollarını çözer. |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | Koşullu | Boş | GitHub Secrets üzerinden açıkça geçirilir; asla commit edilmez veya loglanmaz. |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | İsteğe bağlı | `GEMINI_API_KEY` değerine döner | Adli analizler için kota yalıtımlı anahtar; alt süreçlerde `GEMINI_API_KEY` üzerine yazar. |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | İsteğe bağlı | Kademeli: `gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | İş akışı şu anda `gemini-3.8-flash` ayarlar (`SEC-AE-01` altında hizalama için izlenir). |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | Koşullu | Boş | `actions/create-github-app-token` tarafından üretilen kısa ömürlü GitHub App belirteci. |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | İsteğe bağlı | `$RUNNER_TEMP/metarang-forensic-stage` | Kademeli adli dosyalar ve 7 dilli paketler için hedef dizin. |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | CI Sırrı | Yok | Kuruluş kapsamlı belirteç üretimi için sayısal GitHub App kimliği. |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | CI Sırrı | Yok | Yalnızca GitHub Actions Secrets içinde saklanan PEM özel anahtarı. |

---

## 7. ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı ve Aktif Adli Denetim Bulguları

Her Pull Request, `.github/workflows/metarang-core.yml` içindeki **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** süreçlerinden geçer:

1. **`governance`**: Conventional Commits, `git commit -s` DCO imzası, `task-hub` `Task-UID`, `Citizen-ID` ve kapanış issue bağlantıları.
2. **`auto-ci` ve `domain-pr-gates`**: Birim testleri, LF satır sonu denetimi ve yapısal şema doğrulaması.
3. **`security-gate`**: Gitleaks, Semgrep SAST, Trivy, 40 karakterlik Commit SHA sabitleme, açık sır aktarımı (`secrets: inherit` yasaktır) ve satır içi tarayıcı bastırma ek açıklamalarının tamamen yasaklanması.
4. **`ai-spec-gate`** (`needs: [governance, security-gate]`): Sıralı Gemini spesifikasyon uyumluluk kapısı.

### 7.1 Aktif Adli Denetim Bulguları (`AUDIT-v2026.12.19-R3`)

| Bulgu Kimliği | Önem | Konum | Doğrulanmış Bulgu ve İzlenen Görev |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | Sürümü sabitlenmemiş `npm install -g @google/gemini-cli`, uyumsuz checkout/setup-python 40 karakterlik SHA'ları, standart dışı `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'` ve koşulsuz `--force` itmesi (`MR-AE-02-CLOUD-WORKFLOW-PIN`, P0). |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | Eksik `.gitignore` nedeniyle 9 adet derlenmiş Python 3.14 `.pyc` ikili dosyası `origin/main` dalına commit edilmiştir (`MR-AE-01-GITIGNORE-PYC`, P0). |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | `_http_json()` içindeki kimlik doğrulamasız HTTP probları, sıkı şema doğrulaması veya `X-Audit-Key` başlığı olmadan geniş `Exception` yakalar (`MR-AE-05-PROBE-AUTH`, P2). |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | Paylaşılan ortamda `CROSS_REPO_TOKEN` ile `subprocess.run` üzerinden `gh auth setup-git` ve harici `gemini` CLI çalıştırır; `SAFE_SLUG_RE` ötesinde ek çıktı/yol sınırlaması yoktur. |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | `audits/latest-audit-report.json` dosyasındaki `87%` yerine `badges/audit-engine.svg` için `95%` değerini sabit kodlar (`MR-AE-03-REGISTRY-PARITY`, P1). |

`EP-ORG-AUDIT-00` kapsamındaki ek kayıtlar: **`PERF-AE-01`** (4–5'ten fazla büyük depoda sıralı 8 geçişli Gemini döngüsünün 45 dakikalık zaman aşımı riski), **`DEBT-AE-01`** (`registry/repos-40.json` 40. kayıt anahtar sapması ve `security-http3-api` `ci_profile` hatası) ve **`TEST-AE-01`** (`96%+` hazırlık puanını hedefleyen `MR-AE-04-TEST-COVERAGE-90`).

---

## 8. `task-hub` Issue-First İş Akışı, XP Atfı ve Yönetişim Kasası Çapraz Referansları

1. **Issue-First Kayıt:** Doğrulanmış **Zaman Tüneli Tekli Oturum Açma (SSO)** `Citizen-ID` kimliğinizle [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) içinde onaylı bir `Task-UID` üstlenin.
2. **İmzalı Commit'ler ve 7 Dil Eşitliği:** `main` dalından ayrılın, commit'leri imzalayın (`git commit -s`), LF satır sonlarını koruyun, 7 `README` dilini senkronize tutun ve `docs/tasks/<TASK-UID>/README.md` dosyasını güncelleyin.
3. **Zorunlu Kapı Birleştirmesi ve XP Mutabakatı:** **ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı** geçilip PR birleştirildiğinde `FLOW_03_pr_merge_xp_settlement` doğrulanmış puanları **XP Katkı Defteri ve Uluslararası Özgeçmiş** kaydına işler.

| Yönetişim Kasası / Eş Depo | Senkronize Yapıt / Arayüz |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json` (71 sembol ve 8 etki yarıçapı kenarı) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | Anayasal mimari tüzükler ve aktif (41 depoluk) yönetişim standartları |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | İki dilli EN/FA yayın kuyruğu ve GEO mühendislik dosyaları |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | Yeniden kullanılabilir `@v2` kalite kapıları ve 40 karakterlik Action SHA kayıt defteri |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | 3 botlu yedekli yönlendirici, `/audit/bale-receipts` ve Bale Grubu `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json` (`en, fa, ar, ru, zh, tr, ja`) |

---

<!-- METARANG-GOV-GRAPH:START -->
## Canlı Yönetişim, Çapraz Depo Topolojisi ve Master Sheet Grafiği

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Resmî Rol ve Mimari Katman:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **GOV-STAGE-11 Teslimat Hattı:** Standart yönetişim kapılı `PR -> main` (`dokploy_stage_enabled: false`)
- **Yönetişim Kontrol Düzlemi Depoları:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Yaşayan Anayasa `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Üst Akış Sağlayıcılar:** Yok (bağımsız düğüm)
- **Alt Akış Tüketiciler (`LOCKSTEP` Eşleri):** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **Kataloglanmış Çekirdek Algoritmalar (`GOV-ALGO-10`):** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [Merkezî Kayıt Defteri](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Canlı 10 Sekmeli Master Google Sheet (Herkese Açık Yorumcu Bağlantıları):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
