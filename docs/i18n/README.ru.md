<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **Архитектурная роль (`devops-cybersecurity` · `REPO-040`):** Автономный двухплоскостной движок корпоративного аудита (408 сигналов = 400 структурных проверок + 8 живых операционных потоков), оркестратор самовосстановления с защитой от эффекта домино, полирепозиторный MCP-сервер и синхронизатор 7-язычной документации для проекта Метавселенная Метаранг.
<!-- METARANG-7LANG-HEADER-END -->

# Метавселенная Метаранг / `audit-engine` (`REPO-040`)

Репозиторий **`WORLD-OF-METARANG/audit-engine`** (`REPO-040`, лицензия `AGPL-3.0-only`) — это конституционная обсерватория уровня `Tier-0-Constitutional` и автономный движок технического аудита для всех **40 активных репозиториев** экосистемы **Метавселенная Метаранг**. На каждом циклическом проходе он оценивает **408 комбинированных сигналов** — **Плоскость A** (`активных репозиториев (41 через `repo-registry.json`) × 10 структурных уровней = 400` детерминированных проверок) и **Плоскость B** (`8` живых зондов межрепозиторных операционных потоков) — применяет предохранители против зацикливания и каскадного домино, генерирует плоские SVG-бейджи статуса, отдает статические пакеты доказательств (Ground-Truth Evidence Packs) через JSON-RPC 2.0 STDIO MCP-сервер и оркестрирует поэтапную синхронизацию 7-язычной документации через Gemini CLI с интеграцией в **Единый вход «Туннель времени» (SSO)**, **Четыре обязательных шлюза ci-actions@v2** и **Реестр опыта XP и международного резюме**.

---

## 1. Архитектурная роль и 4D-таксономия управления

Все метрики ниже верифицированы напрямую по базовому коммиту `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` (`origin/main`) и снимку `code-graph/snapshots/repos/audit-engine.symbols.json`.

| Измерение управления | Подтвержденное значение (Ground-Truth) | Источник доказательств |
| :--- | :--- | :--- |
| **ID и слаг репозитория** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **Изм. 1 — Научная ветвь** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Изм. 2 — Плоскость исполнения** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Изм. 3 — Уровень критичности** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Изм. 4 — Версия аудита и готовность** | `AUDIT-v2026.12.19-R3` · индекс готовности **`87%`** | Базовая линия `audit-engine` |
| **Базовый SHA коммита (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **Комбинированные сигналы** | **`408`** (`400` структурных Плоскости A + `8` потоков Плоскости B) | `engine/ten_layer_auditor.py` |
| **Группа эскалации Bale** | **`6129972728`** (отказоустойчивость 3 ботов `github-bale-router`) | `engine/operational_flow_probes.py` |
| **Лицензия и владелец** | `AGPL-3.0-only` · глобальный CODEOWNER `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Размер репозитория** | **`47`** файлов (`9` `.pyc`) · **`1,371`** строк кода/воркфлоу (`1,417` всего) | AST-скан и дерево Git |
| **Символы и модульные тесты** | **`71`** индексированный символ · **`2`** тест-файла (`46` строк, **`3`** теста) | `code-graph` и `unittest` |
| **Партнеры атомарной блокировки** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | Граф зависимостей |

---

## 2. Межрепозиторная архитектура и потоки выполнения

`audit-engine` связывает все активных репозиториев (41 через `repo-registry.json`) организации, маршрутизатор `github-bale-router` (`6129972728`), реестр 7 локалей `i18n-engine` и 5 хранилищ управления (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`) через 8 ребер радиуса поражения (blast-radius).

### 2.1 Блок-схема межрепозиторной топологии и радиуса поражения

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

### 2.2 Диаграмма последовательности циклического аудита и самовосстановления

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

## 3. Анатомия кодовой базы и полная таблица экспортируемых символов

Все исходные модули, рабочие процессы и тесты в `origin/main` (`93f32ec`) проиндексированы ниже (`1,371` строк кода/воркфлоу + `46` строк тестов = `1,417` строк кода; `71` символ):

| Путь к файлу | LOC | Тип | Индексированные символы и основная роль |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | Маркер пространства имен пакета `engine`. |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — 400 структурных проверок, композитная оценка (`0.60*struct + 0.40*flows`), сохранение снимков. |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — 8 живых зондов, шлюз двуязычных заголовков EN/FA, проверка блокировки HTTP 423. |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H` (`2`), `SELF_HEAL_COMMIT_PREFIX` (`chore(self-heal):`), `compute_fault_fingerprint` (SHA-256), `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — защита от циклов и домино. |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — генерация `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg`. |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block` (а также `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`) — загрузчик локалей `i18n-engine` и генератор заголовков `Schema.org`. |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — загрузка и валидация `catalog/index-40-repos.json`. |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`. |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — JSON-RPC 2.0 STDIO MCP-сервер (`v2.1.1`). |
| `perf_k6/__init__.py` и `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — срабатывание предохранителя при CPU >= 90% или RAM >= 90%. |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline` (`workflow_dispatch`, таймаут 45 мин). |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop` (`cron: "30 3 * * *"`). |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` (вызов `ci-actions@v2`, версия v2.3.0). |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate` (`2` модульных теста: 408 сигналов, детектор EN/FA заголовков, защита от циклов/домино). |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog` (`1` модульный тест в `origin/main`: активных репозиториев (41 через `repo-registry.json`) в 8 научных ветвях). |

---

## 4. Контракты, инструменты MCP JSON-RPC 2.0 и матрица 408 сигналов

### 4.1 Двухплоскостная матрица 408 сигналов (`composite = 0.60 * struct + 0.40 * flows`)

| Плоскость A — 10 структурных уровней (`40 × 10 = 400`) | Вес | Плоскость B — 8 операционных потоков (`8` зондов) | Вес |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance` (`ci-actions@v2`, `CODEOWNERS`) | 15 | `FLOW_01_task_hub_fanout_parity` (`SPLIT_PER_REPO`) | 18 |
| `L02_supply_chain_sha_sbom` (40-символьные SHA экшенов) | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance` (`LICENSE` и DCO) | 8 | `FLOW_03_pr_merge_xp_settlement` (начисление XP) | 14 |
| `L04_cross_repo_contract_drift` (Proto/OpenAPI/ABI) | 15 | `FLOW_04_ci_actions_40repo_drift` (`metarang-core.yml`) | 12 |
| `L05_build_test_parity` (манифест сборки + тесты) | 15 | `FLOW_05_workers_rpc_3bot_health` (`/health` + 3 бота) | 12 |
| `L06_sast_secret_hygiene` (секреты + `.gitignore`) | 10 | `FLOW_06_contracts_abi_sdk_i18n` (SDK и локали) | 10 |
| `L07_code_health_complexity` (базовый индекс здоровья) | 5 | `FLOW_07_topology_codegraph_mcp` (`metarang.dna.json`) | 8 |
| `L08_readme_7lang_seo` (7 языков + `Schema.org`) | 8 | `FLOW_08_sheet_lock_and_http423` (блокировка HTTP 423) | 8 |
| `L09_ai_native_readiness` (`GEMINI.md` + `docs/tasks`) | 6 | **Итого Плоскость B** | **100** |
| `L10_operational_sla_hygiene` (базовый SLA) | 6 | **Итого Плоскость A (на репозиторий)** | **100** |

### 4.2 Инструменты MCP JSON-RPC 2.0 STDIO (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

Сервер отдает только статические файлы каталога и отклоняет пути с `..`, `.env*`, `.pem` и `.key` с ошибкой `FORBIDDEN_PATH`:

| Инструмент MCP | Аргументы | Возвращаемая полезная нагрузка (Ground-Truth) |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | 4D-таксономия, AST-метрики, точки входа, скрипты, контракты, env-ключи, индекс готовности. |
| `list_org_40_taxonomy` | *(нет)* | Реестр всех активных репозиториев (41 через `repo-registry.json`) по 8 научным ветвям и 4 измерениям управления. |
| `get_i18n_glossary` | *(нет)* | Активные 7+N официальных локалей и канонический многоязычный глоссарий. |
| `read_repo_source_file` | `repo_slug`, `relative_path` | Индексированные в каталоге точки входа, скрипты сборки/тестов, контракты и заголовки README. |

**Замечание о дрейфе контракта:** `registry/repos-40.json` использует `name` в записях 1–39 против `repo_slug` в записи 40 (`DEBT-AE-01`), а `badge_generator.py` жестко задает `95%` в `audit-engine.svg` вместо вычисленных `87%` (`SEC-AE-05`).

### 4.3 Реальные примеры запуска (Аудитор и STDIO MCP)

```bash
# 1. Автономная проверка зафиксированных снимков 408 сигналов
python3 engine/ten_layer_auditor.py --validate-only

# 2. Полный двухплоскостной аудит локального рабочего пространства из активных репозиториев (41 через `repo-registry.json`)
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# 3. Прямой вызов JSON-RPC 2.0 STDIO MCP-сервера mcp/polyrepo-stdio-server.mjs
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## 5. Точные команды установки, аудита, MCP и тестирования

Базовая среда выполнения опирается на **стандартную библиотеку Python 3.12+** и **нативный Node.js 20+ ESM** (ноль внешних runtime-зависимостей):

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# Запуск модульных тестов без генерации байткода .pyc
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# Валидация зафиксированных снимков (активных репозиториев (41 через `repo-registry.json`) / 408 сигналов)
python3 engine/ten_layer_auditor.py --validate-only

# Список экспортируемых инструментов MCP через STDIO
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# Запуск поэтапного воркера форензики и 7-язычной документации
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## 6. Матрица переменных окружения и конфигурации

| Переменная | Потребитель | Обязательна | Значение по умолчанию / Поведение | Обработка безопасности |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | Опционально | Родительский каталог (`../..`) | Определяет пути к `.metarang-intel-cache`, `catalog/index-40-repos.json` и `i18n-engine/registry/locales.json`. |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | Условно | Пусто | Передается явно через GitHub Secrets; никогда не коммитится и не выводится в логи. |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | Опционально | Откат к `GEMINI_API_KEY` | Выделенный ключ с изолированной квотой для форензики; переопределяет `GEMINI_API_KEY` в подпроцессах. |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | Опционально | Каскад: `gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | Воркфлоу сейчас задает `gemini-3.8-flash` (отслеживается в `SEC-AE-01`). |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | Условно | Пусто | Короткоживущий токен GitHub App, выдаваемый `actions/create-github-app-token`. |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | Опционально | `$RUNNER_TEMP/metarang-forensic-stage` | Каталог вывода для досье и 7-язычных пакетов. |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | Секрет CI | Нет | Числовой ID GitHub App для генерации токенов организации. |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | Секрет CI | Нет | Приватный PEM-ключ, хранимый строго в GitHub Actions Secrets. |

---

## 7. Четыре обязательных шлюза ci-actions@v2 и активные находки аудита

Каждый Pull Request проходит **Четыре обязательных шлюза ci-actions@v2** из `.github/workflows/metarang-core.yml`:

1. **`governance`**: Conventional Commits, подпись DCO (`git commit -s`), `Task-UID` из `task-hub`, `Citizen-ID` и ссылки закрытия задач.
2. **`auto-ci` и `domain-pr-gates`**: модульные тесты, строгие переводы строк LF и проверка структурных схем.
3. **`security-gate`**: Gitleaks, Semgrep SAST, Trivy, фиксация 40-символьных Commit SHA, явная передача секретов (запрет `secrets: inherit`) и полный запрет встроенных аннотаций обхода сканеров.
4. **`ai-spec-gate`** (`needs: [governance, security-gate]`): последовательный AI-шлюз проверки соответствия спецификации.

### 7.1 Активные находки форензик-аудита (`AUDIT-v2026.12.19-R3`)

| ID находки | Критичность | Расположение | Подтвержденная находка и задача исправления |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | Незафиксированная установка `npm install -g @google/gemini-cli`, расхождение 40-символьных SHA checkout/setup-python, нестандартный `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'` и безусловный `--force` push (`MR-AE-02-CLOUD-WORKFLOW-PIN`, P0). |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 9 скомпилированных бинарных файлов Python 3.14 `.pyc` зафиксированы в `origin/main` из-за отсутствия `.gitignore` (`MR-AE-01-GITIGNORE-PYC`, P0). |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | Неаутентифицированные HTTP-зонды в `_http_json()` перехватывают общий `Exception` без строгой проверки схемы ответа и заголовка `X-Audit-Key` (`MR-AE-05-PROBE-AUTH`, P2). |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | Вызов `gh auth setup-git` и `gemini` CLI через `subprocess.run` с `CROSS_REPO_TOKEN` в общей среде без дополнительной изоляции путей сверх `SAFE_SLUG_RE`. |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | Жестко задает `95%` в `badges/audit-engine.svg` вместо чтения вычисленных `87%` из `audits/latest-audit-report.json` (`MR-AE-03-REGISTRY-PARITY`, P1). |

Дополнительные пункты в `EP-ORG-AUDIT-00`: **`PERF-AE-01`** (риск таймаута 45 мин при последовательном 8-проходном цикле Gemini для более 4–5 репозиториев), **`DEBT-AE-01`** (дрейф ключа записи #40 в `registry/repos-40.json` и неверный `ci_profile` у `security-http3-api`) и **`TEST-AE-01`** (`MR-AE-04-TEST-COVERAGE-90`, цель — `96%+` готовности).

---

## 8. Процесс Issue-First в `task-hub`, начисление XP и ссылки на хранилища управления

1. **Прием задач Issue-First:** Получите утвержденный `Task-UID` в [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub), привязанный к вашему верифицированному `Citizen-ID` через **Единый вход «Туннель времени» (SSO)**.
2. **Подписанные коммиты и паритет 7 языков:** Создайте ветку от `main`, подпишите коммиты (`git commit -s`), сохраняйте LF, синхронизируйте все 7 локалей `README` и обновите `docs/tasks/<TASK-UID>/README.md`.
3. **Слияние без исключений и учет XP:** После прохождения **Четыре обязательных шлюза ci-actions@v2** и слияния PR поток `FLOW_03_pr_merge_xp_settlement` начисляет подтвержденные баллы в **Реестр опыта XP и международного резюме**.

| Хранилище управления / Партнерский репозиторий | Синхронизированный артефакт / Интерфейс |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json` (71 символ и 8 ребер радиуса поражения) |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | Конституционные архитектурные хартии и стандарты управления 40 репозиториями |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | Двуязычная очередь публикаций EN/FA и инженерные досье GEO |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | Переиспользуемые шлюзы `@v2` и реестр 40-символьных SHA экшенов |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | Отказоустойчивый 3-бот маршрутизатор, `/audit/bale-receipts` и группа Bale `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json` (`en, fa, ar, ru, zh, tr, ja`) |

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** Нет (независимый узел)
- **Потребители вниз по потоку (`LOCKSTEP`):** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
