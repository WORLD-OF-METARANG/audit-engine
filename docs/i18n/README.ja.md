<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / audit-engine" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/audit-engine" />
  <meta itemprop="programmingLanguage" content="Python 3.12, Node.js ESM (MCP STDIO), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/docs/i18n/README.ja.md)
> **アーキテクチャ上の役割 (`devops-cybersecurity` · `REPO-040`):** Metarang オープンソースメタバース向けの自律型二層エンタープライズ監査エンジン（408シグナル = 400構造チェック + 8ライブ運用フロー）、ドミノ防止自己修復オーケストレーター、ポリレポMCPサーバー、および7言語ドキュメント同期エンジン。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang オープンソースメタバース / `audit-engine` (`REPO-040`)

**`WORLD-OF-METARANG/audit-engine`**（`REPO-040`、ライセンス：`AGPL-3.0-only`）は、**Metarang オープンソースメタバース** を構成する全 **40個のアクティブリポジトリ** を統治する `Tier-0-Constitutional` 層のポリレポ観測基盤および自律型フォレンジック監査エンジンです。各定期スキャンで直交する2平面にわたり **408個の複合シグナル**——**Plane A**（`全アクティブ・リポジトリ（41） × 10構造レイヤー = 400` 決定論的チェック）および **Plane B**（`8` ライブ横断運用フロープローブ）——を評価し、無限ループおよびドミノ連鎖を防止するサーキットブレーカーを強制適用し、フラットSVGステータスバッジを生成し、JSON-RPC 2.0 STDIO MCP 経由で静的エビデンスパック（Ground-Truth Evidence Packs）を提供するとともに、**タイムトンネル統合認証 (Time-Tunnel SSO)**、**ci-actions@v2 4段階ゼロオーバーライド品質ゲート**、および **XP貢献台帳および国際エンジニア実績** に連動した段階的 Gemini CLI 7言語ドキュメント同期を統括します。

---

## 1. アーキテクチャ上の役割と4次元ガバナンス分類法 (4D Governance Taxonomy)

以下の全指標はベースラインコミット `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`（`origin/main`）および `code-graph/snapshots/repos/audit-engine.symbols.json` から直接検証されています。

| ガバナンス次元 | ソース検証済み真値 (Ground-Truth) | 証跡ソース |
| :--- | :--- | :--- |
| **リポジトリID・スラッグ** | `REPO-040` · `WORLD-OF-METARANG/audit-engine` | `catalog/index-40-repos.json` |
| **次元1 — 科学ブランチ** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **次元2 — 実行プレーン** | `AI-Governance-Specs`（`declarative-schema-or-ci`） | `catalog/index-40-repos.json` |
| **次元3 — 重要度ティア** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **次元4 — 監査版と準備度** | `AUDIT-v2026.12.19-R3` · 監査準備度スコア **`87%`** | `audit-engine` 基準値 |
| **ベースラインSHA (`main`)** | `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375` | `git rev-parse origin/main` |
| **複合検証シグナル** | **`408`**（Plane A 構造 `400` + Plane B 運用フロー `8`） | `engine/ten_layer_auditor.py` |
| **Bale エスカレーション群** | **`6129972728`**（`github-bale-router` 3ボットフェイルオーバー） | `engine/operational_flow_probes.py` |
| **ライセンス・所有者** | `AGPL-3.0-only` · グローバル CODEOWNER `@hosseinqadiri`（`HM-2000001`） | `LICENSE`, `.github/CODEOWNERS` |
| **リポジトリ規模** | **`47`** ファイル（`.pyc` `9` 件含む）· **`1,371`** 行ソース/ワークフロー（計 `1,417` 行） | ASTおよびGitツリー解析 |
| **シンボル・単体テスト** | **`71`** 索引シンボル · **`2`** テストファイル（`46` 行、**`3`** 単体テスト） | `code-graph`・`unittest` |
| **アトミックロック連携先** | `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` | 依存関係メッシュ |

---

## 2. リポジトリ横断アーキテクチャと実行フロー

`audit-engine` は組織内の全全アクティブ・リポジトリ（41）、`github-bale-router`（`6129972728`）、`i18n-engine`（7公式ロケール）、および5つのガバナンスボールト（`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`）を8本のブラストラディウス（影響半径）エッジで接続します。

### 2.1 リポジトリ横断トポロジ・影響半径フローチャート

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

### 2.2 定期監査・ドミノ防止自己修復シーケンス図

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

## 3. コードベース構造および全エクスポートシンボル一覧

`origin/main`（`93f32ec`）上の全ソースモジュール・ワークフロー・テストファイルを以下に索引化します（ソース/ワークフロー `1,371` 行 + テスト `46` 行 = 合計 `1,417` 行、索引シンボル `71` 件）：

| ファイルパス | 行数 | 種別 | 索引シンボルと主要責務 |
| :--- | :---: | :--- | :--- |
| `engine/__init__.py` | 0 | `python` | `engine` パッケージ名前空間マーカー。 |
| `engine/ten_layer_auditor.py` | 240 | `python` | `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`, `audit_repo_10_layers`, `run_two_plane_audit`, `validate_committed_snapshots` — 400構造チェック、複合スコア（`0.60*struct + 0.40*flows`）算出、スナップショット永続化。 |
| `engine/operational_flow_probes.py` | 119 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`, `run_eight_operational_flow_probes` — 8ライブフロープローブ、EN/FAバイリンガルタイトルゲート、HTTP 423ロック検証。 |
| `engine/self_healing_orchestrator.py` | 58 | `python` | `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H`（`2`）, `SELF_HEAL_COMMIT_PREFIX`（`chore(self-heal):`）, `compute_fault_fingerprint`（SHA-256）, `evaluate_repair_eligibility`, `evaluate_blast_radius_gate` — ループ・ドミノ防止サーキットブレーカー。 |
| `engine/badge_generator.py` | 43 | `python` | `render_flat_svg_badge`, `generate_all_badges` — `org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`, `org-defects.svg`, `audit-engine.svg` を生成。 |
| `engine/readme_7lang_synchronizer.py` | 43 | `python` | `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block`（Wave 1拡張の `build_language_switcher_bar`, `synchronize_repository_7lang_readmes` を含む）— `i18n-engine` ロケール読込と `Schema.org` ヘッダ生成。 |
| `engine/evidence_pack_builder.py` | 13 | `python` | `ROOT`, `CATALOG_FP`, `load_40_repo_catalog` — `catalog/index-40-repos.json` を読込・検証。 |
| `engine/cloud_gemini_7lang_worker.py` | 548 | `python` | `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`, `CODE_EXTS`, `FUNC_PATTERNS`, `IMPORT_PATTERNS`, `LOCALES_7`, `get_work_dirs`, `sanitize_md`, `query_local_mcp_context`, `harvest_deep_source_forensics`, `build_header`, `setup_workspace_mcp`, `detect_cli_flags`, `call_gemini_rest_fallback`, `invoke_gemini`, `process_one_repo_forensic_and_7lang`, `main`。 |
| `mcp/polyrepo-stdio-server.mjs` | 140 | `javascript` | `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`, `handleToolCall`, `handleJsonRpcMessage` — JSON-RPC 2.0 STDIO MCP サーバー（`v2.1.1`）。 |
| `perf_k6/__init__.py` & `perf_k6/adaptive_scheduler.py` | 6 | `python` | `evaluate_telemetry_circuit_breaker(cpu_pct, ram_pct)` — CPU >= 90% または RAM >= 90% で遮断発動。 |
| `.github/workflows/cloud-gemini-7lang-readme-sync.yml` | 75 | `workflow` | `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline`（`workflow_dispatch`、45分タイムアウト）。 |
| `.github/workflows/cyclic-audit-loop.yml` | 26 | `workflow` | `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop`（`cron: "30 3 * * *"`）。 |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI`（v2.3.0 `ci-actions@v2` 呼び出し）。 |
| `tests/test_audit_engine.py` | 33 | `python` | `TestTwoPlaneAuditAndTitleGate`（単体テスト `2` 件：408シグナル、EN/FAタイトル検出、ループ・ドミノ防止）。 |
| `tests/test_evidence_pack.py` | 13 | `python` | `TestEvidencePackCatalog`（`origin/main` 上の単体テスト `1` 件：8科学ブランチ・全アクティブ・リポジトリ（41）分類検証）。 |

---

## 4. コントラクト、MCP JSON-RPC 2.0 ツールおよび408シグナル検証マトリクス

### 4.1 二層408シグナル評価マトリクス (`composite = 0.60 * struct + 0.40 * flows`)

| Plane A — 10構造レイヤー (`40 × 10 = 400`) | 配点 | Plane B — 8運用フロー (`8` プローブ) | 配点 |
| :--- | :---: | :--- | :---: |
| `L01_git_ci_governance`（`ci-actions@v2`, `CODEOWNERS`） | 15 | `FLOW_01_task_hub_fanout_parity`（`SPLIT_PER_REPO`） | 18 |
| `L02_supply_chain_sha_sbom`（40桁Action SHA固定） | 12 | `FLOW_02_media_cron_sheet_bale_and_bilingual_titles` | 18 |
| `L03_license_dco_compliance`（`LICENSE`・DCO） | 8 | `FLOW_03_pr_merge_xp_settlement`（XP台帳精算） | 14 |
| `L04_cross_repo_contract_drift`（Proto/OpenAPI/ABI） | 15 | `FLOW_04_ci_actions_40repo_drift`（`metarang-core.yml`） | 12 |
| `L05_build_test_parity`（ビルド定義＋テスト） | 15 | `FLOW_05_workers_rpc_3bot_health`（`/health`＋3ボット） | 12 |
| `L06_sast_secret_hygiene`（機密検知＋`.gitignore`） | 10 | `FLOW_06_contracts_abi_sdk_i18n`（SDK・ロケール同期） | 10 |
| `L07_code_health_complexity`（コード健全性基準） | 5 | `FLOW_07_topology_codegraph_mcp`（`metarang.dna.json`） | 8 |
| `L08_readme_7lang_seo`（7言語＋`Schema.org`） | 8 | `FLOW_08_sheet_lock_and_http423`（HTTP 423ロック） | 8 |
| `L09_ai_native_readiness`（`GEMINI.md`＋`docs/tasks`） | 6 | **Plane B 合計** | **100** |
| `L10_operational_sla_hygiene`（SLA基準） | 6 | **Plane A 合計（リポジトリ毎）** | **100** |

### 4.2 MCP JSON-RPC 2.0 STDIO ツール (`metarang-polyrepo-mcp` v2.1.1 · `2024-11-05`)

事前計算済み静的カタログファイルのみを返却し、`..`、`.env*`、`.pem`、`.key` パスは `FORBIDDEN_PATH` で拒否します：

| MCP ツール名 | 引数 | 返却される検証済みペイロード |
| :--- | :--- | :--- |
| `get_repo_evidence_pack` | `repo_slug` | 4次元分類、AST指標、エントリポイント、スクリプト、コントラクト、環境変数キー、準備度スコア。 |
| `list_org_40_taxonomy` | *(なし)* | 8科学ブランチ・4次元に分類された全全アクティブ・リポジトリ（41）の一覧。 |
| `get_i18n_glossary` | *(なし)* | 有効な7+N公式ロケールと標準多言語用語集。 |
| `read_repo_source_file` | `repo_slug`, `relative_path` | カタログ索引済みのエントリポイント、ビルド/テストスクリプト、コントラクト、README見出し。 |

**コントラクトドリフト注記：** `registry/repos-40.json` は1〜39件目で `name`、40件目で `repo_slug` を使用しており（`DEBT-AE-01`）、`badge_generator.py` は算出値 `87%` ではなく `95%` を `audit-engine.svg` にハードコードしています（`SEC-AE-05`）。

### 4.3 実践利用スニペット（監査実行・MCP STDIO 呼び出し）

```bash
# 1. コミット済み408シグナル監査スナップショットのオフライン検証
python3 engine/ten_layer_auditor.py --validate-only

# 2. ローカル全アクティブ・リポジトリ（41）環境でのフル二層監査スキャン
python3 engine/ten_layer_auditor.py --audit-version AUDIT-v2026.12.19-R3

# 3. mcp/polyrepo-stdio-server.mjs の JSON-RPC 2.0 STDIO 直接呼び出し
printf '%s\n%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_repo_evidence_pack","arguments":{"repo_slug":"audit-engine"}}}' \
  | METARANG_ORG_BASE=/path/to/WORLD-OF-METARANG node mcp/polyrepo-stdio-server.mjs
```

---

## 5. 正確なインストール・監査・MCP・テストコマンド

コアランタイムは **Python 3.12+ 標準ライブラリ** と **Node.js 20+ ネイティブ ESM** のみで動作します（外部ランタイム依存ゼロ）：

```bash
git clone https://github.com/WORLD-OF-METARANG/audit-engine.git && cd audit-engine
python3 --version && node --version

# .pyc バイトコードを生成せずに単体テストを実行
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# コミット済み全アクティブ・リポジトリ（41）／408シグナルのスナップショットを検証
python3 engine/ten_layer_auditor.py --validate-only

# STDIO経由でエクスポート済みMCPツール一覧を取得
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node mcp/polyrepo-stdio-server.mjs

# 段階的フォレンジック・7言語ドキュメントワーカーを実行
METARANG_BUNDLE_OUT=/tmp/metarang-forensic-stage \
  python3 engine/cloud_gemini_7lang_worker.py --stage-id stage1-devops --repos-csv audit-engine
```

---

## 6. 環境変数・ランタイム設定マトリクス

| 環境変数 | 利用コンポーネント | 必須 | デフォルト／挙動 | セキュリティ取扱い |
| :--- | :--- | :---: | :--- | :--- |
| `METARANG_ORG_BASE` | `polyrepo-stdio-server.mjs`, `cloud_gemini_7lang_worker.py` | 任意 | 親ディレクトリ (`../..`) | `.metarang-intel-cache`、`catalog/index-40-repos.json`、`i18n-engine/registry/locales.json` を解決。 |
| `GEMINI_API_KEY` | `cloud-gemini-7lang-readme-sync.yml`, `metarang-core.yml` | 条件付 | 空 | GitHub Secrets で明示渡し。コミットおよびログ出力厳禁。 |
| `GEMINI_FORENSIC_API_KEY` | `cloud_gemini_7lang_worker.py` | 任意 | `GEMINI_API_KEY` へフォールバック | フォレンジック用クォータ分離キー。子プロセス内で `GEMINI_API_KEY` を上書き。 |
| `PREFERRED_GEMINI_MODEL` | `cloud_gemini_7lang_worker.py` | 任意 | カスケード：`gemini-2.5-flash` -> `2.5-flash-lite` -> `2.0-flash` -> `2.0-flash-lite` | ワークフローは現在 `gemini-3.8-flash` を設定（`SEC-AE-01` で是正追跡中）。 |
| `CROSS_REPO_TOKEN` | `cloud_gemini_7lang_worker.py` | 条件付 | 空 | `actions/create-github-app-token` が発行する短命 GitHub App トークン。 |
| `METARANG_BUNDLE_OUT` | `cloud_gemini_7lang_worker.py` | 任意 | `$RUNNER_TEMP/metarang-forensic-stage` | 段階的フォレンジック資料および7言語バンドルの出力先。 |
| `GOVERNANCE_APP_ID` | `cloud-gemini-7lang-readme-sync.yml` | CI機密 | なし | 組織スコープトークン発行用の数値 GitHub App ID。 |
| `GOVERNANCE_APP_PRIVATE_KEY` | `cloud-gemini-7lang-readme-sync.yml` | CI機密 | なし | GitHub Actions Secrets のみに保管される PEM 秘密鍵。 |

---

## 7. ci-actions@v2 4段階ゼロオーバーライド品質ゲートと現行フォレンジック監査所見

すべてのプルリクエストは `.github/workflows/metarang-core.yml` の **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** を通過します：

1. **`governance`**: Conventional Commits、`git commit -s` DCO 署名、`task-hub` `Task-UID`、`Citizen-ID`、および Issue クローズリンクを強制。
2. **`auto-ci` および `domain-pr-gates`**: 単体テスト、LF 改行コード強制、構造スキーマ検証を実行。
3. **`security-gate`**: Gitleaks・Semgrep SAST・Trivy・40桁 Commit SHA 固定・明示的シークレット渡し（`secrets: inherit` 禁止）を適用し、コード内スキャナ抑止注釈を全面禁止。
4. **`ai-spec-gate`**（`needs: [governance, security-gate]`）: 逐次キュー実行される Gemini 仕様整合性ゲート。

### 7.1 現行フォレンジック監査所見 (`AUDIT-v2026.12.19-R3`)

| 所見ID | 重要度 | 該当箇所 | 検証済み所見と追跡タスク |
| :--- | :---: | :--- | :--- |
| **`SEC-AE-01`** | **HIGH** | `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74` | バージョン未固定の `npm install -g @google/gemini-cli`、checkout/setup-python 40桁SHA不整合、非標準 `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'`、無条件 `--force` プッシュ（`MR-AE-02-CLOUD-WORKFLOW-PIN`, P0）。 |
| **`SEC-AE-02`** | **MEDIUM** | `engine/__pycache__/*.pyc`, `tests/__pycache__/*.pyc` | `.gitignore` 欠如により Python 3.14 コンパイル済み `.pyc` バイナリ9件が `origin/main` に混入（`MR-AE-01-GITIGNORE-PYC`, P0）。 |
| **`SEC-AE-03`** | **MEDIUM** | `engine/operational_flow_probes.py:37-49` | `_http_json()` の未認証HTTPプローブが厳格なスキーマ検証や `X-Audit-Key` ヘッダなしで広範な `Exception` を握り潰し（`MR-AE-05-PROBE-AUTH`, P2）。 |
| **`SEC-AE-04`** | **MEDIUM** | `engine/cloud_gemini_7lang_worker.py:384-396` | 共有環境で `CROSS_REPO_TOKEN` を保持したまま `subprocess.run` で `gh auth setup-git` と外部 `gemini` CLI を実行し、`SAFE_SLUG_RE` 以外の厳密な出力/パス制限が不足。 |
| **`SEC-AE-05`** | **LOW** | `engine/badge_generator.py:29` | `audits/latest-audit-report.json` の `87%` を読まず `badges/audit-engine.svg` に `95%` をハードコード（`MR-AE-03-REGISTRY-PARITY`, P1）。 |

`EP-ORG-AUDIT-00` での追加課題：**`PERF-AE-01`**（4〜5件超の大型リポジトリで8パス逐次ループが45分制限に達する懸念）、**`DEBT-AE-01`**（`registry/repos-40.json` 40番目キー不一致および `security-http3-api` の `ci_profile` 誤記）、**`TEST-AE-01`**（準備度 `96%+` を目指す `MR-AE-04-TEST-COVERAGE-90`）。

---

## 8. `task-hub` Issue-First ワークフロー・XP付与・ガバナンスボールト相互参照

1. **Issue-First 登録:** 検証済み **タイムトンネル統合認証 (Time-Tunnel SSO)** の `Citizen-ID` に紐づく承認済み `Task-UID` を [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) で取得します。
2. **署名済みコミットと7言語同期:** `main` からブランチを作成し、`git commit -s` で DCO 署名、LF 改行維持、全7言語 `README` 同期および `docs/tasks/<TASK-UID>/README.md` 更新を行います。
3. **ゼロオーバーライド統合とXP精算:** **ci-actions@v2 4段階ゼロオーバーライド品質ゲート** を通過し PR がマージされると、`FLOW_03_pr_merge_xp_settlement` が検証済みポイントを **XP貢献台帳および国際エンジニア実績** に記録します。

| ガバナンスボールト／連携リポジトリ | 同期成果物／インターフェース |
| :--- | :--- |
| [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) | `catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`, `audits/*.json`, `badges/*.svg` |
| [`WORLD-OF-METARANG/code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) | `snapshots/repos/audit-engine.symbols.json`（71シンボル・8影響半径エッジ） |
| [`WORLD-OF-METARANG/repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) | `topology/agents-guides/audit-engine.GEMINI.md`, `metarang.dna.json`, `schemas/edges.schema.json` |
| [`WORLD-OF-METARANG/executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) | 憲章アーキテクチャ規約および全アクティブ・リポジトリ（41）統治基準 |
| [`WORLD-OF-METARANG/metarang-media`](https://github.com/WORLD-OF-METARANG/metarang-media) | EN/FA バイリンガル公開キューおよび GEO 技術資料 |
| [`WORLD-OF-METARANG/ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) | 再利用可能 `@v2` 品質ゲートおよび40桁 Action SHA レジストリ |
| [`WORLD-OF-METARANG/github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) | 3ボットフェイルオーバールーター、`/audit/bale-receipts`、Bale群 `6129972728` |
| [`WORLD-OF-METARANG/i18n-engine`](https://github.com/WORLD-OF-METARANG/i18n-engine) | `registry/locales.json`（`en, fa, ar, ru, zh, tr, ja`） |

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `audit-engine` · `core` / `devsecops-automation` (`ci_profile: python`) — 10-layer polyrepo forensic auditor, k6 stage perf suite & AE-MOD anti-hardcode | موتور بازرسی ۱۰لایه، آزمون عملکرد k6 و ممیزی ماژولاریت متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** なし（独立ノード）
- **下流コンシューマー（`LOCKSTEP` ピア）:** [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation)
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-AI-03`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/ten_layer_auditor.py#L72-L185) (audit_repo_10_layers) · [`ALG-AI-04`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/governance_metrics.py#L88-L258) (compute_seven_governance_metrics) · [`ALG-AI-05`](https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/engine/dossier_url_index.py#L36-L76) (build_dossier_url_index) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
