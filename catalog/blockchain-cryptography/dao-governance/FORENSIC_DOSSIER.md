# WORLD-OF-METARANG / `dao-governance` (`REPO-037`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8b-web3` (`40/40 COMPLETE` · `MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `6030b4f82649c7750b546b26472b195223c7fbce` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + `differential-review` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/dao-governance` (`REPO-037`, `metaverse-rang-public-decision-dao`, `AGPL-3.0-only (root LICENSE)`) — Off-chain edge consensus, 13-tier **Had-e-Tasar** (Impact Limit) engine, and automated GitHub delegation bridge for **World of MetaRang** (`REPO-037`, `Metaverse-Rang-Public-Decision-DAO`). Implemented entirely as a single Cloudflare Worker + SQLite Durable Object (`workers/index.ts`, `704` LOC, `ImpactEngineDO`) with Workers AI (`@cf/meta/llama-3.1-8b-instruct`) semantic tier checks and zero on-chain Solidity Governor/Timelock/ERC20Votes contracts on disk. Forensic audit uncovered **1 CRITICAL & 2 HIGH defects**: (1) `SEC-DAO-01` (**CRITICAL**) — `Env.METARANG_SSO_SECRET` is declared at line 15 and never read anywhere; `/public-decision/register` and `/public-decision/vote` trust unauthenticated JSON body fields (`ssoConnected`, `citizenId`, `walletAddress`, `creatorLevel`, `voterLevel`), letting any anonymous caller forge infinite Tier-13 Legislator (`16,369`-unit) votes or crash the DO (`500`) with out-of-range levels; (2) `SEC-DAO-02` (**HIGH**) — unconditional overwrite of existing `decision:${decisionId}`, client-supplied `ipHash` bypassing Sybil detection, permanent creator deadlock on `FLAGGED_COLLUSION`, `> 0` margin instead of `>= 1`, and dead `iranpsc` `repository_dispatch` target (`decision-lifecycle-automation.yml` deleted in `b0c713c`); (3) `SEC-DAO-03` (**HIGH**) — prompt-injectable fail-open AI guardrail and 3-way governance split vs `contracts-citizen-levels/HadETasarEngine.sol` (`16,896` vs `16,369`) & `token-psd/PSD.sol` (`SimpleDAO`).

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-037` · `WORLD-OF-METARANG/dao-governance` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`cloudflare-edge-worker`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`76%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `6030b4f82649c7750b546b26472b195223c7fbce` |
| **Footprint** | `9` tracked files · `4` non-test code modules · `902` code LOC · `0` test files (`0` cases, `0` LOC) · `14` indexed symbols |
| **Web3 & ABI Posture** | **`CRITICAL_AUTH_BYPASS_OFFCHAIN_ONLY_NO_ONCHAIN_GOVERNOR`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `contracts-citizen-levels, token-psc, token-psd, sso-core, github-bale-router, ci-actions` |
| **Bale Working Group** | `repo:dao-governance` (`team_chat_id: 4861315173`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `workers/index.ts`
- `wrangler.toml`
- `package.json`
- `docs/DELEGATION_CHARTER.md`
- `.github/DISCUSSION_TEMPLATE/public-decisions.yml`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `14`-symbol snapshot archived in `code-graph/snapshots/repos/dao-governance.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `Env` | `interface` | `workers/index.ts:9` |
| `RoleTierConfig` | `interface` | `workers/index.ts:23` |
| `GOVERNANCE_TIERS` | `constant` | `workers/index.ts:33` |
| `CitizenState` | `interface` | `workers/index.ts:52` |
| `VoteRecord` | `interface` | `workers/index.ts:68` |
| `DecisionState` | `interface` | `workers/index.ts:79` |
| `synchronizeCitizenRecharge` | `function` | `workers/index.ts:110` |
| `computeProgressiveVoteImpact` | `function` | `workers/index.ts:162` |
| `evaluateCollusionRiskScore` | `function` | `workers/index.ts:186` |
| `ImpactEngineDO` | `class` | `workers/index.ts:226` |
| `ImpactEngineDO.fetch` | `method` | `workers/index.ts:235` |
| `ImpactEngineDO.alarm` | `method` | `workers/index.ts:534` |
| `default.fetch` | `handler` | `workers/index.ts:632` |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |

### 3. Layer-3 Cross-Repository Protocol, Governance Math & 3-Way ABI Verification

- **`had_e_tasar_vs_contracts_citizen_levels`:** DIVERGENT: `dao-governance/workers/index.ts` implements an off-chain JS floating-point Had-e-Tasar v2.0 engine (`GOVERNANCE_TIERS[13].intrinsicCapacity = 16369`, `burnRatio = 1 - 0.85^deltaL`, `decayDivisor = 2^floor(deltaL/2)`, 24h..336h windows, 100% creator stake), whereas `contracts-citizen-levels/HadETasarEngine.sol` implements an on-chain Solidity v2.4 kernel (`_tierMaxCapacity[13] = 16_896 * 1e6`, linear `Math.mulDiv`, no burn/decay, `MIN_TIMELOCK_DELAY = 1h`, zero creator stake).
- **`governance_vs_token_psd_simple_dao_and_token_psc`:** FRAGMENTED / NO ON-CHAIN EXECUTION: `dao-governance` contains 0 Solidity contracts, 0 OpenZeppelin `Governor`/`TimelockController`, and 0 `ERC20Votes`/block-snapshot protections; it relies on `repository_dispatch` (which has no active workflow listener after `b0c713c`). Meanwhile, `token-psd/PSD.sol:145-216` ships an independent `SimpleDAO` (centralized `onlyOwner` 1-address-1-vote with `token.balanceOf(msg.sender) > 0` — vulnerable to flash-transfer Sybil splitting), and `token-psc` references an external `TimelockController` that does not exist in `dao-governance`.
- **`sso_core_and_bale_router_integration`:** UNWIRED: `Env.METARANG_SSO_SECRET` is never verified against `sso-core` RS256 JWTs (`/.well-known/jwks.json` pending `MR-SSO-04`), `TELEGRAM_BOT_TOKEN`/`BALE_BOT_TOKEN` are declared unused, and `wrangler.toml:21-22` still targets legacy `iranpsc/Metaverse-Rang-Public-Decision-DAO` instead of `WORLD-OF-METARANG/dao-governance`.
- **`web3_security_and_abi_assessment` (`CRITICAL_AUTH_BYPASS_OFFCHAIN_ONLY_NO_ONCHAIN_GOVERNOR`):** CRITICAL complete authentication bypass (`Env.METARANG_SSO_SECRET` is declared and never verified; self-asserted `ssoConnected`, `citizenId`, `voterLevel: 13` allows anonymous unlimited Tier-13 vote forging), HIGH unauthenticated decision overwrite + `ipHash` spoofing + permanent creator deadlock on `FLAGGED_COLLUSION`, HIGH prompt-injectable fail-open AI guardrail, zero on-chain Governor/Timelock/ERC20Votes snapshot integration, and Tier-13 math divergence (`16,369` vs `16,896` in `HadETasarEngine.sol`).

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-DAO-01` | **CRITICAL** | `workers/index.ts:15,243-292,362-418,632-703` | **Complete authentication & tier bypass (`METARANG_SSO_SECRET` unused; self-asserted caller identity & Tier-13 forging)** *(Commit: `4ccf2fb | 2026-10-18 | Hossein Ghadiri | Add core functionality for MetaRang DAO`)* — `Env.METARANG_SSO_SECRET` (line 15) is never referenced anywhere in `workers/index.ts`. Both `POST /public-decision/register` (lines 243-260) and `POST /public-decision/vote` (lines 362-383) accept `ssoConnected`, `citizenId`, `walletAddress`, `creatorLevel`, and `voterLevel` directly from unauthenticated JSON request bodies without verifying an SSO JWT, HMAC signature, EIP-712 wallet signature, or on-chain citizen level. Any anonymous caller can mint unlimited Tier-13 Legislator (`16,369`-unit) votes on first request or crash the Durable Object (`500`) by passing out-of-range levels (`GOVERNANCE_TIERS[level]` unvalidated). |
| `SEC-DAO-02` | **HIGH** | `workers/index.ts:211-214,311,342,373,479,549-614; wrangler.toml:21-22` | **Unauthenticated decision overwrite, untrusted `ipHash` anti-collusion bypass, `FLAGGED_COLLUSION` deadlock & dead dispatch target** *(Commit: `4ccf2fb | 2026-10-18 | Hossein Ghadiri; 0e72210 | 2026-10-18 | Hossein Ghadiri; b0c713c | 2026-12-08 | Hossein Ghadiri`)* — `/public-decision/register` overwrites `decision:${decisionId}` unconditionally without checking whether the decision already exists; `/public-decision/vote` trusts client-supplied `ipHash` instead of hashing `CF-Connecting-IP` (bypassing `maxSameIp >= 5` Sybil detection) and maps any non-`POSITIVE` direction to `NEGATIVE`; `alarm()` leaves `creator.activeCreatedDecisionId` locked forever when `collusionRiskScore >= 0.75` (`FLAGGED_COLLUSION`) with no arbitration unlock endpoint; margin checks `>` (`0.0001`) instead of charter `>= 1` unit; and `repository_dispatch` ignores HTTP errors while posting to legacy `iranpsc/Metaverse-Rang-Public-Decision-DAO` whose listener workflow was deleted in `b0c713c`. |
| `SEC-DAO-03` | **HIGH** | `workers/index.ts:33-47,162-181,660-696 vs contracts-citizen-levels/HadETasarEngine.sol:302-317 & token-psd/PSD.sol:145-216` | **Prompt-injectable fail-open AI guardrail & three-way governance split (zero on-chain Governor/Timelock/Snapshot)** *(Commit: `4ccf2fb | 2026-10-18 | Hossein Ghadiri | Add core functionality for MetaRang DAO`)* — Lines 667-695 interpolate raw user `title` and `specification` into `@cf/meta/llama-3.1-8b-instruct` (prompt-injection surface) and fail open on any exception or malformed JSON (`catch (aiErr) {}`). On-chain governance is fragmented with zero `TimelockController`, zero `ERC20Votes` snapshot protection, a global singleton DO bottleneck (`GLOBAL_METARANG_DAO_V2`), Tier-13 capacity drift (`16,369` vs `16,896` in `HadETasarEngine.sol`), and an incompatible `SimpleDAO` inside `token-psd/PSD.sol`. |
| `SEC-DAO-04` | **MEDIUM** | `package.json; wrangler.toml:4,21-22; docs/DELEGATION_CHARTER.md:51-86; .github/workflows/metarang-core.yml:34` | **Zero automated tests, missing `tsconfig.json`/`package-lock.json`, public `workers_dev = true`, broken charter links & CI queue drift** *(Commit: `e5cd8d2 | 2026-10-18 | Hossein Ghadiri; 4c52403 | 2026-10-18 | Hossein Ghadiri; 6030b4f | 2026-12-17 | hosseinqadiri`)* — Zero unit/integration tests and no `lint`/`typecheck`/`test` scripts exist in `package.json` (no `tsconfig.json` or `package-lock.json`); `wrangler.toml:4` leaves `workers_dev = true` exposing the unauthenticated endpoint publicly; `docs/DELEGATION_CHARTER.md` contains raw citation markers and malformed markdown links inside JSON; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated unit/integration test files (`0` test cases; `package.json` defines only `dev`, `deploy`, `tail` with no `test`/`lint`/`typecheck` scripts, no `tsconfig.json`, and no `package-lock.json`). Verified `package.json` JSON validity, `0` CRLF endings across all 9 tracked files, and executed 4-layer static security, Trail of Bits `sharp-edges`/`insecure-defaults`, and cross-repo governance math reconciliation across `workers/index.ts` (`704` LOC), `wrangler.toml` (`25` LOC), `docs/DELEGATION_CHARTER.md`, and `.github/DISCUSSION_TEMPLATE/public-decisions.yml`.
- **Primary Stack:** TypeScript 5.7.2 + Cloudflare Workers (`wrangler@^3.109.0`) + Durable Objects SQLite (`ImpactEngineDO`) + Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct`) + GitHub Discussions / `repository_dispatch` bridge

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-DAO-01-AUTH-DO-HARDEN` | **P0** | `WORLD-OF-METARANG/dao-governance (atomic peers: sso-core, contracts-citizen-levels)` | Enforce RS256 SSO JWT verification (`sso-core` JWKS / `METARANG_SSO_SECRET`) + EIP-712 wallet signature & on-chain `ICitizenshipLevelProvider` role lookup on all state-mutating routes; validate `level in [1..13]` and `direction in {POSITIVE, NEGATIVE}`; forbid overwriting existing `decisionId`; derive `ipHash` server-side from `CF-Connecting-IP` with HMAC salt; add `FLAGGED_COLLUSION` Arbitrator resolution/unlock path; enforce `>= 1` unit margin; and disable `workers_dev` in production. | `npm run typecheck && npm test` |
| `MR-DAO-02-TIMELOCK-SYNC-CI` | **P1** | `WORLD-OF-METARANG/dao-governance (atomic peers: contracts-citizen-levels, token-psc, token-psd, ci-actions)` | Deploy or bind canonical Arbitrum One (`42161`) `TimelockController` + `HadETasarEngine` snapshot bridge (reconciling Tier-13 `16,896` vs `16,369` and progressive burn math), update `wrangler.toml` to `WORLD-OF-METARANG/dao-governance`, add `tsconfig.json` + `package-lock.json` + Vitest/Miniflare test suite covering recharge/burn/collusion/alarm, clean `docs/DELEGATION_CHARTER.md`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npm ci && npm run typecheck && npm test && ! grep -rn 'iranpsc' wrangler.toml` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/dao-governance`** (`REPO-037`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`76%`** روی کامیت پایه `6030b4f82649c7750b546b26472b195223c7fbce` ممیزی شد. موتور اجماع لبه شبکه (Cloudflare Workers + Durable Objects SQLite)، محاسبه‌گر ۱۳ لایه **حدّ تأثیر (Had-e-Tasar)** و پل تفویض خودکار گیت‌هاب برای **متاورس رنگ (متارنگ)** (`REPO-037`، `Public Decision DAO`). کل منطق در یک فایل TypeScript (`workers/index.ts`، `704` خط کد، کلاس `ImpactEngineDO`) همراه با مدل `@cf/meta/llama-3.1-8b-instruct` پیاده‌سازی شده و هیچ قرارداد هوشمند Solidity (Governor/Timelock/ERC20Votes) در مخزن وجود ندارد. ممیزی ۴ لایه **۱ یافته CRITICAL و ۲ یافته HIGH** را اثبات کرد: (۱) `SEC-DAO-01` (**CRITICAL**) — کلید `METARANG_SSO_SECRET` در خط ۱۵ تعریف شده اما هرگز بررسی نمی‌شود؛ اندپوینت‌های ثبت تصمیم و رأی‌گیری فیلدهای `ssoConnected`، `citizenId` و `voterLevel` را بدون احراز هویت از بدنه JSON می‌پذیرند و هر مهاجم ناشناس می‌تواند بی‌نهایت رأی سطح ۱۳ (`16,369` واحد) جعل کند؛ (۲) `SEC-DAO-02` (**HIGH**) — بازنویسی بدون بررسی تصمیمات فعال، امکان جعل `ipHash` برای دور زدن سپر ضد تبانی، بن‌بست دائمی سازنده در حالت `FLAGGED_COLLUSION` و ارسال `repository_dispatch` به مخزن منسوخ `iranpsc`؛ (۳) `SEC-DAO-03` (**HIGH**) — تزریق پرامپت و حالت Fail-Open در گیت هوش مصنوعی و گسست سه‌گانه حاکمیت با `HadETasarEngine.sol` (`16,896` در برابر `16,369`) و `SimpleDAO` در `token-psd`.

- **ابعاد کد منبع:** `9` فایل ردیابی‌شده، `4` ماژول غیرتست (`902` خط کد)، `0` فایل تست (`0` تست، `0` خط) و `14` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `CRITICAL_AUTH_BYPASS_OFFCHAIN_ONLY_NO_ONCHAIN_GOVERNOR` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `contracts-citizen-levels, token-psc, token-psd, sso-core, github-bale-router, ci-actions` · **گروه بله:** `4861315173`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-DAO-01` (CRITICAL) — `workers/index.ts:15,243-292,362-418,632-703`** *(منشأ کامیت: `4ccf2fb | 2026-10-18 | Hossein Ghadiri | Add core functionality for MetaRang DAO`)*: Complete authentication & tier bypass (`METARANG_SSO_SECRET` unused; self-asserted caller identity & Tier-13 forging).
- **`SEC-DAO-02` (HIGH) — `workers/index.ts:211-214,311,342,373,479,549-614; wrangler.toml:21-22`** *(منشأ کامیت: `4ccf2fb | 2026-10-18 | Hossein Ghadiri; 0e72210 | 2026-10-18 | Hossein Ghadiri; b0c713c | 2026-12-08 | Hossein Ghadiri`)*: Unauthenticated decision overwrite, untrusted `ipHash` anti-collusion bypass, `FLAGGED_COLLUSION` deadlock & dead dispatch target.
- **`SEC-DAO-03` (HIGH) — `workers/index.ts:33-47,162-181,660-696 vs contracts-citizen-levels/HadETasarEngine.sol:302-317 & token-psd/PSD.sol:145-216`** *(منشأ کامیت: `4ccf2fb | 2026-10-18 | Hossein Ghadiri | Add core functionality for MetaRang DAO`)*: Prompt-injectable fail-open AI guardrail & three-way governance split (zero on-chain Governor/Timelock/Snapshot).
- **`SEC-DAO-04` (MEDIUM) — `package.json; wrangler.toml:4,21-22; docs/DELEGATION_CHARTER.md:51-86; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `e5cd8d2 | 2026-10-18 | Hossein Ghadiri; 4c52403 | 2026-10-18 | Hossein Ghadiri; 6030b4f | 2026-12-17 | hosseinqadiri`)*: Zero automated tests, missing `tsconfig.json`/`package-lock.json`, public `workers_dev = true`, broken charter links & CI queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-DAO-01-AUTH-DO-HARDEN` (P0):** Enforce RS256 SSO JWT verification (`sso-core` JWKS / `METARANG_SSO_SECRET`) + EIP-712 wallet signature & on-chain `ICitizenshipLevelProvider` role lookup on all state-mutating routes; validate `level in [1..13]` and `direction in {POSITIVE, NEGATIVE}`; forbid overwriting existing `decisionId`; derive `ipHash` server-side from `CF-Connecting-IP` with HMAC salt; add `FLAGGED_COLLUSION` Arbitrator resolution/unlock path; enforce `>= 1` unit margin; and disable `workers_dev` in production. — دستور راستی‌آزمایی: `npm run typecheck && npm test`
- **`MR-DAO-02-TIMELOCK-SYNC-CI` (P1):** Deploy or bind canonical Arbitrum One (`42161`) `TimelockController` + `HadETasarEngine` snapshot bridge (reconciling Tier-13 `16,896` vs `16,369` and progressive burn math), update `wrangler.toml` to `WORLD-OF-METARANG/dao-governance`, add `tsconfig.json` + `package-lock.json` + Vitest/Miniflare test suite covering recharge/burn/collusion/alarm, clean `docs/DELEGATION_CHARTER.md`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `npm ci && npm run typecheck && npm test && ! grep -rn 'iranpsc' wrangler.toml`

</div>
