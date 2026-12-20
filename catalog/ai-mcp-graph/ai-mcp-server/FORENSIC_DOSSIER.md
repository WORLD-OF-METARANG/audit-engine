# WORLD-OF-METARANG / `ai-mcp-server` (`REPO-038`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage3-ai-mcp` · **Science Branch:** `ai-mcp-graph`  
> **Baseline Commit SHA (`origin/main`):** `bf4e5852bec5d7e04da860f152ba90aa9a71b286`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/ai-mcp-server` (`REPO-038`, `v2.0.0`, `AGPL-3.0-only`) is the zero-dependency Cloudflare Workers dual-plane Streamable HTTP Model Context Protocol (MCP `2025-03-26`) gateway serving public AI assistants (`/mcp`, 5 public tools, 3 resources, 2 prompts) and authenticated Gemini CLI engineering agents (`/mcp/dev`, 10 engineering tools). It orchestrates cross-repo blast-radius and symbol queries over `CodeGraphRPC`, inspects `shared-contracts` ABIs/OpenAPI/i18n manifests and `task-hub` ledgers via GitHub raw endpoints, and layers L1 isolate memory, L2 Cloudflare Cache API, and L3 KV edge caching across `1,338` source/workflow LOC.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-038` (alias `REPO-038`) · `WORLD-OF-METARANG/ai-mcp-server` | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ai-mcp-graph` (`stage3-ai-mcp`) | Stage-3 Governance Scope |
| **Execution / Deployment Plane** | `Edge-Worker` · `cloudflare-edge-worker` | Direct source & deployment manifest audit |
| **Criticality Tier & Readiness** | `Tier-1-Mission-Critical` · **`93%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `bf4e5852bec5d7e04da860f152ba90aa9a71b286` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `package.json`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `31` tracked files · `0` committed `.pyc` · `1338` source/workflow LOC (`1581` total code LOC) | Deterministic Git tree + AST scan |
| **Symbols & Tests** | `31` indexed AST/workflow symbols · `1` test file(s) (`4` test cases, `243` LOC) | `code-graph/snapshots/repos/ai-mcp-server.symbols.json` |
| **Atomic-Lock Peers** | `code-graph`, `shared-contracts`, `task-hub`, `repo-topology`, `github-bale-router`, `core-microservices`, `sso-core` | Cross-repo RPC, config & workflow inspection |

### 2. Module-by-Module Source Anatomy & Exported Symbols

| Module Path | Kind | LOC | Key Exported / Top-Level Symbols |
| :--- | :--- | :---: | :--- |
| `.github/workflows/deploy-edge-worker.yml` | `workflow` | `32` | `Deploy Cloudflare Edge Dual-MCP Gateway` |
| `.github/workflows/metarang-core.yml` | `workflow` | `60` | `MetaRang Unified Governance & CI` |
| `scripts/copy-data.mjs` | `javascript` | `7` | — |
| `src/core/config.ts` | `typescript` | `31` | `ResolvedGatewayConfig`, `resolveConfig` |
| `src/core/server.ts` | `typescript` | `226` | `jsonResponse`, `dispatchJsonRpc`, `handleEdgeRequest` |
| `src/edge/cache.ts` | `typescript` | `74` | `sha256Hex`, `withEdgeCache` |
| `src/index.ts` | `typescript` | `11` | — |
| `src/middleware/auth.ts` | `typescript` | `63` | `CallerContext`, `verifyEdgeCaller` |
| `src/middleware/rateLimit.ts` | `typescript` | `39` | `RateLimitVerdict`, `evaluateEdgeRateLimit` |
| `src/prompts/index.ts` | `typescript` | `45` | `McpPromptDescriptor`, `PUBLIC_PROMPTS`, `getMcpPrompt` |
| `src/resources/index.ts` | `typescript` | `93` | `McpResourceDescriptor`, `PUBLIC_RESOURCES`, `readMcpResource` |
| `src/tools/index.ts` | `typescript` | `562` | `McpToolDescriptor`, `PUBLIC_MCP_TOOLS`, `DEV_MCP_TOOLS`, `wrapTextResult`, `fetchGitHubJson`, `executePublicTool`, `executeDevTool` |
| `src/types/env.ts` | `typescript` | `78` | `CodeGraphRPC`, `BaleRouterRPC`, `Env`, `JsonRpcRequest`, `JsonRpcResponse` |

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

- **`mcp_protocol_version`:** 2025-03-26
- **`http_endpoints`:** `["OPTIONS *", "GET /", "GET /health", "GET /mcp", "POST /mcp", "GET /mcp/dev", "POST /mcp/dev"]`
- **`public_tools_count`:** 5
- **`dev_tools_count`:** 10
- **`resources_count`:** 3
- **`prompts_count`:** 2
- **`code_graph_binding_mismatch`:** wrangler.toml:22 targets service 'metarang-code-graph-gateway' while code-graph/gateway/wrangler.toml:1 deploys 'metarang-code-graph'
- **`code_graph_signature_mismatches`:** `["traceCallChain: sends 5 args (repo, symbol, direction, maxHops, rpcCaller) vs code-graph 3 args (symbol, depth?, caller?)", "findSymbolReferences: sends 3 args (symbol, limit, rpcCaller) vs code-graph 2 args (symbol, caller?)", "searchSymbols: sends 4 args (query, repo, limit, rpcCaller) vs code-graph 3 args (query, repo?, caller?)", "caller shape: sends { sub, tier: 'internal_agent' } vs code-graph expecting { subject, tier: 'internal' }"]`
- **`tokenomics_drift`:** src/data/tokenomics.json reports PSC=20M (actual token-psc=200M, 10x drift), PSD=2B (actual token-psd=200K, 10,000x drift), and legacy github.com/iranpsc URL
- **`bale_router_binding_status`:** Declared in wrangler.toml:26-29 (metarang-github-bale-router/BaleRouterRPC) but unused in src/
- **`dna_metadata_drift`:** metarang.dna.json declares MIT license (actual AGPL-3.0-only), has_agents_md=false (AGENTS.md exists), and omits code-graph/task-hub/shared-contracts from atomic_lock_peers

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

A total of **6** verified security, contract, and CI governance findings (**6** Critical/High) were confirmed against `origin/main` (`bf4e5852bec5d7e04da860f152ba90aa9a71b286`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-MCP-01` | **CRITICAL** | `src/middleware/auth.ts:19-51` | Fail-open `/mcp/dev` authentication: when `MCP_DEV_TOKEN` is unset or empty, `verifyEdgeCaller()` returns `authorized: true` and promotes any arbitrary `Authorization: Bearer <any>` header to `authenticated: true, tier: 'internal_agent'`. |
| `SEC-MCP-02` | **CRITICAL** | `src/middleware/auth.ts:10-63, wrangler.toml:9` | Zero Time-Tunnel SSO / OAuth 2.1 / JWKS verification: `TIME_TUNNEL_ISSUER` (`https://accounts.irpsc.com`) is never validated against JWKS or JWT claims (`iss`, `aud`, `exp`, `nbf`); bearer comparison (`bearer !== env.MCP_DEV_TOKEN` at `:21`) is non-constant-time and `X-MetaRang-Citizen-ID` is blindly trusted as `caller.sub`. |
| `SEC-MCP-03` | **CRITICAL** | `wrangler.toml:22, src/tools/index.ts:336-388,545-556` | Broken `CodeGraphRPC` cross-repo contract: wrong service binding name (`metarang-code-graph-gateway` vs `metarang-code-graph`), shifted positional arguments on 3/5 RPC methods (`traceCallChain`, `findSymbolReferences`, `searchSymbols`), and `{ sub, tier: 'internal_agent' }` vs `{ subject, tier: 'internal' }` mismatch collapsing all dev callers into a single `30/min` public KV bucket. |
| `SEC-MCP-04` | **HIGH** | `src/core/server.ts:37-43,80-95,163-170,206-216` | Unhandled 500 Worker crash on non-object JSON-RPC payloads (`rpc.id` / `rpc.method.startsWith` outside `try`); unbounded JSON-RPC batch `Promise.all` bypasses per-HTTP-request rate limiting; `GET /mcp/dev` bypasses auth/rate-limit; unknown public tools fall through to `executeDevTool()` leaking dev errors; wildcard CORS applies to `/mcp/dev`. |
| `SEC-MCP-05` | **HIGH** | `src/tools/index.ts:221-234,236-562` | Zero runtime validation of MCP tool `inputSchema` (`max_hops`, `limit`, enums, `repo`, `contract_name`, `locale`); `fetchGitHubJson` lacks `AbortSignal.timeout`, response byte cap, and `redirect: 'error'` while sending `GITHUB_READ_TOKEN`; `dev_analyze_task_spec` interpolates untrusted `task_uid`/`issue_body` into `requiredDocArtifact` (`:490`) with prompt/path-injection risk. |
| `SEC-MCP-06` | **HIGH** | `.github/workflows/metarang-core.yml:16-20,37 & deploy-edge-worker.yml:29` | `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions` sequential AI queueing guardrail), top-level workflow permissions grant broad write scopes to all jobs, and `deploy-edge-worker.yml:29` runs floating `npx wrangler@4 deploy` with no concurrency lock and silent exit-0 on missing `CLOUDFLARE_API_TOKEN`. |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-MCP-01` | **HIGH** | `src/middleware/rateLimit.ts:1-39` | Isolate-local unbounded `windowCounters` `Map` leaks memory under high IP cardinality, does not share state across Cloudflare PoPs, and trusts spoofable `X-Forwarded-For` fallback. |
| `PERF-MCP-02` | **MEDIUM** | `src/edge/cache.ts:38-74, src/index.ts:8, wrangler.toml` | `MCP_EDGE_CACHE` KV namespace is omitted from `wrangler.toml`; Cache API/KV `put()` calls are synchronously `await`ed instead of `ctx.waitUntil(...)` (`_ctx` ignored), lacking `try/catch` and hashing unbounded user queries into KV keys. |
| `DEBT-MCP-01` | **HIGH** | `src/data/tokenomics.json:6-22, src/tools/index.ts:269-326` | 10x PSC and 10,000x PSD supply discrepancies vs on-chain contracts (`token-psc`, `token-psd`), legacy `iranpsc` URL, 4 stubbed tools (`search_metarang_docs`, `query_spatial_map`, `browse_3d_assets_catalog`, `dev_get_dao_public_decisions`), and only 4 tests leaving 10/15 tools untested. |

#### Mandatory Local Verification Commands
```bash
npm ci
npm run typecheck
npm run build
npm test
```

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Task UID | Priority | Initiative | Acceptance Criteria & Scope |
| :--- | :---: | :--- | :--- |
| `MR-MCP-01` | **P0** | Fail-Closed `/mcp/dev` Auth, Time-Tunnel JWKS & Plane Isolation | Fail closed on absent `MCP_DEV_TOKEN`, implement `RS256/ES256` Time-Tunnel JWKS verification + constant-time token check, authenticate `GET /mcp/dev`, restrict `/mcp/dev` CORS origins, remove unknown-tool fallthrough to `executeDevTool`, and scope dev resources/prompts to `/mcp/dev`. |
| `MR-MCP-02` | **P0** | Repair `CodeGraphRPC` Service Binding & Positional Signatures | Update `wrangler.toml:22` to `metarang-code-graph`, align `traceCallChain`/`findSymbolReferences`/`searchSymbols` arity and `{ subject, tier: 'internal' }` caller envelope, and add strict RPC contract tests. |
| `MR-MCP-03` | **P1** | JSON-RPC Crash Guard, Batch/Schema Validation & Distributed Rate Limiter | Return `-32600` on malformed/null JSON-RPC payloads, cap batch size and body bytes, replace isolate `Map` with Cloudflare Rate Limiting/Durable Objects, validate all tool arguments with regex/bounds, harden `fetchGitHubJson` timeouts/redirects, and sanitize `dev_analyze_task_spec`. |
| `MR-MCP-04` | **P1** | Wire Non-Blocking Edge Cache (`waitUntil`) & Reconcile On-Chain Tokenomics | Provision `MCP_EDGE_CACHE` KV + custom route `mcp.metarang.com`, pass `ctx.waitUntil` with safe `try/catch` to `withEdgeCache`, reconcile `tokenomics.json` against `token-psc`/`token-psd`, and wire stubbed tools to live endpoints. |
| `MR-MCP-05` | **P2** | Fix CI Sequential AI Gate, Pin Wrangler & Expand Test Suite to >=90% | Set `ai-spec-gate.needs: [governance, security-gate]`, scope job permissions, pin `wrangler` in `devDependencies` with deploy concurrency, sync `metarang.dna.json` (`AGPL-3.0-only`, 40 repos, peers), and test all 15 tools + negative security paths. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/ai-mcp-server`** (`REPO-038`، نسخه `2.0.0` با مجوز `AGPL-3.0-only`) دروازه دوصفحه‌ای Streamable HTTP مبتنی بر Cloudflare Workers برای پروتکل MCP (`2025-03-26`) در **متاورس رنگ (متارنگ)** است که صفحه عمومی `/mcp` (۵ ابزار عمومی، ۳ منبع، ۲ پرامپت) و صفحه مهندسی `/mcp/dev` (۱۰ ابزار ویژه Gemini CLI) را ارائه می‌دهد. این سرویس از طریق `CodeGraphRPC` تحلیل شعاع انفجار و گراف نمادها را فراخوانی می‌کند، قراردادهای `shared-contracts` و دفترکل `task-hub` را بررسی می‌نماید و از کش سه‌لایه لبه (حافظه ایزوله + Cache API + KV) در `۱٬۳۳۸` خط کد منبع و ورک‌فلو بهره می‌برد.

- **شناسه مخزن و شاخه علمی:** `REPO-038` · `ai-mcp-graph` · سطح بحرانیت `Tier-1-Mission-Critical` · امتیاز آمادگی **`93%`**
- **هش کامیت پایه (`origin/main`):** `bf4e5852bec5d7e04da860f152ba90aa9a71b286`
- **ابعاد کدبیس:** `31` فایل ثبت‌شده (`0` فایل `.pyc` کامیت‌شده)، `1338` خط کد منبع و ورک‌فلو (`1581` خط کل کد)، `31` نماد نمایه‌شده و `4` آزمون خودکار در `1` فایل تست.

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

همتایان قفل اتمی این مخزن شامل `code-graph`, `shared-contracts`, `task-hub`, `repo-topology`, `github-bale-router`, `core-microservices`, `sso-core` هستند. تمامی قراردادهای RPC، اسکیماهای D1/JSON-LD/LiveKit و فایل‌های ورک‌فلو با اسنپ‌شات `code-graph/snapshots/repos/ai-mcp-server.symbols.json` و `technical-analysis.json` (`schema_version: 2.3.0`) تطبیق داده شده‌اند.

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

- **`SEC-MCP-01` (CRITICAL) — `src/middleware/auth.ts:19-51`:** Fail-open `/mcp/dev` authentication: when `MCP_DEV_TOKEN` is unset or empty, `verifyEdgeCaller()` returns `authorized: true` and promotes any arbitrary `Authorization: Bearer <any>` header to `authenticated: true, tier: 'internal_agent'`.
- **`SEC-MCP-02` (CRITICAL) — `src/middleware/auth.ts:10-63, wrangler.toml:9`:** Zero Time-Tunnel SSO / OAuth 2.1 / JWKS verification: `TIME_TUNNEL_ISSUER` (`https://accounts.irpsc.com`) is never validated against JWKS or JWT claims (`iss`, `aud`, `exp`, `nbf`); bearer comparison (`bearer !== env.MCP_DEV_TOKEN` at `:21`) is non-constant-time and `X-MetaRang-Citizen-ID` is blindly trusted as `caller.sub`.
- **`SEC-MCP-03` (CRITICAL) — `wrangler.toml:22, src/tools/index.ts:336-388,545-556`:** Broken `CodeGraphRPC` cross-repo contract: wrong service binding name (`metarang-code-graph-gateway` vs `metarang-code-graph`), shifted positional arguments on 3/5 RPC methods (`traceCallChain`, `findSymbolReferences`, `searchSymbols`), and `{ sub, tier: 'internal_agent' }` vs `{ subject, tier: 'internal' }` mismatch collapsing all dev callers into a single `30/min` public KV bucket.
- **`SEC-MCP-04` (HIGH) — `src/core/server.ts:37-43,80-95,163-170,206-216`:** Unhandled 500 Worker crash on non-object JSON-RPC payloads (`rpc.id` / `rpc.method.startsWith` outside `try`); unbounded JSON-RPC batch `Promise.all` bypasses per-HTTP-request rate limiting; `GET /mcp/dev` bypasses auth/rate-limit; unknown public tools fall through to `executeDevTool()` leaking dev errors; wildcard CORS applies to `/mcp/dev`.
- **`SEC-MCP-05` (HIGH) — `src/tools/index.ts:221-234,236-562`:** Zero runtime validation of MCP tool `inputSchema` (`max_hops`, `limit`, enums, `repo`, `contract_name`, `locale`); `fetchGitHubJson` lacks `AbortSignal.timeout`, response byte cap, and `redirect: 'error'` while sending `GITHUB_READ_TOKEN`; `dev_analyze_task_spec` interpolates untrusted `task_uid`/`issue_body` into `requiredDocArtifact` (`:490`) with prompt/path-injection risk.
- **`SEC-MCP-06` (HIGH) — `.github/workflows/metarang-core.yml:16-20,37 & deploy-edge-worker.yml:29`:** `ai-spec-gate` declares `needs: [governance]` omitting `security-gate` (violating `ci-actions` sequential AI queueing guardrail), top-level workflow permissions grant broad write scopes to all jobs, and `deploy-edge-worker.yml:29` runs floating `npx wrangler@4 deploy` with no concurrency lock and silent exit-0 on missing `CLOUDFLARE_API_TOKEN`.

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

برای دستیابی به مقیاس **بیش از ۱۰۰ میلیون شهروند هم‌زمان** در متاورس رنگ (متارنگ)، رفع گلوگاه‌های ذخیره‌سازی محلی/محدودیت نرخ غیرتوزیع‌شده، تکمیل تست‌های منفی امنیتی و قراردادهای بین‌مخزنی و اصلاح تخطی‌های صف‌بندی متوالی هوش مصنوعی در `ci-actions@v2` الزامی است.

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-MCP-01` — Fail-Closed `/mcp/dev` Auth, Time-Tunnel JWKS & Plane Isolation):** Fail closed on absent `MCP_DEV_TOKEN`, implement `RS256/ES256` Time-Tunnel JWKS verification + constant-time token check, authenticate `GET /mcp/dev`, restrict `/mcp/dev` CORS origins, remove unknown-tool fallthrough to `executeDevTool`, and scope dev resources/prompts to `/mcp/dev`.
- **اولویت P0 (`MR-MCP-02` — Repair `CodeGraphRPC` Service Binding & Positional Signatures):** Update `wrangler.toml:22` to `metarang-code-graph`, align `traceCallChain`/`findSymbolReferences`/`searchSymbols` arity and `{ subject, tier: 'internal' }` caller envelope, and add strict RPC contract tests.
- **اولویت P1 (`MR-MCP-03` — JSON-RPC Crash Guard, Batch/Schema Validation & Distributed Rate Limiter):** Return `-32600` on malformed/null JSON-RPC payloads, cap batch size and body bytes, replace isolate `Map` with Cloudflare Rate Limiting/Durable Objects, validate all tool arguments with regex/bounds, harden `fetchGitHubJson` timeouts/redirects, and sanitize `dev_analyze_task_spec`.
- **اولویت P1 (`MR-MCP-04` — Wire Non-Blocking Edge Cache (`waitUntil`) & Reconcile On-Chain Tokenomics):** Provision `MCP_EDGE_CACHE` KV + custom route `mcp.metarang.com`, pass `ctx.waitUntil` with safe `try/catch` to `withEdgeCache`, reconcile `tokenomics.json` against `token-psc`/`token-psd`, and wire stubbed tools to live endpoints.
- **اولویت P2 (`MR-MCP-05` — Fix CI Sequential AI Gate, Pin Wrangler & Expand Test Suite to >=90%):** Set `ai-spec-gate.needs: [governance, security-gate]`, scope job permissions, pin `wrangler` in `devDependencies` with deploy concurrency, sync `metarang.dna.json` (`AGPL-3.0-only`, 40 repos, peers), and test all 15 tools + negative security paths.

</div>
