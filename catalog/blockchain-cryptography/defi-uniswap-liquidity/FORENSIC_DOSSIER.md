# WORLD-OF-METARANG / `defi-uniswap-liquidity` (`REPO-035`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8a-web3` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `5b2b79c7cc4670b5a64c820a3aba0e73e5348601` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/defi-uniswap-liquidity` (`REPO-035`, `Metaverse-Rang-UNISWAP`, `AGPL-3.0-only (root LICENSE; mocks/MockPSC.sol declares MIT)`) — Atomic Uniswap V3 liquidity bootstrapping & Gnosis Safe 2-of-3 LP NFT custody automation suite for **World of MetaRang** (`REPO-035`), targeting Arbitrum One (`chainId: 42161`) and Arbitrum Sepolia (`421614`) with canonical `0.30%` fee tier (`tickSpacing: 60`, full range `[-887220, 887220]`), `4,000,000 PSC : 3.0 ETH` locked initial liquidity (`sqrtPriceX96 = 68613601432514898801242805` if `PSC < WETH` or `91484801910019865068323741258981` if `WETH < PSC`), exact BigInt Q64.96 math, `staticCall` dry-run, and single-tx `multicall([createAndInitializePoolIfNecessary, mint, refundETH])`. Forensic Trail of Bits `sharp-edges` & `insecure-defaults` audit uncovered **3 HIGH defects**: divergent stale root duplicate scripts with a 4x mispriced `1,000,000 PSC : 3.0 ETH` ratio & missing Safe check, unbounded `SLIPPAGE_BPS` (`10000` zeroes `amount0Min`/`amount1Min`, `0` silently falls back to `100`) & non-verifying Safe threshold/ERC721Receiver check + pre-init TOCTOU race, and missing `package.json`/`hardhat.config.js`.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-035` · `WORLD-OF-METARANG/defi-uniswap-liquidity` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`arbitrum-one-defi-script`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`83%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `5b2b79c7cc4670b5a64c820a3aba0e73e5348601` |
| **Footprint** | `17` tracked files · `5` non-test modules · `966` code LOC · `3` test files (`3` cases, `314` LOC) · `15` indexed symbols |
| **Web3 & ABI Posture** | **`REQUIRES_HIGH_DEFI_HARDENING_AND_DEDUP`** (`Arbitrum One (chainId: 42161) / Arbitrum Sepolia (421614)`) |
| **Atomic-Lock Peers** | `token-psc, blockchain-abi, shared-contracts, shared-sdk, ci-actions` |
| **Bale Working Group** | `repo:defi-uniswap-liquidity` (`team_chat_id: 5274171944`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `scripts/deploy-uniswap-pool.js`
- `scripts/uniswap-config.js`
- `mocks/MockPSC.sol`
- `test/testuniswap-pool.fork.test.js`
- `tests/test_audit_baseline.py`
- `.env.example`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `15`-symbol snapshot archived in `code-graph/snapshots/repos/defi-uniswap-liquidity.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `FEE_TIERS` | `constant` | `scripts/uniswap-config.js:9` |
| `CANONICAL_DEPLOYMENTS` | `constant` | `scripts/uniswap-config.js:15` |
| `POOL_SPEC` | `constant` | `scripts/uniswap-config.js:42` |
| `getUniswapConfig` | `function` | `scripts/uniswap-config.js:55` |
| `encodePriceSqrt` | `function` | `scripts/deploy-uniswap-pool.js:38` |
| `sqrtBigInt` | `function` | `scripts/deploy-uniswap-pool.js:49` |
| `main` | `function` | `scripts/deploy-uniswap-pool.js:61` |
| `MockPSC` | `contract` | `mocks/MockPSC.sol:4` |
| `MockPSC.approve` | `function` | `mocks/MockPSC.sol:22` |
| `MockPSC.transfer` | `function` | `mocks/MockPSC.sol:28` |
| `MockPSC.transferFrom` | `function` | `mocks/MockPSC.sol:32` |
| `LegacyRoot::uniswap-config.js (stale 1M PSC ratio)` | `duplicate_module` | `uniswap-config.js:1` |
| `LegacyRoot::deploy-uniswap-pool.js (missing Safe guard)` | `duplicate_module` | `deploy-uniswap-pool.js:1` |
| `TestWeb3ContractAuditBaseline` | `test_class` | `tests/test_audit_baseline.py:4` |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |

### 3. Layer-3 Cross-Repository Protocol, Tokenomics & 3-Way ABI Verification

- **`arbitrum_one_canonical_addresses`:** VERIFIED: WETH `0x82aF49447D8a07e3bd95BD0d56f35241523fBab1`, UniswapV3Factory `0x1F98431c8aD98523631AE4a59f267346ea31F984`, NonfungiblePositionManager `0xC36442b4a4522E871399CD717aBDD847Ab11FE88`, SwapRouter02 `0x68b3465833fb72A70ecDF485E0e4C7bD8665Fc45`, QuoterV2 `0x61fFE014bA17989E743c5F6cB21bF9697530B21e` match official Arbitrum One deployments.
- **`token_psc_alignment`:** ALIGNED IN `scripts/uniswap-config.js` (`200,000,000` PSC cap, `4,000,000` PSC Year-1 IPO allocation matching `PSCTreasury.PUBLIC_OFFERING_AMOUNT`); DIVERGENT IN ROOT `uniswap-config.js` (`20,000,000` cap, `1,000,000` PSC).
- **`blockchain_abi_parity`:** BROKEN (`0/7` V3 METHODS MATCH): `blockchain-abi/dist/abis/UniswapV3Liquidity.abi.json` (`LqABI.json.txt`) is a Uniswap V2 Factory ABI (`createPair`, `getPair`), forcing inline human-readable ABI arrays inside `scripts/deploy-uniswap-pool.js`.
- **`web3_security_and_abi_assessment` (`REQUIRES_HIGH_DEFI_HARDENING_AND_DEDUP`):** Canonical scripts/deploy-uniswap-pool.js implements exact BigInt Q64.96 math and atomic multicall, but stale root duplicates (4x mispriced), unbounded SLIPPAGE_BPS/Safe-threshold sharp edges, missing package.json/hardhat.config.js, and Uniswap V2 ABI drift in blockchain-abi require P0 remediation.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-DEFI-01` | **HIGH** | `uniswap-config.js:44,52,71; deploy-uniswap-pool.js:90-105; testuniswap-pool.fork.test.js:1-167` | **Divergent stale root duplicate scripts with 4x mispriced pool (`1,000,000 PSC : 3 ETH`) & omitted Safe bytecode guard** *(Commit: `5a0c856d | 2026-11-27 | Parsa.Rad; 6dc33fbb | 2026-11-27 | Parsa.Rad; 06083827 | 2026-11-18 | Parsa.Rad`)* — Root `uniswap-config.js` retains outdated `pscMaxSupply: '20000000'` (`10x` off) and `initialPscLiquidity: '1000000'` (`4x` mispriced vs canonical `4,000,000 PSC : 3.0 ETH` in `scripts/uniswap-config.js`), silently falls back invalid `UNISWAP_V3_FEE_TIER` to `FEE_TIERS.MEDIUM` (`sharp-edges`), and root `deploy-uniswap-pool.js` omits both the `pscAddress === wethAddress` check and `getCode(safeRecipient)` Gnosis Safe contract verification. Root `testuniswap-pool.fork.test.js` crashes immediately against the current config API. |
| `SEC-DEFI-02` | **HIGH** | `scripts/uniswap-config.js:49-50; scripts/deploy-uniswap-pool.js:94-104,170-182,211-215` | **Unbounded `SLIPPAGE_BPS`/`TX_DEADLINE_SECONDS` sharp-edges, shallow Safe bytecode check & pre-init front-run TOCTOU window** *(Commit: `3e9ea5d3 | 2026-12-02 | Parsa.Rad; 1b87efd6 | 2026-12-02 | Parsa.Rad`)* — `SLIPPAGE_BPS` has zero `[1..500]` bounds validation (`SLIPPAGE_BPS=10000` yields `amount0Min=0, amount1Min=0`, eliminating MEV sandwich protection, while `SLIPPAGE_BPS=0` silently falls back to `100` via falsy `||`); `TX_DEADLINE_SECONDS` lacks an upper cap. On Arbitrum One (`42161`), `getCode(safeRecipient) !== '0x'` never verifies `IGnosisSafe.getThreshold() >= 2`, `getOwners().length === 3`, or ERC-721 receiver safety (any arbitrary contract passes, risking permanent LP NFT lock). Furthermore, off-chain `factory.getPool()` check (line 170) precedes broadcast (line 264), leaving a TOCTOU pool pre-initialization race unless wrapped in an atomic on-chain bootstrapper verifying `slot0.sqrtPriceX96`. |
| `SEC-DEFI-03` | **HIGH** | `Repository Root (missing package.json, package-lock.json, hardhat.config.js); mocks/MockPSC.sol:1` | **Missing `package.json`, lockfile & `hardhat.config.js` — Hardhat fork suite unexecutable in CI** *(Commit: `5b2b79c7 | 2026-12-19 | Hossein Ghadiri (#7); 76103c75 | 2026-12-02 | Parsa.Rad`)* — Despite `README.md` documenting `npm install` and `npx hardhat test`, the repository commits no `package.json`, `package-lock.json`, or `hardhat.config.js`. Only the 10-line `tests/test_audit_baseline.py` file-existence check executes in CI, leaving the Uniswap V3 math, slippage, and custody fork test unverified. |
| `SEC-DEFI-04` | **MEDIUM** | `scripts/deploy-uniswap-pool.js:123-128,166-167,198-205; .github/workflows/metarang-core.yml:34` | **Inline hardcoded Uniswap V3 ABIs due to V2 drift in `blockchain-abi` & CI `ai-spec-gate` queue drift** *(Commit: `1b87efd6 | 2026-12-02 | Parsa.Rad; 78672ac9 | 2026-12-17 | hosseinqadiri`)* — `blockchain-abi/LqABI.json.txt` exports Uniswap V2 (`createPair`/`getPair`) instead of Uniswap V3 (`INonfungiblePositionManager`, `IUniswapV3Factory`, `IUniswapV3Pool`), forcing inline ABI fragments in `deploy-uniswap-pool.js`. `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** `python3 -m unittest discover -s tests -v` passes (`1/1 OK`, file-existence check only); all `6` JS files pass `node --check`; Hardhat fork suite (`test/testuniswap-pool.fork.test.js`, `2` Mocha cases) cannot execute in a clean clone because `package.json`, `package-lock.json`, and `hardhat.config.js` are absent (`SEC-DEFI-03`), and root `testuniswap-pool.fork.test.js` references an obsolete config schema (`SEC-DEFI-01`).
- **Primary Stack:** Node.js / Hardhat (Ethers v5 & v6 dual-compat JS) + Solidity ^0.8.20 (`mocks/MockPSC.sol`) + Python `unittest` baseline

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-DEFI-01-DEDUP-SAFE-SLIPPAGE` | **P0** | `WORLD-OF-METARANG/defi-uniswap-liquidity (atomic peers: token-psc, blockchain-abi)` | Delete stale root duplicates (`uniswap-config.js`, `deploy-uniswap-pool.js`, `testuniswap-pool.fork.test.js`); enforce strict `1 <= slippageBps <= 300` and `60 <= deadlineSeconds <= 1800` using nullish coalescing (`??`) with explicit NaN/range rejection; verify `IGnosisSafe.getThreshold() >= 2` and `getOwners().length >= 3` on Arbitrum One (`42161`); add on-chain atomic `slot0` price-assertion bootstrapper or strict `sqrtPriceX96` check. | `npm ci && npx hardhat test && node --test tests/config-bounds.test.mjs` |
| `MR-DEFI-02-HARDHAT-ABI-CI` | **P1** | `WORLD-OF-METARANG/defi-uniswap-liquidity (atomic peers: blockchain-abi, ci-actions)` | Add reproducible `package.json`, `package-lock.json`, and `hardhat.config.js` (Arbitrum One `42161` + Sepolia `421614` + fork), consume canonical Uniswap V3 ABIs from `@world-of-metarang/blockchain-abi` once V3 ABIs replace V2 `LqABI.json.txt`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npm ci && npx hardhat compile && npx hardhat test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/defi-uniswap-liquidity`** (`REPO-035`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`83%`** روی کامیت پایه `5b2b79c7cc4670b5a64c820a3aba0e73e5348601` ممیزی شد. مجموعه اسکریپت‌های راه‌اندازی اتمی استخر نقدینگی Uniswap V3 جفت `PSC/WETH` و انتقال مستقیم NFT موقعیت نقدینگی به کیف‌پول چندامضایی Gnosis Safe 2-of-3 برای **متاورس رنگ (متارنگ)** (`REPO-035`) روی شبکه Arbitrum One (`chainId: 42161`) با کارمزد `0.30%` (`tickSpacing: 60`، بازه `[-887220, 887220]`)، نسبت قفل‌شده `4,000,000 PSC : 3.0 ETH` و اجرای تک‌تراکنشی `multicall`. ممیزی عمیق `sharp-edges` و `insecure-defaults` تعداد **۳ یافته HIGH** را کشف کرد: وجود اسکریپت‌های تکراری منسوخ در ریشه مخزن با نسبت ۴ برابر اشتباه (`1,000,000 PSC : 3 ETH`) و نبود بررسی بایت‌کد Safe؛ نبود کران بالا/پایین برای `SLIPPAGE_BPS` (خطر صفر شدن `amount0Min`/`amount1Min` و حمله ساندویچی MEV)، عدم راستی‌آزمایی `getThreshold() >= 2` و `ERC721Receiver` روی Safe و پنجره رقابت Pre-Init؛ و نبود `package.json` و `hardhat.config.js`.

- **ابعاد کد منبع:** `17` فایل ردیابی‌شده، `5` ماژول غیرتست (`966` خط کد)، `3` فایل تست (`3` تست، `314` خط) و `15` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `REQUIRES_HIGH_DEFI_HARDENING_AND_DEDUP` (`Arbitrum One (chainId: 42161) / Arbitrum Sepolia (421614)`).
- **همسایگان قفل اتمی:** `token-psc, blockchain-abi, shared-contracts, shared-sdk, ci-actions` · **گروه بله:** `5274171944`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-DEFI-01` (HIGH) — `uniswap-config.js:44,52,71; deploy-uniswap-pool.js:90-105; testuniswap-pool.fork.test.js:1-167`** *(منشأ کامیت: `5a0c856d | 2026-11-27 | Parsa.Rad; 6dc33fbb | 2026-11-27 | Parsa.Rad; 06083827 | 2026-11-18 | Parsa.Rad`)*: Divergent stale root duplicate scripts with 4x mispriced pool (`1,000,000 PSC : 3 ETH`) & omitted Safe bytecode guard.
- **`SEC-DEFI-02` (HIGH) — `scripts/uniswap-config.js:49-50; scripts/deploy-uniswap-pool.js:94-104,170-182,211-215`** *(منشأ کامیت: `3e9ea5d3 | 2026-12-02 | Parsa.Rad; 1b87efd6 | 2026-12-02 | Parsa.Rad`)*: Unbounded `SLIPPAGE_BPS`/`TX_DEADLINE_SECONDS` sharp-edges, shallow Safe bytecode check & pre-init front-run TOCTOU window.
- **`SEC-DEFI-03` (HIGH) — `Repository Root (missing package.json, package-lock.json, hardhat.config.js); mocks/MockPSC.sol:1`** *(منشأ کامیت: `5b2b79c7 | 2026-12-19 | Hossein Ghadiri (#7); 76103c75 | 2026-12-02 | Parsa.Rad`)*: Missing `package.json`, lockfile & `hardhat.config.js` — Hardhat fork suite unexecutable in CI.
- **`SEC-DEFI-04` (MEDIUM) — `scripts/deploy-uniswap-pool.js:123-128,166-167,198-205; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `1b87efd6 | 2026-12-02 | Parsa.Rad; 78672ac9 | 2026-12-17 | hosseinqadiri`)*: Inline hardcoded Uniswap V3 ABIs due to V2 drift in `blockchain-abi` & CI `ai-spec-gate` queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-DEFI-01-DEDUP-SAFE-SLIPPAGE` (P0):** Delete stale root duplicates (`uniswap-config.js`, `deploy-uniswap-pool.js`, `testuniswap-pool.fork.test.js`); enforce strict `1 <= slippageBps <= 300` and `60 <= deadlineSeconds <= 1800` using nullish coalescing (`??`) with explicit NaN/range rejection; verify `IGnosisSafe.getThreshold() >= 2` and `getOwners().length >= 3` on Arbitrum One (`42161`); add on-chain atomic `slot0` price-assertion bootstrapper or strict `sqrtPriceX96` check. — دستور راستی‌آزمایی: `npm ci && npx hardhat test && node --test tests/config-bounds.test.mjs`
- **`MR-DEFI-02-HARDHAT-ABI-CI` (P1):** Add reproducible `package.json`, `package-lock.json`, and `hardhat.config.js` (Arbitrum One `42161` + Sepolia `421614` + fork), consume canonical Uniswap V3 ABIs from `@world-of-metarang/blockchain-abi` once V3 ABIs replace V2 `LqABI.json.txt`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `npm ci && npx hardhat compile && npx hardhat test`

</div>
