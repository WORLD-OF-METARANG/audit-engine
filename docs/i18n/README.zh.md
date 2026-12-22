<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7)：** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **架构定位 (`devops-cybersecurity` · `REPO-040`)：** 面向 Metarang 国际开源元宇宙的自治双平面企业审计引擎（408 项组合信号 = 400 项结构检查 + 8 项实时运营流探测）、防多米诺自愈编排器、多仓库 MCP 服务器与 7 语言文档同步引擎。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang 国际开源元宇宙 / `audit-engine` (`REPO-040`)

**`WORLD-OF-METARANG/audit-engine`**（`REPO-040`，采用 `AGPL-3.0-only` 许可证）是 **Metarang 国际开源元宇宙** 全部 **40 个活跃仓库** 的 `Tier-0-Constitutional` 宪章级多仓库观测台与自治取证分析引擎。在每次周期性巡检中，它跨越两个正交平面评估 **408 项组合信号**——**平面 A**（`40 个仓库 × 10 个结构层级 = 400` 项确定性检查）与 **平面 B**（`8` 项跨仓库实时运营流探针）——强制执行防死循环与防多米诺级联断路器、生成扁平 SVG 状态徽章、通过 JSON-RPC 2.0 STDIO MCP 提供静态事实证据包（Ground-Truth Evidence Packs），并编排基于 Gemini CLI 的分阶段 7 语言文档同步流水线，与 **时间隧道统一身份认证 (Time-Tunnel SSO)**、**ci-actions@v2 四重零妥协质量门禁** 以及 **XP 贡献积分账本与国际工程履历** 深度联动。

---

## 1. 架构定位与四维治理分类法 (4D Governance Taxonomy)

以下所有指标均直接基于基线提交 `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`（`origin/main`）与 `code-graph/snapshots/repos/audit-engine.symbols.json` 源码核验得出。

| 治理维度 | 源码核验真值 (Ground-Truth) | 证据来源 |
| :--- | :--- | :--- |
| **仓库 ID 与标识** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **维度 1 — 学科分支** | `devops-cybersecurity`（DevOps 与网络安全） | `catalog/index-40-repos.json` |
| **维度 2 — 执行平面** | `AI-Governance-Specs`（`declarative-schema-or-ci`） | `catalog/index-40-repos.json` |
| **维度 3 — 关键等级** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **维度 4 — 审计版本与就绪度** | `AUDIT-v2026.12.19-R3` · 审计就绪度 **`87%`** | `audit-engine` 审计基线 |
| **基线提交 SHA (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **组合验证信号** | **`408`**（平面 A `400` 项结构检查 + 平面 B `8` 项运营流） | `engine/ten_layer_auditor.py` |
| **Bale 告警升级群组** | **`6129972728`**（通过 `github-bale-router` 三机器人故障转移） | `engine/operational_flow_probes.py` |
| **许可证与代码所有者** | `AGPL-3.0-only` · 全局 CODEOWNER `@hosseinqadiri`（`HM-2000001`） | `LICENSE`, `.github/CODEOWNERS` |
| **仓库规模指标** | **`47`** 个受控文件（含 `9` 个 `.pyc`）· **`1,371`** 行源码/工作流（共 `1,417` 行） | AST 与 Git 树直接扫描 |
| **索引符号与单元测试** | **`71`** 个索引符号 · **`2`** 个测试文件（`46` 行，**`3`** 个单元测试） | `code-graph` 与 `unittest` |
| **原子锁对等仓库** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | 跨仓库依赖网格 |

---

## 2. 跨仓库架构拓扑与执行流程

`audit-engine` 通过 8 条爆炸半径边（blast-radius edges）连接全部 40 个组织仓库、`github-bale-router`（`6129972728`）、`i18n-engine`（7 官方语言注册表）以及 5 大治理金库（`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`）。

### 2.1 跨仓库拓扑与爆炸半径流程图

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

### 2.2 周期性审计与防多米诺自愈时序图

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

## 3. 代码库解剖与完整导出符号表

`origin/main`（`93f32ec`）上的全部源码模块、工作流及测试文件索引如下（`1,371` 行源码/工作流 + `46` 行测试 = `1,417` 行总代码；`71` 个索引符号）：

| 文件路径 | 行数 | 类型 | 索引符号与核心职责 |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | `engine` 命名空间包标记。 |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — 执行 400 项结构检查、综合评分（`0.60*struct + 0.40*flows`）与快照持久化。 |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — 8 项实时运营流探针、EN/FA 双语标题门禁与 HTTP 423 锁校验。 |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H`（`2`）, `SELF_HEAL_COMMIT_PREFIX`（`chore(self-heal):`）, `compute_fault_fingerprint`（SHA-256）, `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — 防循环与防多米诺断路器。 |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — 生成 `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg`。 |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block`（含 Wave 1 扩展的 `build_language_switcher_bar`, `synchronize_repository_7lang_readmes`）— 加载 `i18n-engine` 语言并构建 `Schema.org` 头部。 |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — 加载并校验 `catalog/index-40-repos.json`。 |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`。 |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — JSON-RPC 2.0 STDIO MCP 服务器（`v2.1.1`）。 |
| `perf_k6/__init__.py` 与 `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — CPU >= 90% 或 RAM >= 90% 时触发熔断。 |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline`（`workflow_dispatch`，45 分钟超时）。 |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop`（`cron: "30 3 * * *"`）。 |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI`（v2.3.0 `ci-actions@v2` 统一调用器）。 |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate`（`2` 项单元测试：408 信号、EN/FA 标题检测、防循环/防多米诺门禁）。 |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog`（`origin/main` 上 `1` 项单元测试：活跃仓库（41 个）覆盖 8 大学科分支）。 |

---

## 4. 契约、MCP JSON-RPC 2.0 工具与 408 信号验证矩阵

### 4.1 双平面 408 信号评分矩阵 (`composite = 0.60 * struct + 0.40 * flows`)

| 平面 A — 10 个结构层级 (`40 × 10 = 400`) | 权重 | 平面 B — 8 项运营流 (`8` 探针) | 权重 |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance`（`ci-actions@v2`, `CODEOWNERS`） | 15 | `FLOW_01_task_hub_fanout_parity`（`SPLIT_PER_REPO`） | 18 |
| `L02_supply_chain_sha_sbom`（40 位 Action Commit SHA） | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance`（`LICENSE` 与 DCO） | 8 | `FLOW_03_pr_merge_xp_settlement`（XP 账本结算） | 14 |
| `L04_cross_repo_contract_drift`（Proto/OpenAPI/ABI） | 15 | `FLOW_04_ci_actions_40repo_drift`（`metarang-core.yml`） | 12 |
| `L05_build_test_parity`（构建清单与测试套件） | 15 | `FLOW_05_workers_rpc_3bot_health`（`/health` + 3 机器人） | 12 |
| `L06_sast_secret_hygiene`（密钥卫生与 `.gitignore`） | 10 | `FLOW_06_contracts_abi_sdk_i18n`（SDK 与语言同步） | 10 |
| `L07_code_health_complexity`（代码健康基线） | 5 | `FLOW_07_topology_codegraph_mcp`（`metarang.dna.json`） | 8 |
| `L08_readme_7lang_seo`（7 语言 + `Schema.org`） | 8 | `FLOW_08_sheet_lock_and_http423`（HTTP 423 锁保护） | 8 |
| `L09_ai_native_readiness`（`GEMINI.md` + `docs/tasks`） | 6 | **平面 B 合计** | **100** |
| `L10_operational_sla_hygiene`（运营 SLA 基线） | 6 | **平面 A 合计（单仓库）** | **100** |

### 4.2 MCP JSON-RPC 2.0 STDIO 工具 (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

仅服务预计算静态目录文件，并对包含 `..`、`.env*`、`.pem` 和 `.key` 的请求返回 `FORBIDDEN_PATH`：

| MCP 工具名称 | 参数 | 返回的事实载荷 |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | 4D 分类、AST 指标、入口点、脚本、契约、环境变量键及就绪度评分。 |
| `list_org_40_taxonomy` | *(无)* | 全部 40 个仓库按 8 大学科分支与 4 个治理维度整理的清单。 |
| `get_i18n_glossary` | *(无)* | 活跃的 7+N 官方语言列表与规范多语言术语表。 |
| `read_repo_source_file` | `repo_slug`, `relative_path` | 静态目录中索引的入口点、构建/测试脚本、契约与 README 标题。 |

**契约漂移说明：** `registry/repos-40.json` 在第 1–39 条使用 `name` 而第 40 条使用 `repo_slug`（`DEBT-AE-01`）；`badge_generator.py` 在 `audit-engine.svg` 硬编码 `95%` 而非计算值 `87%`（`SEC-AE-05`）。

### 4.3 真实运行示例（审计器与 MCP STDIO 调用）

```bash
# 1. 离线验证已提交的 408 信号审计快照
python3 engine/ten_layer_auditor.py --validate-only

# 2. 对本地 活跃仓库（41 个）工作区执行完整双平面审计
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# 3. 直接通过 JSON-RPC 2.0 STDIO 调用 mcp/polyrepo-stdio-server.mjs
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## 5. 精确安装、审计、MCP 与测试命令

核心运行时仅依赖 **Python 3.12+ 标准库** 与 **Node.js 20+ 原生 ESM**（零第三方运行时依赖）：

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# 在不生成 .pyc 字节码的前提下运行单元测试
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# 验证已提交的 活跃仓库（41 个） / 408 信号快照
python3 engine/ten_layer_auditor.py --validate-only

# 通过 STDIO 列出所有导出的 MCP 工具
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# 运行分阶段云端取证与 7 语言文档工作进程
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## 6. 环境变量与运行时配置矩阵

| 环境变量 | 使用组件 | 必需性 | 默认值 / 行为 | 安全处理规范 |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | 可选 | 上级目录（`../..`） | 解析 `.metarang-intel-cache`、`catalog/index-40-repos.json` 与 `i18n-engine/registry/locales.json`。 |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | 条件必需 | 空 | 通过 GitHub Secrets 显式注入；严禁提交或日志打印。 |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | 可选 | 回退至 `GEMINI_API_KEY` | 取证任务专用配额隔离密钥；在工作子进程中覆盖 `GEMINI_API_KEY`。 |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | 可选 | 级联：`gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | 当前工作流设为 `gemini-3.8-flash`（已在 `SEC-AE-01` 中追踪对齐）。 |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | 条件必需 | 空 | 由 `actions/create-github-app-token` 签发的短时 GitHub App 令牌。 |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | 可选 | `$RUNNER_TEMP/metarang-forensic-stage` | 分阶段取证档案与 7 语言文档包的输出目录。 |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | CI 密钥 | 无 | 用于签发组织范围令牌的 GitHub App 数字 ID。 |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | CI 密钥 | 无 | 仅存放于 GitHub Actions Secrets 中的 PEM 私钥。 |

---

## 7. ci-actions@v2 四重零妥协质量门禁与活跃取证审计记录

所有 Pull Request 均须通过 `.github/workflows/metarang-core.yml` 中的 **ci-actions@v2 四重零妥协质量门禁**：

1. **`governance`**：强制 Conventional Commits、`git commit -s` DCO 签署、`task-hub` `Task-UID`、`Citizen-ID` 及议题关闭链接。
2. **`auto-ci` 与 `domain-pr-gates`**：执行单元测试、LF 换行符校验与结构 Schema 检查。
3. **`security-gate`**：运行 Gitleaks、Semgrep SAST、Trivy 与 40 位 Commit SHA 锁定检查，强制显式传递密钥（禁止 `secrets: inherit`），严禁任何内联扫描器绕过标记。
4. **`ai-spec-gate`**（`needs: [governance, security-gate]`）：串行排队的 Gemini 规格一致性门禁。

### 7.1 活跃取证审计发现 (`AUDIT-v2026.12.19-R3`)

| 发现编号 | 严重级别 | 位置 | 事实核验发现与追踪任务 |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | 未锁定版本的 `npm install -g @google/gemini-cli`、checkout/setup-python 40 位 SHA 不一致、非标准 `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'` 及无条件 `--force` 推送（`MR-AE-02-CLOUD-WORKFLOW-PIN`，P0）。 |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | 因缺少 `.gitignore`，9 个 Python 3.14 `.pyc` 二进制字节码文件被提交到 `origin/main`（`MR-AE-01-GITIGNORE-PYC`，P0）。 |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | `_http_json()` 中未认证 HTTP 探针宽泛捕获 `Exception`，缺少严格响应 Schema 校验与 `X-Audit-Key` 请求头（`MR-AE-05-PROBE-AUTH`，P2）。 |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | 在共享环境中通过 `subprocess.run` 携 `CROSS_REPO_TOKEN` 调用 `gh auth setup-git` 与外部 `gemini` CLI，除 `SAFE_SLUG_RE` 外缺乏更严格的输出/路径隔离。 |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | 在 `badges/audit-engine.svg` 中硬编码 `95%`，未从 `audits/latest-audit-report.json` 动态读取 `87%`（`MR-AE-03-REGISTRY-PARITY`，P1）。 |

`EP-ORG-AUDIT-00` 下的附加演进事项：**`PERF-AE-01`**（超过 4–5 个大型仓库时串行 8 轮 Gemini 循环存在 45 分钟超时风险）、**`DEBT-AE-01`**（`registry/repos-40.json` 第 40 项键名漂移及 `security-http3-api` `ci_profile` 误标）以及 **`TEST-AE-01`**（`MR-AE-04-TEST-COVERAGE-90`，目标将审计就绪度提升至 `96%+`）。

---

## 8. `task-hub` 议题优先工作流、XP 归属与治理金库交叉引用

1. **议题优先立项：** 在 [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) 认领经批准的 `Task-UID`，并关联通过 **时间隧道统一身份认证 (Time-Tunnel SSO)** 验证的 `Citizen-ID`。
2. **签名提交与 7 语言同步：** 从 `main` 检出分支，使用 `git commit -s` 签署 DCO，保持 LF 换行，同步全部 7 种语言 `README` 并在 `docs/tasks/<TASK-UID>/README.md` 记录交付说明。
3. **零妥协合并与 XP 结算：** 通过 **ci-actions@v2 四重零妥协质量门禁** 并合并 PR 后，`FLOW_03_pr_merge_xp_settlement` 自动将核验积分写入 **XP 贡献积分账本与国际工程履历**。

| 治理金库 / 对等仓库 | 同步产物 / 接口 |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json`（71 个符号与 8 条爆炸半径边） |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | 宪章级架构规范与 活跃仓库（41 个）治理标准 |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | EN/FA 双语发布队列与 GEO 工程档案 |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | 可复用 `@v2` 质量门禁与 40 位 Action SHA 注册表 |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | 三机器人故障转移路由器、`/audit/bale-receipts` 与 Bale 群组 `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json`（`en, fa, ar, ru, zh, tr, ja`） |

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** 无（独立节点或控制平面）
- **下游消费方（`LOCKSTEP` 协同节点）:** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
