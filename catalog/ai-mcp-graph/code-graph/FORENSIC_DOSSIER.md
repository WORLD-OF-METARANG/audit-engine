# WORLD-OF-METARANG / `code-graph` (`REPO-009`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage3-ai-mcp` · **Science Branch:** `ai-mcp-graph`  
> **Baseline Commit SHA (`origin/main`):** `819c3c1ae5a56a0af420f0f1dc61c61dd6a4d7c5`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/code-graph` (`REPO-009`, `AGPL-3.0-only`) is the polyrepo AST symbol indexer, cross-repository blast-radius engine, and Cloudflare D1/FTS5 edge RPC gateway (`CodeGraphRPC`) for the **WORLD-OF-METARANG** ecosystem. It combines a zero-dependency Go 1.23 concurrent AST/regex scanner, cross-repo linker, ephemeral PR overlay engine, and `task-hub` topology exporter (`indexer/`) with a TypeScript Cloudflare Worker (`gateway/`, `metarang-code-graph`) exposing 7 RPC methods over D1 SQLite recursive CTEs, FTS5 BM25 search, context-window governance, and `BaleRouterRPC` critical alerts across `1,702` source/workflow LOC.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-009` (alias `REPO-009`) · `WORLD-OF-METARANG/code-graph` | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ai-mcp-graph` (`stage3-ai-mcp`) | Stage-3 Governance Scope |
| **Execution / Deployment Plane** | `Edge-Worker` · `cloudflare-edge-worker` | Direct source & deployment manifest audit |
| **Criticality Tier & Readiness** | `Tier-1-Mission-Critical` · **`81%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `819c3c1ae5a56a0af420f0f1dc61c61dd6a4d7c5` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `package.json`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `45` tracked files · `0` committed `.pyc` · `1702` source/workflow LOC (`1947` total code LOC) | Deterministic Git tree + AST scan |
| **Symbols & Tests** | `51` indexed AST/workflow symbols · `6` test file(s) (`7` test cases, `245` LOC) | `code-graph/snapshots/repos/code-graph.symbols.json` |
| **Atomic-Lock Peers** | `ai-mcp-server`, `task-hub`, `repo-topology`, `ci-actions`, `github-bale-router`, `audit-engine` | Cross-repo RPC, config & workflow inspection |

### 2. Module-by-Module Source Anatomy & Exported Symbols

| Module Path | Kind | LOC | Key Exported / Top-Level Symbols |
| :--- | :--- | :---: | :--- |
| `.github/workflows/deploy-worker.yml` | `workflow` | `33` | `Deploy Cloudflare Worker & D1 Migrations` |
| `.github/workflows/incremental-index.yml` | `workflow` | `58` | `Incremental Code-Graph Indexer` |
| `.github/workflows/metarang-core.yml` | `workflow` | `58` | `MetaRang Unified Governance & CI` |
| `.github/workflows/nightly-self-heal.yml` | `workflow` | `27` | `Nightly Self-Healing Graph Sync` |
| `.github/workflows/pr-blast-radius-gate.yml` | `workflow` | `59` | `Code-Graph CI & Ephemeral PR Blast-Radius Gate` |
| `gateway/src/graph/contextGovernor.ts` | `typescript` | `41` | `ContextLimits`, `enforceContextLimits`, `SlicedSymbol`, `sliceSymbolRow` |
| `gateway/src/graph/d1Queries.ts` | `typescript` | `257` | `getBlastRadius`, `traceCallChain`, `findSymbolReferences`, `searchSymbolsFTS5`, `getRepoTopologyImpact`, `exportArchitectureGraph` |
| `gateway/src/index.ts` | `typescript` | `124` | `CodeGraphRPC`, `CodeGraphRPC.exportArchitectureGraph`, `CodeGraphRPC.exportTaskHubArchitectureGraph`, `CodeGraphRPC.invalidateRepoCache`, `CodeGraphRPC.fetch` |
| `gateway/src/middleware/rateLimiter.ts` | `typescript` | `25` | `checkRateLimit` |
| `gateway/src/middleware/telemetry.ts` | `typescript` | `33` | `logStructured`, `notifyBaleCritical` |
| `gateway/src/types/env.ts` | `typescript` | `42` | `BaleRouterRPC`, `Env`, `CallerTier`, `ArchitectureGraphV2` |
| `indexer/cmd/codegraph-indexer/main.go` | `go` | `124` | `dnaGuardDoc`, `defaultSeedGraph`, `main` |
| `indexer/internal/exporter/taskhub_graph.go` | `go` | `184` | `topologyRepoEntry`, `topologyReposWrapper`, `topologyEdgeEntry`, `topologyEdgesDoc`, `MapDomainLayerToGraphLayer`, `MapRelationToCycle`, `formatLabel`, `BuildGraphFromTopologyDir` (+1 more) |
| `indexer/internal/linker/pipeline.go` | `go` | `93` | `RunCrossRepoPipeline` |
| `indexer/internal/model/graph.go` | `go` | `51` | `RepoNode`, `RepoEdge`, `ArchitectureGraphV2`, `Symbol`, `Edge` |
| `indexer/internal/overlay/pr_blast_radius.go` | `go` | `129` | `PRImpactReport`, `ComputeEphemeralOverlay` |
| `indexer/internal/scanner/scanner.go` | `go` | `249` | `makeSymbolID`, `ScanRepositoryConcurrent`, `extractFileSymbols`, `parseGoAST` |

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

- **`rpc_entrypoint`:** CodeGraphRPC (WorkerEntrypoint, 7 methods + invalidateRepoCache)
- **`http_endpoints`:** `["ANY /health", "POST /internal/alert-test", "default 403"]`
- **`d1_migrations`:** `["0001_initial_graph.sql (repos, files, symbols, edges, symbols_fts + 3 triggers)", "0002_repo_topology_federation.sql (repo_topology_edges + 4 repos columns)"]`
- **`ai_mcp_server_drift`:** Service name mismatch (metarang-code-graph vs metarang-code-graph-gateway), 3 shifted RPC signatures, and caller.subject/tier mismatch
- **`repo_federation_cap`:** d1Queries.ts:180 hardcodes maxNodes=39 (truncates 40th repo audit-engine REPO-040)
- **`wrangler_placeholders`:** gateway/wrangler.toml:14,20 contain unprovisioned REPLACE_WITH_D1_DATABASE_ID and REPLACE_WITH_KV_NAMESPACE_ID
- **`d1_ingestion_gap`:** No D1 SQL writer exists in indexer/cmd/codegraph-indexer/main.go; incremental-index.yml and nightly-self-heal.yml are no-op stubs

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

A total of **6** verified security, contract, and CI governance findings (**6** Critical/High) were confirmed against `origin/main` (`819c3c1ae5a56a0af420f0f1dc61c61dd6a4d7c5`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-CG-01` | **CRITICAL** | `gateway/src/middleware/rateLimiter.ts:9-24` | Non-atomic KV read-modify-write rate limiter permits concurrent bypass, fails open on `NaN` limits (`NaN >= limit` is `false` and persists `'NaN'`), and triggers self-DoS by exhausting Cloudflare Free Tier 1,000 KV writes/day in <4 minutes at 300 req/min with no `try/catch`. |
| `SEC-CG-02` | **CRITICAL** | `.github/workflows/metarang-core.yml:37,55 & deploy-worker.yml:27` | Syntax defect at `metarang-core.yml:55` (`${ secrets.GEMINI_API_KEY }` missing double braces) passes literal text instead of the secret; `:37` omits `security-gate` from `ai-spec-gate.needs`; `deploy-worker.yml:27` uses invalid step `if: ... && secrets.CLOUDFLARE_API_TOKEN != ''` and omits `permissions:`. |
| `SEC-CG-03` | **HIGH** | `gateway/src/graph/d1Queries.ts:24,27-34,82-89,141,183-192` | FTS5 `MATCH` syntax injection & semantic bug (`:141` preserves `-`, `.`, `AND/OR/NOT/NEAR` so hyphenated repo names like `code-graph` execute as `code NOT graph` and dots throw `SQLITE_ERROR`); unescaped `LIKE` wildcards (`:24`); three recursive CTEs use `UNION ALL` with no cycle guard (exponential $O(d^4)$ explosion). |
| `SEC-CG-04` | **HIGH** | `gateway/src/index.ts:19-101,115-118 & contextGovernor.ts:12-41` | Unauthenticated `POST /internal/alert-test` allows Bale spam via any `Fetcher` binding; unauthenticated/unthrottled `invalidateRepoCache` and `exportArchitectureGraph`; `Number.isNaN(requestedHops)` fails on string inputs producing `hops: NaN`; unsanitized docstrings/signatures enable indirect prompt injection with no aggregate response byte budget. |
| `SEC-CG-05` | **HIGH** | `indexer/internal/scanner/scanner.go:39-58,107-121,189-209` | Go indexer allows symlink arbitrary file read outside repo root, reads entire file before 2 MiB check (and bypasses size cap completely for `.go` files), uses quadratic $O(M\cdot L)$ `strings.Count` line counting, and slices UTF-8 docstrings by byte (`doc[:200]`) corrupting Persian/CJK text. |
| `SEC-CG-06` | **HIGH** | `indexer/ (12 files) & .github/workflows/incremental-index.yml:38-41` | 12 inline gosec suppression annotations (`G304`) across `main.go`, `scanner.go`, `taskhub_graph.go`, and tests violate `ci-actions` Zero-Override policy; `incremental-index.yml:38-41` interpolates unvalidated `TARGET_REPO` into `gh api` path and references non-existent `indexer/go.sum` (`:52`). |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-CG-01` | **HIGH** | `gateway/migrations/0001_initial_graph.sql:64-87` | `symbols_fts` marks `symbol_id UNINDEXED`, so delete/update triggers (`trg_symbols_ad`, `trg_symbols_au`) run full FTS5 table scans on every symbol mutation; missing indexes on `symbols(qualified_name)`, `symbols(file_id)`, and `files(path)`. |
| `PERF-CG-02` | **MEDIUM** | `indexer/internal/overlay/pr_blast_radius.go:74-96 & cmd/codegraph-indexer/main.go:111-113` | `pr-overlay` only scans the single local repo (emitting 0 cross-repo AST edges), linearly scans `baseEdges` per frontier hop with no `maxHops` upper bound, and `incremental-index.yml`/`nightly-self-heal.yml` never persist outputs to D1. |
| `DEBT-CG-01` | **MEDIUM** | `gateway/package.json:13-14 & gateway/tests/` | Unused `@modelcontextprotocol/sdk` and `zod` runtime deps; 0% test coverage on `gateway/src/index.ts`, `rateLimiter.ts`, `telemetry.ts`, `sliceSymbolRow`, 4/6 `d1Queries.ts` functions, and `cmd/codegraph-indexer/main.go`; 39-repo cap truncates `audit-engine` (`REPO-040`). |

#### Mandatory Local Verification Commands
```bash
cd indexer && go test -v -race ./...
cd gateway && npm ci && npm run typecheck && npm test
```

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Task UID | Priority | Initiative | Acceptance Criteria & Scope |
| :--- | :---: | :--- | :--- |
| `MR-CG-01` | **P0** | Align `CodeGraphRPC` Contract & Lock Down `/internal/alert-test` | Unify Worker name (`metarang-code-graph`), RPC method signatures, and `{ subject, tier }` normalization with `zod` validation; authenticate or remove `POST /internal/alert-test`, guard `invalidateRepoCache`, and fix `Number.isFinite` in `contextGovernor.ts`. |
| `MR-CG-02` | **P0** | Replace KV Rate Limiter & Harden FTS5, CTEs & Prompt-Injection Bounds | Migrate per-request KV counter to Cloudflare `[[ratelimits]]` / Durable Object, quote all FTS5 tokens, escape `LIKE` wildcards, add cycle guards to all 3 recursive CTEs, and cap/sanitize `SlicedSymbol` fields. |
| `MR-CG-03` | **P1** | Fix All 5 CI Workflows & Remove 12 Inline `G304` Suppressions | Fix `${{ secrets.GEMINI_API_KEY }}` (`metarang-core.yml:55`), add `security-gate` to `ai-spec-gate.needs`, fix `deploy-worker.yml:27`, validate `TARGET_REPO` in `incremental-index.yml`, quote `$GH_BASE_REF`, and replace all 12 inline `G304` annotations with root-containment validation. |
| `MR-CG-04` | **P1** | Harden Go Scanner, Add External-Content FTS5 & Wire Real D1 Ingestion | Reject symlinks, enforce pre-read `os.Stat` caps for `.go` and all languages, eliminate $O(M\cdot L)$ line counting, use rune-safe UTF-8 slicing, add migration `0003` (external-content FTS5 + indexes), raise 39-repo cap to 40+, and write D1 batch SQL in CI. |
| `MR-CG-05` | **P2** | Real SQLite/Miniflare Gateway & Indexer Test Suite | Cover all 7 `CodeGraphRPC` methods, FTS5 operator/hyphen/dot queries, cyclic CTEs, `sliceSymbolRow`, rate-limit edge cases, and `cmd/codegraph-indexer` CLI modes + symlink/oversize Go scanner tests. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/code-graph`** (`REPO-009` با مجوز `AGPL-3.0-only`) نمایه‌ساز چندمخزنی AST، موتور محاسبه شعاع انفجار (Blast Radius) و دروازه لبه Cloudflare D1/FTS5 (`CodeGraphRPC`) در **متاورس رنگ (متارنگ)** است. این مخزن یک نمایه‌ساز هم‌زمان Go 1.23 بدون وابستگی خارجی (اسکنر، لینکر بین‌مخزنی، همپوشانی موقت PR و خروجی گراف `task-hub`) را با ورکر TypeScript کلودفلر (`gateway/`, `metarang-code-graph`) ترکیب می‌کند که ۷ متد RPC را روی CTEهای بازگشتی D1، جستجوی FTS5، کنترل‌کننده پنجره زمینه و هشدارهای `BaleRouterRPC` در `۱٬۷۰۲` خط کد و ورک‌فلو ارائه می‌دهد.

- **شناسه مخزن و شاخه علمی:** `REPO-009` · `ai-mcp-graph` · سطح بحرانیت `Tier-1-Mission-Critical` · امتیاز آمادگی **`81%`**
- **هش کامیت پایه (`origin/main`):** `819c3c1ae5a56a0af420f0f1dc61c61dd6a4d7c5`
- **ابعاد کدبیس:** `45` فایل ثبت‌شده (`0` فایل `.pyc` کامیت‌شده)، `1702` خط کد منبع و ورک‌فلو (`1947` خط کل کد)، `51` نماد نمایه‌شده و `7` آزمون خودکار در `6` فایل تست.

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

همتایان قفل اتمی این مخزن شامل `ai-mcp-server`, `task-hub`, `repo-topology`, `ci-actions`, `github-bale-router`, `audit-engine` هستند. تمامی قراردادهای RPC، اسکیماهای D1/JSON-LD/LiveKit و فایل‌های ورک‌فلو با اسنپ‌شات `code-graph/snapshots/repos/code-graph.symbols.json` و `technical-analysis.json` (`schema_version: 2.3.0`) تطبیق داده شده‌اند.

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

- **`SEC-CG-01` (CRITICAL) — `gateway/src/middleware/rateLimiter.ts:9-24`:** Non-atomic KV read-modify-write rate limiter permits concurrent bypass, fails open on `NaN` limits (`NaN >= limit` is `false` and persists `'NaN'`), and triggers self-DoS by exhausting Cloudflare Free Tier 1,000 KV writes/day in <4 minutes at 300 req/min with no `try/catch`.
- **`SEC-CG-02` (CRITICAL) — `.github/workflows/metarang-core.yml:37,55 & deploy-worker.yml:27`:** Syntax defect at `metarang-core.yml:55` (`${ secrets.GEMINI_API_KEY }` missing double braces) passes literal text instead of the secret; `:37` omits `security-gate` from `ai-spec-gate.needs`; `deploy-worker.yml:27` uses invalid step `if: ... && secrets.CLOUDFLARE_API_TOKEN != ''` and omits `permissions:`.
- **`SEC-CG-03` (HIGH) — `gateway/src/graph/d1Queries.ts:24,27-34,82-89,141,183-192`:** FTS5 `MATCH` syntax injection & semantic bug (`:141` preserves `-`, `.`, `AND/OR/NOT/NEAR` so hyphenated repo names like `code-graph` execute as `code NOT graph` and dots throw `SQLITE_ERROR`); unescaped `LIKE` wildcards (`:24`); three recursive CTEs use `UNION ALL` with no cycle guard (exponential $O(d^4)$ explosion).
- **`SEC-CG-04` (HIGH) — `gateway/src/index.ts:19-101,115-118 & contextGovernor.ts:12-41`:** Unauthenticated `POST /internal/alert-test` allows Bale spam via any `Fetcher` binding; unauthenticated/unthrottled `invalidateRepoCache` and `exportArchitectureGraph`; `Number.isNaN(requestedHops)` fails on string inputs producing `hops: NaN`; unsanitized docstrings/signatures enable indirect prompt injection with no aggregate response byte budget.
- **`SEC-CG-05` (HIGH) — `indexer/internal/scanner/scanner.go:39-58,107-121,189-209`:** Go indexer allows symlink arbitrary file read outside repo root, reads entire file before 2 MiB check (and bypasses size cap completely for `.go` files), uses quadratic $O(M\cdot L)$ `strings.Count` line counting, and slices UTF-8 docstrings by byte (`doc[:200]`) corrupting Persian/CJK text.
- **`SEC-CG-06` (HIGH) — `indexer/ (12 files) & .github/workflows/incremental-index.yml:38-41`:** 12 inline gosec suppression annotations (`G304`) across `main.go`, `scanner.go`, `taskhub_graph.go`, and tests violate `ci-actions` Zero-Override policy; `incremental-index.yml:38-41` interpolates unvalidated `TARGET_REPO` into `gh api` path and references non-existent `indexer/go.sum` (`:52`).

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

برای دستیابی به مقیاس **بیش از ۱۰۰ میلیون شهروند هم‌زمان** در متاورس رنگ (متارنگ)، رفع گلوگاه‌های ذخیره‌سازی محلی/محدودیت نرخ غیرتوزیع‌شده، تکمیل تست‌های منفی امنیتی و قراردادهای بین‌مخزنی و اصلاح تخطی‌های صف‌بندی متوالی هوش مصنوعی در `ci-actions@v2` الزامی است.

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-CG-01` — Align `CodeGraphRPC` Contract & Lock Down `/internal/alert-test`):** Unify Worker name (`metarang-code-graph`), RPC method signatures, and `{ subject, tier }` normalization with `zod` validation; authenticate or remove `POST /internal/alert-test`, guard `invalidateRepoCache`, and fix `Number.isFinite` in `contextGovernor.ts`.
- **اولویت P0 (`MR-CG-02` — Replace KV Rate Limiter & Harden FTS5, CTEs & Prompt-Injection Bounds):** Migrate per-request KV counter to Cloudflare `[[ratelimits]]` / Durable Object, quote all FTS5 tokens, escape `LIKE` wildcards, add cycle guards to all 3 recursive CTEs, and cap/sanitize `SlicedSymbol` fields.
- **اولویت P1 (`MR-CG-03` — Fix All 5 CI Workflows & Remove 12 Inline `G304` Suppressions):** Fix `${{ secrets.GEMINI_API_KEY }}` (`metarang-core.yml:55`), add `security-gate` to `ai-spec-gate.needs`, fix `deploy-worker.yml:27`, validate `TARGET_REPO` in `incremental-index.yml`, quote `$GH_BASE_REF`, and replace all 12 inline `G304` annotations with root-containment validation.
- **اولویت P1 (`MR-CG-04` — Harden Go Scanner, Add External-Content FTS5 & Wire Real D1 Ingestion):** Reject symlinks, enforce pre-read `os.Stat` caps for `.go` and all languages, eliminate $O(M\cdot L)$ line counting, use rune-safe UTF-8 slicing, add migration `0003` (external-content FTS5 + indexes), raise 39-repo cap to 40+, and write D1 batch SQL in CI.
- **اولویت P2 (`MR-CG-05` — Real SQLite/Miniflare Gateway & Indexer Test Suite):** Cover all 7 `CodeGraphRPC` methods, FTS5 operator/hyphen/dot queries, cyclic CTEs, `sliceSymbolRow`, rate-limit edge cases, and `cmd/codegraph-indexer` CLI modes + symlink/oversize Go scanner tests.

</div>
