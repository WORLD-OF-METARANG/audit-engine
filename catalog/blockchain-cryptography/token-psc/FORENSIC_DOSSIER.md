# WORLD-OF-METARANG / `token-psc` (`REPO-031`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8a-web3` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `60164d31087a9c49d3248d5874251ced2559107b` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/token-psc` (`REPO-031`, `Metaverse-Rang-PSC-Governance-Coin`, `AGPL-3.0-only (root LICENSE; .sol headers declare MIT)`) — Core ERC-20 economic token suite for **World of MetaRang** (`REPO-031`, `Paradise Supply Chain` / `PSC`), implementing a fixed `200,000,000 * 1e18` cap in `PSCToken` (`ERC20`, `ERC20Burnable`, `ERC20Permit`), a Year-1 `20,000,000` PSC launch release plus `10%` annual exponential-decay emission in `PSCTreasury` (starting `INITIAL_RELEASE_DATE + 365 days`, Nov 2028, splitting `10%` developer / `40%` founders / `10%` consultant / `40%` public), a `10%` burn / `90%` treasury fee router in `SupplyChainModule`, and a `90`-day claim + `60`-day cliff + `365`-day linear vesting `MerkleAirdrop`. Forensic audit uncovered 3 HIGH defects (`DEFAULT_ADMIN_ROLE` self-revocation lockout when `timelock == msg.sender`, two-step custody exact-balance brick & pre-launch release bypass, unbounded `OPERATOR_ROLE` allowance drain surface, and `0/21` ABI overlap with `blockchain-abi/PSCToken.abi.json`).

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-031` · `WORLD-OF-METARANG/token-psc` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`) |
| **Criticality Tier** | `Tier-0-Constitutional` |
| **Audit Readiness** | **`83%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `60164d31087a9c49d3248d5874251ced2559107b` |
| **Footprint** | `22` tracked files · `4` non-test modules · `652` code LOC · `1` test files (`10` cases, `335` LOC) · `30` indexed symbols |
| **Web3 & ABI Posture** | **`REQUIRES_HIGH_SECURITY_AND_ABI_REMEDIATION`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `blockchain-abi, defi-uniswap-liquidity, shared-contracts, shared-sdk, ci-actions` |
| **Bale Working Group** | `repo:token-psc` (`team_chat_id: 5502951929`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `src/ParadiseSupplyChain.sol`
- `src/PSCTreasury.sol`
- `src/SupplyChainModule.sol`
- `src/MerkleAirdrop.sol`
- `src/testPSC.t.sol`
- `foundry.toml`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `30`-symbol snapshot archived in `code-graph/snapshots/repos/token-psc.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `PSCToken` | `contract` | `src/ParadiseSupplyChain.sol:14` |
| `PSCToken.TOTAL_SUPPLY` | `constant` | `src/ParadiseSupplyChain.sol:20` |
| `PSCToken.setTreasury` | `function` | `src/ParadiseSupplyChain.sol:39` |
| `PSCToken.treasurySet` | `function` | `src/ParadiseSupplyChain.sol:57` |
| `PSCTreasury` | `contract` | `src/PSCTreasury.sol:13` |
| `PSCTreasury.EXECUTOR_ROLE` | `constant` | `src/PSCTreasury.sol:26` |
| `PSCTreasury.TIMELOCK_ROLE` | `constant` | `src/PSCTreasury.sol:27` |
| `PSCTreasury.ANNUAL_RELEASE_BPS` | `constant` | `src/PSCTreasury.sol:31` |
| `PSCTreasury.INITIAL_RELEASE_DATE` | `constant` | `src/PSCTreasury.sol:39` |
| `PSCTreasury.initialize` | `function` | `src/PSCTreasury.sol:127` |
| `PSCTreasury.updateWallets` | `function` | `src/PSCTreasury.sol:180` |
| `PSCTreasury.releaseAnnual` | `function` | `src/PSCTreasury.sol:210` |
| `PSCTreasury.rescueTokens` | `function` | `src/PSCTreasury.sol:255` |
| `PSCTreasury.getRemainingSupply` | `function` | `src/PSCTreasury.sol:266` |
| `PSCTreasury.getTimeUntilNextRelease` | `function` | `src/PSCTreasury.sol:270` |
| `SupplyChainModule` | `contract` | `src/SupplyChainModule.sol:15` |
| `SupplyChainModule.OPERATOR_ROLE` | `constant` | `src/SupplyChainModule.sol:24` |
| `SupplyChainModule.BURN_BPS` | `constant` | `src/SupplyChainModule.sol:27` |
| `SupplyChainModule.processFee` | `function` | `src/SupplyChainModule.sol:62` |
| `SupplyChainModule.processFeeWithPermit` | `function` | `src/SupplyChainModule.sol:69` |
| `SupplyChainModule.rescueTokens` | `function` | `src/SupplyChainModule.sol:90` |
| `MerkleAirdrop` | `contract` | `src/MerkleAirdrop.sol:15` |
| `MerkleAirdrop.initializeAirdrop` | `function` | `src/MerkleAirdrop.sol:72` |
| `MerkleAirdrop.claimAirdrop` | `function` | `src/MerkleAirdrop.sol:93` |
| `MerkleAirdrop.releaseVested` | `function` | `src/MerkleAirdrop.sol:116` |
| `MerkleAirdrop.executeClawback` | `function` | `src/MerkleAirdrop.sol:134` |
| `MerkleAirdrop.rescueTokens` | `function` | `src/MerkleAirdrop.sol:156` |
| `MerkleAirdrop.getClaimableAmount` | `function` | `src/MerkleAirdrop.sol:193` |
| `PSCTest` | `test_contract` | `src/testPSC.t.sol:17` |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |

### 3. Layer-3 Cross-Repository Protocol, Tokenomics & 3-Way ABI Verification

- **`psc_tokenomics_charter_vs_code`:** VERIFIED WITH GAPS: `TOTAL_SUPPLY = 200_000_000 * 1e18`, Year-1 distribution = `20,000,000` PSC (`2M` team, `8M` founders, `2M` consultant, `4M` airdrop, `4M` public offering), and `ANNUAL_RELEASE_BPS = 1000` (`10%` of remaining balance) match charter, EXCEPT `initialize()` lacks a `block.timestamp >= INITIAL_RELEASE_DATE` check and `SupplyChainModule` recycles `90%` of fees back into `PSCTreasury` balance, expanding future 10% releases.
- **`blockchain_abi_and_shared_contracts_parity`:** BROKEN (`0/21` FUNCTIONS MATCH): `blockchain-abi/dist/abis/PSCToken.abi.json` (`PSC_ABI.json.txt`) actually contains a legacy `StepVestingWallet` ABI (`beneficiary`, `release`, `stepDuration`, `vestedAmount`), NOT `PSCToken` (`ERC20`/`ERC20Burnable`/`ERC20Permit`/`setTreasury`). `PSCTreasury`, `SupplyChainModule`, and `MerkleAirdrop` have zero published ABIs.
- **`defi_uniswap_liquidity_binding`:** ALIGNED ON SUPPLY CAP (`200,000,000` PSC) & YEAR-1 IPO ALLOCATION (`4,000,000` PSC `PUBLIC_OFFERING_AMOUNT` matching `INITIAL_PSC_LIQUIDITY=4000000` in `defi-uniswap-liquidity/scripts/uniswap-config.js`), blocked only by unverified Arbitrum One deployment address and stale root duplicate in `defi-uniswap-liquidity`.
- **`web3_security_and_abi_assessment` (`REQUIRES_HIGH_SECURITY_AND_ABI_REMEDIATION`):** Core 200M PSC cap and 10% exponential decay math match charter ratios, but 3 HIGH smart-contract/sharp-edges defects, broken Foundry test imports, missing Arbitrum 42161 config, and 0/21 ABI parity in blockchain-abi block mainnet deployment.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-PSC-01` | **HIGH** | `src/PSCTreasury.sol:171-175; src/MerkleAirdrop.sol:86-88` | **Admin self-revocation lockout sharp-edge (`timelock == msg.sender`) and missing timelock contract check** *(Commit: `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)* — Both `PSCTreasury.initialize()` (lines 171-175) and `MerkleAirdrop.initializeAirdrop()` (lines 86-88) call `_grantRole(DEFAULT_ADMIN_ROLE, timelock)` and immediately call `_revokeRole(DEFAULT_ADMIN_ROLE, msg.sender)`. If `timelock == msg.sender`, `DEFAULT_ADMIN_ROLE` is permanently revoked from the only administrator (irrecoverable lockout). Neither function validates `timelock.code.length > 0`, allowing an EOA to control `updateWallets()`, `rescueTokens()`, and `executeClawback()` without a real TimelockController. |
| `SEC-PSC-02` | **HIGH** | `src/ParadiseSupplyChain.sol:32,39-52; src/PSCTreasury.sol:139,210-253` | **Two-step custody race, exact-balance `initialize()` brick, pre-launch distribution bypass & dust release edge case** *(Commit: `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)* — `PSCToken` mints all `200,000,000 * 1e18` PSC to deployer EOA; `setTreasury()` checks only `balance == 0` instead of `balance == TOTAL_SUPPLY`, while `PSCTreasury.initialize()` enforces strict equality `balanceOf(address(this)) != TOTAL_SUPPLY_CAP`, so any 1-wei transfer/burn or premature fee transfer bricks initialization forever. `initialize()` also omits `block.timestamp >= INITIAL_RELEASE_DATE` (allowing early release of 20M PSC before Nov 6, 2027), and `releaseAnnual()` omits `if (annualAmount == 0) revert` when `currentBalance < 10`. |
| `SEC-PSC-03` | **HIGH** | `src/SupplyChainModule.sol:62-88; blockchain-abi/PSC_ABI.json.txt` | **Unbounded `OPERATOR_ROLE` allowance drain surface & `0/21` ABI mismatch in `blockchain-abi`** *(Commit: `ef0af3af | 2026-11-17 | Parsa.Rad (#10); e46f869d | 2026-06-16 | Parsa.Rad`)* — `SupplyChainModule.processFee()` and `processFeeWithPermit()` allow `OPERATOR_ROLE` to pull any pre-approved PSC balance from `payer` (burning 10%, sending 90% to Treasury), and the `catch` fallback silently proceeds on invalid/expired permit signatures whenever allowance suffices — creating catastrophic blast radius if users grant unlimited approvals and an operator key leaks. Additionally, `blockchain-abi/dist/abis/PSCToken.abi.json` is actually a `StepVestingWallet` ABI (`0/21` overlap with `PSCToken`), and `PSCTreasury`/`SupplyChainModule`/`MerkleAirdrop` have zero ABIs. |
| `SEC-PSC-04` | **MEDIUM** | `src/testPSC.t.sol:5-8; .env.example:2-7; package.json.json:1-5; .github/workflows/metarang-core.yml:34` | **Uncompilable Foundry test paths, broken `package.json.json`, missing Arbitrum One `42161` config, CRLF line endings & CI queue drift** *(Commit: `667277d5 | 2026-11-18 | Parsa.Rad (#13); 41217b67 | 2026-11-18 | theAwmin (#24); ef1a4ae1 | 2026-09-30 | Parsa.Rad; 60164d31 | 2026-12-17 | hosseinqadiri`)* — `src/testPSC.t.sol` sits in `src/` with nonexistent `../src/contracts/*.sol` imports and empty submodules (`lib/forge-std`, `lib/openzeppelin-contracts`); `.env.example` configures Ethereum Mainnet/Sepolia instead of Arbitrum One (`42161`); `package.json.json` has a double extension pointing to deleted scripts; all 4 `.sol` files have `CRLF` (`\r\n`) and `SPDX-License-Identifier: MIT` vs root `AGPL-3.0`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 1 Foundry test file (`src/testPSC.t.sol`, `10` `test_*` functions, `335` LOC) is currently UNCOMPILABLE on `origin/main` because it resides in `src/` with broken `../src/contracts/*.sol` import paths and uninitialized git submodules (`lib/forge-std`, `lib/openzeppelin-contracts`); static Solidity, Trail of Bits `sharp-edges`/`insecure-defaults`, and ABI parity audits executed across all 4 production contracts (`652` LOC).
- **Primary Stack:** Solidity ^0.8.20 (OpenZeppelin v5 ERC20, ERC20Burnable, ERC20Permit, AccessControl, ReentrancyGuard, SafeERC20, MerkleProof) + Foundry (`foundry.toml`)

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-PSC-01-SECURITY-HARDEN` | **P0** | `WORLD-OF-METARANG/token-psc (atomic peers: blockchain-abi, defi-uniswap-liquidity)` | Guard `timelockAddress != msg.sender && timelockAddress.code.length > 0` in `PSCTreasury.initialize()` and `MerkleAirdrop.initializeAirdrop()`; enforce `balance == TOTAL_SUPPLY` in `PSCToken.setTreasury()`; enforce launch timestamp & `annualAmount > 0` in `PSCTreasury`; include `block.chainid` & `address(this)` in `MerkleAirdrop` leaf domain; restrict `SupplyChainModule` fee pulls via per-tx signed permit or user-initiated `payFee()`. | `forge test -vvv && slither src/ --fail-high` |
| `MR-PSC-02-FOUNDRY-ARB-ABI` | **P1** | `WORLD-OF-METARANG/token-psc (atomic peers: blockchain-abi, shared-contracts, ci-actions)` | Move `src/testPSC.t.sol` to `test/PSCTest.t.sol` with valid `../src/*.sol` imports, pin OpenZeppelin v5 & `forge-std`, remove broken `package.json.json`, update `.env.example` for Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`), normalize CRLF to LF, export compiled ABIs for all 4 contracts to `blockchain-abi`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `forge build --sizes && forge test --gas-report && ! grep -rn $'\r' src/ test/` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/token-psc`** (`REPO-031`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-0-Constitutional`** با امتیاز آمادگی **`83%`** روی کامیت پایه `60164d31087a9c49d3248d5874251ced2559107b` ممیزی شد. مجموعه قراردادهای هوشمند توکن اقتصادی اصلی **متاورس رنگ (متارنگ)** (`REPO-031`، `Paradise Supply Chain` / `PSC`) شامل سقف قطعی `200,000,000 * 1e18` در `PSCToken` (`ERC20`، `ERC20Burnable`، `ERC20Permit`)، خزانه توزیع سال اول (`20,000,000` PSC) و انتشار سالانه `10%` با زوال نمایی در `PSCTreasury`، ماژول کارمزد با `10%` توکن‌سوزی و `90%` بازگشت به خزانه در `SupplyChainModule` و ایردراپ مرکل با قفل `60` روزه و وستینگ خطی `365` روزه در `MerkleAirdrop`. ممیزی عمیق `3` یافته `HIGH` را آشکار کرد: قفل دائمی ادمین هنگام برابری `timelock == msg.sender`، ریسک قفل شدن `initialize()` بر اثر شرط تساوی دقیق موجودی و نبود گارد تاریخ راه‌اندازی، ریسک تخلیه `allowance` توسط `OPERATOR_ROLE` و انطباق `0%` با `blockchain-abi/PSCToken.abi.json`.

- **ابعاد کد منبع:** `22` فایل ردیابی‌شده، `4` ماژول غیرتست (`652` خط کد)، `1` فایل تست (`10` تست، `335` خط) و `30` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `REQUIRES_HIGH_SECURITY_AND_ABI_REMEDIATION` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `blockchain-abi, defi-uniswap-liquidity, shared-contracts, shared-sdk, ci-actions` · **گروه بله:** `5502951929`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-PSC-01` (HIGH) — `src/PSCTreasury.sol:171-175; src/MerkleAirdrop.sol:86-88`** *(منشأ کامیت: `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)*: Admin self-revocation lockout sharp-edge (`timelock == msg.sender`) and missing timelock contract check.
- **`SEC-PSC-02` (HIGH) — `src/ParadiseSupplyChain.sol:32,39-52; src/PSCTreasury.sol:139,210-253`** *(منشأ کامیت: `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)*: Two-step custody race, exact-balance `initialize()` brick, pre-launch distribution bypass & dust release edge case.
- **`SEC-PSC-03` (HIGH) — `src/SupplyChainModule.sol:62-88; blockchain-abi/PSC_ABI.json.txt`** *(منشأ کامیت: `ef0af3af | 2026-11-17 | Parsa.Rad (#10); e46f869d | 2026-06-16 | Parsa.Rad`)*: Unbounded `OPERATOR_ROLE` allowance drain surface & `0/21` ABI mismatch in `blockchain-abi`.
- **`SEC-PSC-04` (MEDIUM) — `src/testPSC.t.sol:5-8; .env.example:2-7; package.json.json:1-5; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `667277d5 | 2026-11-18 | Parsa.Rad (#13); 41217b67 | 2026-11-18 | theAwmin (#24); ef1a4ae1 | 2026-09-30 | Parsa.Rad; 60164d31 | 2026-12-17 | hosseinqadiri`)*: Uncompilable Foundry test paths, broken `package.json.json`, missing Arbitrum One `42161` config, CRLF line endings & CI queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-PSC-01-SECURITY-HARDEN` (P0):** Guard `timelockAddress != msg.sender && timelockAddress.code.length > 0` in `PSCTreasury.initialize()` and `MerkleAirdrop.initializeAirdrop()`; enforce `balance == TOTAL_SUPPLY` in `PSCToken.setTreasury()`; enforce launch timestamp & `annualAmount > 0` in `PSCTreasury`; include `block.chainid` & `address(this)` in `MerkleAirdrop` leaf domain; restrict `SupplyChainModule` fee pulls via per-tx signed permit or user-initiated `payFee()`. — دستور راستی‌آزمایی: `forge test -vvv && slither src/ --fail-high`
- **`MR-PSC-02-FOUNDRY-ARB-ABI` (P1):** Move `src/testPSC.t.sol` to `test/PSCTest.t.sol` with valid `../src/*.sol` imports, pin OpenZeppelin v5 & `forge-std`, remove broken `package.json.json`, update `.env.example` for Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`), normalize CRLF to LF, export compiled ABIs for all 4 contracts to `blockchain-abi`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `forge build --sizes && forge test --gas-report && ! grep -rn $'\r' src/ test/`

</div>
