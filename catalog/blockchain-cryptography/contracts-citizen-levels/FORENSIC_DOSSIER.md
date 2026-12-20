# WORLD-OF-METARANG / `contracts-citizen-levels` (`REPO-033`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8b-web3` (`40/40 COMPLETE` · `MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `7be5e8525612dd4a166a6a148ada5d25a2b5ebb1` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + `differential-review` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/contracts-citizen-levels` (`REPO-033`, `Metaverse-Rang-Citizen-Levels`, `AGPL-3.0-only (root LICENSE; .sol headers declare MIT)`) — On-chain 13-level citizen progression, soulbound/transferable NFT key & asset suite, and `HadETasarEngine` v2.4 governance kernel for **World of MetaRang** (`REPO-033`) targeting Arbitrum One (`chainId: 42161`). Houses 14 Solidity `^0.8.24` contracts including `HadETasarEngine.sol` (`1,146` LOC, stack-safe fixed-point `SCALE = 1e6` capacity & plugin hooks), `LevelKeyNFT` (soulbound ERC-721), `LevelRewardNFT`, `LevelAssets1155` (ERC-1155 mixed soulbound/transferable assets), `UserStorage`, `BatchUserStorage`, `WhitelistWithLevelsAdvanced`, `ThirteenLevelAccess`, `ThirteenLevelAccessKeyDeployable`, `ProductionLevelSystem`, and `tokens/PSDToken.sol`. Forensic audit uncovered **3 HIGH defects**: (1) `SEC-CLV-01` — untrusted proposer-supplied `baseQuorumScaled` (`>= 1`) & `multiplierBps` (`<= 5.0x`) with zero proposal stake, self-voting allowed, `60x` lease-recharge amplification (`24h` native recharge vs `60d` lease duration), Level-0 Sybil voting, and Tier-13 capacity drift (`16,896` vs `16,369` in `dao-governance`); (2) `SEC-CLV-02` — permanent ETH lock (no `withdraw()`), ERC-721 `_safeMint` CEI reentrancy, and missing `addXP()` in `ProductionLevelSystem`, plus bijection overwrite in `WhitelistWithLevelsAdvanced.assignWallet()`; (3) `SEC-CLV-03` — `10,000x` `PSDToken` supply cap conflict (`2,000,000,000` vs `200,000` in `token-psd`) and missing ABIs for `HadETasarEngine` + 7 contracts.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-033` · `WORLD-OF-METARANG/contracts-citizen-levels` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`84%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `7be5e8525612dd4a166a6a148ada5d25a2b5ebb1` |
| **Footprint** | `34` tracked files · `23` non-test code modules · `4063` code LOC · `6` test files (`32` cases, `775` LOC) · `42` indexed symbols |
| **Web3 & ABI Posture** | **`REQUIRES_HIGH_GOVERNANCE_AND_CONTRACT_HARDENING`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `blockchain-abi, dao-governance, token-psd, shared-contracts, shared-sdk, ci-actions` |
| **Bale Working Group** | `repo:contracts-citizen-levels` (`team_chat_id: 5726846086`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `HadETasarEngine.sol`
- `LevelAssets1155.sol`
- `LevelKeyNFT.sol`
- `LevelRewardNFT.sol`
- `UserStorage.sol`
- `BatchUserStorage.sol`
- `WhitelistWithLevelsAdvanced.sol`
- `ThirteenLevelAccess.sol`
- `ThirteenLevelAccessKey_Deployable.sol`
- `ProductionLevelSystem.sol`
- `tokens/PSDToken.sol`
- `interfaces/IHadETasarPlugins.sol`
- `hardhat/hardhat.config.js`
- `scripts/deploy-core.js`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `42`-symbol snapshot archived in `code-graph/snapshots/repos/contracts-citizen-levels.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `HadETasarEngine` | `contract` | `HadETasarEngine.sol:274` |
| `HadETasarEngine.setLevelProvider` | `function` | `HadETasarEngine.sol:493` |
| `HadETasarEngine.setProposalRuleHook` | `function` | `HadETasarEngine.sol:500` |
| `HadETasarEngine.setQuorumCalculator` | `function` | `HadETasarEngine.sol:506` |
| `HadETasarEngine.setMarketModule` | `function` | `HadETasarEngine.sol:512` |
| `HadETasarEngine.setJudicialModule` | `function` | `HadETasarEngine.sol:524` |
| `HadETasarEngine.setGovernanceDelays` | `function` | `HadETasarEngine.sol:536` |
| `HadETasarEngine.marketLeaseCapacity` | `function` | `HadETasarEngine.sol:585` |
| `HadETasarEngine.marketRevokeLease` | `function` | `HadETasarEngine.sol:637` |
| `HadETasarEngine.createProposal` | `function` | `HadETasarEngine.sol:648` |
| `HadETasarEngine.createSettlementLiberationProposal` | `function` | `HadETasarEngine.sol:665` |
| `HadETasarEngine.castVote` | `function` | `HadETasarEngine.sol:682` |
| `HadETasarEngine.executeProposal` | `function` | `HadETasarEngine.sol:714` |
| `HadETasarEngine.getCurrentHadETasar` | `function` | `HadETasarEngine.sol:1126` |
| `HadETasarEngine.calculateQuadraticWeight` | `function` | `HadETasarEngine.sol:1143` |
| `BatchUserStorage` | `contract` | `BatchUserStorage.sol:6` |
| `BatchUserStorage.addUsersBatch` | `function` | `BatchUserStorage.sol:34` |
| `UserStorage` | `contract` | `UserStorage.sol:6` |
| `UserStorage.addUser` | `function` | `UserStorage.sol:48` |
| `UserStorage.addLevel` | `function` | `UserStorage.sol:74` |
| `LevelKeyNFT` | `contract` | `LevelKeyNFT.sol:7` |
| `LevelKeyNFT.mintLevelKey` | `function` | `LevelKeyNFT.sol:47` |
| `LevelRewardNFT` | `contract` | `LevelRewardNFT.sol:7` |
| `LevelRewardNFT.mintLevelReward` | `function` | `LevelRewardNFT.sol:46` |
| `LevelAssets1155` | `contract` | `LevelAssets1155.sol:7` |
| `LevelAssets1155.configureAsset` | `function` | `LevelAssets1155.sol:81` |
| `LevelAssets1155.configureDefaultAssets` | `function` | `LevelAssets1155.sol:110` |
| `LevelAssets1155.mintAsset` | `function` | `LevelAssets1155.sol:139` |
| `WhitelistWithLevelsAdvanced` | `contract` | `WhitelistWithLevelsAdvanced.sol:6` |
| `WhitelistWithLevelsAdvanced.assignWallet` | `function` | `WhitelistWithLevelsAdvanced.sol:66` |
| `WhitelistWithLevels` | `contract` | `WhitelistWithLevelsP.sol:12` |
| `ThirteenLevelAccessWithWhitelist` | `contract` | `WhitelistWithLevelsP.sol:74` |
| `MerkleWhitelist` | `contract` | `MerkleWhitelist.sol:7` |
| `ProductionLevelSystem` | `contract` | `ProductionLevelSystem.sol:10` |
| `ThirteenLevelAccess` | `contract` | `ThirteenLevelAccess.sol:14` |
| `ThirteenLevelAccessKeyDeployable` | `contract` | `ThirteenLevelAccessKey_Deployable.sol:13` |
| `PSDToken` | `contract` | `tokens/PSDToken.sol:11` |
| `ICitizenshipLevelProvider` | `interface` | `interfaces/IHadETasarPlugins.sol:4` |
| `IProposalRuleHook` | `interface` | `interfaces/IHadETasarPlugins.sol:8` |
| `IQuorumCalculator` | `interface` | `interfaces/IHadETasarPlugins.sol:45` |
| `IHadETasarMarket` | `interface` | `interfaces/IHadETasarPlugins.sol:54` |
| `IJudicialModule` | `interface` | `interfaces/IHadETasarPlugins.sol:63` |

### 3. Layer-3 Cross-Repository Protocol, Governance Math & 3-Way ABI Verification

- **`blockchain_abi_and_shared_sdk_parity`:** PARTIAL (6/14 CONTRACTS AT 100% PARITY): Exact function/event/error parity verified in `blockchain-abi/dist/abis/` for `BatchUserStorage` (7/3/5), `UserStorage` (8/4/5), `LevelKeyNFT` (24/7/14), `LevelRewardNFT` (24/7/13), `LevelAssets1155` (23/9/15), and `WhitelistWithLevelsAdvanced` (13/4/8). However, `shared-sdk/src/contracts/abis.ts` omits `LevelAssets1155` (exporting only 8/11 ABIs), `CitizenLevelCore` (`levelABI.json.txt`) and `CitizenLevelsPele` (`Pele.jason.txt`) are 1-function stubs, and `HadETasarEngine`, `ThirteenLevelAccess`, `ThirteenLevelAccessKeyDeployable`, `ProductionLevelSystem`, `MerkleWhitelist`, `WhitelistWithLevelsP`, and `tokens/PSDToken.sol` have 0 published ABIs.
- **`had_e_tasar_math_vs_dao_governance_and_core_algorithms`:** DIVERGENT: `core-algorithms/03-governance-had-e-tasar/README.md` is a 4-line Persian stub lacking formal equations (`05-governance-had-e-tasar` does not exist; directory 05 is `05-family-dynasty-minors`). `HadETasarEngine.sol:302-317` sets Tier-13 (`Dadgozar`) max capacity to `16_896 * 1e6` (`16,896` units) with linear `Math.mulDiv` weighting and no cross-tier burn/decay, whereas `dao-governance/workers/index.ts:33-47,162-181` sets Tier-13 (`Legislator`) to `16,369` (`527`-unit mismatch) and applies `burnRatio = 1 - 0.85^deltaL` plus `decayDivisor = 2^floor(deltaL/2)`.
- **`psd_tokenomics_vs_token_psd`:** CONFLICTING (10,000x CAP DRIFT): `contracts-citizen-levels/tokens/PSDToken.sol:18` declares `MAX_SUPPLY = 2_000_000_000 * 1e18` (2B PSD, RBAC `MINTER_ROLE`, zero initial mint) and is deployed by `scripts/deploy-core.js`, directly contradicting `WORLD-OF-METARANG/token-psd/PSD.sol:15` (`MAX_SUPPLY = 200_000 * 1e18`).
- **`web3_security_and_abi_assessment` (`REQUIRES_HIGH_GOVERNANCE_AND_CONTRACT_HARDENING`):** 6 of 14 production contracts (`BatchUserStorage`, `UserStorage`, `LevelKeyNFT`, `LevelRewardNFT`, `LevelAssets1155`, `WhitelistWithLevelsAdvanced`) match `blockchain-abi` with 100% function/event/error parity, while `HadETasarEngine` v2.4, `ThirteenLevelAccess`, `ProductionLevelSystem`, and `PSDToken` have 0 published ABIs. 3 HIGH defects (proposer-controlled quorum/multiplier & 60x lease inflation in `HadETasarEngine`, permanent ETH lock + ERC-721 reentrancy + unreachable XP in `ProductionLevelSystem`, and 10,000x `PSDToken` supply conflict vs `token-psd`) block mainnet launch.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-CLV-01` | **HIGH** | `HadETasarEngine.sol:316,585-635,648-686,745-776,1013-1030,1049-1076` | **Proposer-controlled quorum/multiplier bypass, self-voting, 60x lease-recharge amplification & Tier-13 drift** *(Commit: `2641ef3 | 2026-12-06 | Parsa.Rad | fix: HadETasarEngine.sol (#41)`)* — `createProposal()` accepts untrusted `baseQuorumScaled` (as low as `1` = `0.000001` units when `quorumCalculator == address(0)`) and `multiplierBps` (up to `50_000` = `5.0x`) with zero proposal stake, and `castVote()` permits proposers to vote on their own proposals and allows Level-0 guests (`1 * SCALE` every 24h) unlimited Sybil voting. In `marketLeaseCapacity()`, deducting leased capacity from `lessor` immediately triggers a 24h native recharge (`RECHARGE_CYCLE_SECONDS = 86_400`) while the lessee holds the lease up to `MAX_LEASE_DURATION = 60 days` (up to `60x` voting-power inflation per lessor). `_recordVote()` omits cross-tier burn/decay and ignores `calculateQuadraticWeight()`, and `_tierMaxCapacity[13]` (`16,896`) diverges from `dao-governance` (`16,369`). |
| `SEC-CLV-02` | **HIGH** | `ProductionLevelSystem.sol:56-97; WhitelistWithLevelsAdvanced.sol:66-78; LevelAssets1155.sol:139-166` | **Permanent ETH lock, ERC-721 CEI reentrancy & stranded XP in `ProductionLevelSystem`; wallet overwrite in `WhitelistWithLevelsAdvanced`** *(Commit: `2966a9b | 2026-11-18 | Parsa.Rad | citizen level contract Add files via upload (#6)`)* — `ProductionLevelSystem.buyNextLevelKeyAndAdvance()` collects ETH (`payable`) with zero `withdraw()` function (locking all funds permanently), performs external `rewardNFT.mintLevelReward(msg.sender, nextLevel)` (`_safeMint` callback) before mutating `p.level`/`p.step` without `nonReentrant` (CEI reentrancy), and lacks any `addXP()` function (stranding all users at `WELCOME_XP = 50`). `WhitelistWithLevelsAdvanced.assignWallet()` never checks `usersByWallet[wallet].wallet != address(0)`, allowing a second user ID to overwrite an existing wallet mapping. `LevelAssets1155.mintAsset()` allows `amount == 0` mints and ignores `config.claimAmount`, while `configureAsset()` can retroactively flip `Transferable` assets to `Soulbound`. |
| `SEC-CLV-03` | **HIGH** | `tokens/PSDToken.sol:18 vs token-psd/PSD.sol:15; blockchain-abi/dist/index.json; shared-sdk/src/contracts/abis.ts` | **10,000x `PSDToken` supply cap conflict vs `token-psd` & missing ABIs for `HadETasarEngine` + 7 contracts** *(Commit: `f36f2ae | 2026-11-28 | Parsa.Rad | Create PSDToken.sol (#16); 2966a9b | 2026-11-18 | Parsa.Rad`)* — `tokens/PSDToken.sol:18` sets `MAX_SUPPLY = 2_000_000_000 * 1e18` (2B PSD), conflicting `10,000x` with canonical `token-psd/PSD.sol:15` (`200_000 * 1e18`). Meanwhile, only `6/14` production contracts have matching ABIs in `blockchain-abi` (`BatchUserStorage`, `UserStorage`, `LevelKeyNFT`, `LevelRewardNFT`, `LevelAssets1155`, `WhitelistWithLevelsAdvanced`), `shared-sdk` omits `LevelAssets1155`, `CitizenLevelCore`/`CitizenLevelsPele` remain 1-function stubs, and `HadETasarEngine` v2.4 has zero published ABI. |
| `SEC-CLV-04` | **MEDIUM** | `HadETasarEngine.sol:1065; hardhat/hardhat.config.js; Root (missing package.json); .github/workflows/metarang-core.yml:34` | **Inline static-analysis suppression comment, unrunnable Hardhat suite, 12 CRLF contracts & CI queue drift** *(Commit: `2641ef3 | 2026-12-06 | Parsa.Rad; c6369be | 2026-11-28 | Parsa.Rad; 7be5e85 | 2026-12-17 | hosseinqadiri`)* — `HadETasarEngine.sol:1065` contains a banned inline Slither divide-before-multiply suppression comment violating `ci-actions@v2` Zero-Override rules; missing root `package.json`/`package-lock.json` and misplaced `hardhat/hardhat.config.js` prevent CI execution of all 5 test suites (`775` LOC); all `12` root `.sol` files retain `CRLF` endings and `SPDX-License-Identifier: MIT` vs root `AGPL-3.0`; and `.github/workflows/metarang-core.yml:34` declares `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 5 automated JS/Solidity test suites (`test/HadETasarEngine.CoreAndPlugins.test.js`, `test/PSDToken.test.js`, `testHadETasarEngine.test.js`, `mocks/test/citizenship-mocks.test.js`, `testPSCSystem.t.sol`; `775` LOC) plus `test/Slither.sh` exist on `origin/main`, but cannot execute in a clean clone because root `package.json`, `package-lock.json`, and root `hardhat.config.js` are missing (only `hardhat/hardhat.config.js` is present). Local `node --check` passes on `scripts/deploy-core.js`, `scripts/deploy-liquidity-v3.js`, and `hardhat/hardhat.config.js`; 4-layer Solidity, Trail of Bits `sharp-edges`/`insecure-defaults`, and 3-way ABI parity audits completed across all 14 production contracts (`4,063` non-test LOC).
- **Primary Stack:** Solidity ^0.8.24 (Standalone OpenZeppelin v5-compatible AccessControl/Pausable/ReentrancyGuard/Ownable2Step/ERC721/ERC1155) + Hardhat (`hardhat/hardhat.config.js` Arbitrum One `42161` / Arbitrum Sepolia `421614`) + Ethers v6 deployment scripts

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-CLV-01-GOVERNANCE-HARDEN` | **P0** | `WORLD-OF-METARANG/contracts-citizen-levels (atomic peers: dao-governance, core-algorithms)` | Enforce minimum protocol quorum floor & admin-controlled multipliers in `HadETasarEngine.sol`, block proposer self-voting & Level-0 Sybil voting, track locked leased capacity against lessor recharge to eliminate 60x inflation, reconcile Tier-13 capacity (`16,896` vs `16,369`) across `HadETasarEngine`/`dao-governance`/`core-algorithms`, and remove the inline Slither suppression comment at line 1065. | `npx hardhat test test/HadETasarEngine.CoreAndPlugins.test.js && slither HadETasarEngine.sol --fail-high` |
| `MR-CLV-02-LEVELS-CEI-ABI` | **P1** | `WORLD-OF-METARANG/contracts-citizen-levels (atomic peers: blockchain-abi, shared-sdk, token-psd, ci-actions)` | Deprecate or fix `ProductionLevelSystem.sol` (add `nonReentrant`, CEI ordering, `withdraw()`, `addXP()`), guard duplicate wallet assignment in `WhitelistWithLevelsAdvanced.assignWallet()`, resolve `tokens/PSDToken.sol` vs `token-psd/PSD.sol` supply cap authority, add root `package.json`/`hardhat.config.js`, normalize 12 CRLF `.sol` files to LF, publish `HadETasarEngine` + `ThirteenLevelAccess` ABIs to `blockchain-abi` & `LevelAssets1155` to `shared-sdk`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npx hardhat compile && npx hardhat test && ! grep -rn $'\r' *.sol interfaces/ tokens/` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/contracts-citizen-levels`** (`REPO-033`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`84%`** روی کامیت پایه `7be5e8525612dd4a166a6a148ada5d25a2b5ebb1` ممیزی شد. مجموعه قراردادهای هوشمند سطوح ۱۳ گانه شهروندی، کلیدهای Soulbound/NFT، دارایی‌های `LevelAssets1155` و هسته حاکمیتی `HadETasarEngine` نسخه ۲.۴ برای **متاورس رنگ (متارنگ)** (`REPO-033`) روی شبکه Arbitrum One (`chainId: 42161`). این مخزن ۱۴ قرارداد Solidity `^0.8.24` شامل `HadETasarEngine.sol` (`1,146` خط کد با مقیاس نقطه ثابت `1e6`)، `LevelKeyNFT`، `LevelRewardNFT`، `LevelAssets1155`، `UserStorage`، `BatchUserStorage`، `WhitelistWithLevelsAdvanced`، `ThirteenLevelAccess`، `ProductionLevelSystem` و `tokens/PSDToken.sol` را در بر می‌گیرد. ممیزی ۴ لایه **۳ یافته HIGH** را اثبات کرد: (۱) `SEC-CLV-01` — امکان تعیین نصاب `baseQuorumScaled=1` و ضریب `5.0x` توسط پیشنهاددهنده بدون وثیقه، مجاز بودن رأی به پیشنهاد خود، تورم ۶۰ برابری اجاره ظرفیت (`24h` شارژ در برابر `60d` اجاره)، رأی سیبیل سطح ۰ و انحراف ظرفیت سطح ۱۳ (`16,896` در برابر `16,369` در `dao-governance`)؛ (۲) `SEC-CLV-02` — قفل دائمی اتر (نبود `withdraw`)، بازورودپذیری ERC-721 و نبود `addXP` در `ProductionLevelSystem` و بازنویسی مپینگ کیف‌پول در `WhitelistWithLevelsAdvanced`؛ (۳) `SEC-CLV-03` — تعارض ۱۰٬۰۰۰ برابری سقف `PSDToken` (`2B` در برابر `200K` در `token-psd`) و نبود ABI برای `HadETasarEngine`.

- **ابعاد کد منبع:** `34` فایل ردیابی‌شده، `23` ماژول غیرتست (`4063` خط کد)، `6` فایل تست (`32` تست، `775` خط) و `42` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `REQUIRES_HIGH_GOVERNANCE_AND_CONTRACT_HARDENING` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `blockchain-abi, dao-governance, token-psd, shared-contracts, shared-sdk, ci-actions` · **گروه بله:** `5726846086`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-CLV-01` (HIGH) — `HadETasarEngine.sol:316,585-635,648-686,745-776,1013-1030,1049-1076`** *(منشأ کامیت: `2641ef3 | 2026-12-06 | Parsa.Rad | fix: HadETasarEngine.sol (#41)`)*: Proposer-controlled quorum/multiplier bypass, self-voting, 60x lease-recharge amplification & Tier-13 drift.
- **`SEC-CLV-02` (HIGH) — `ProductionLevelSystem.sol:56-97; WhitelistWithLevelsAdvanced.sol:66-78; LevelAssets1155.sol:139-166`** *(منشأ کامیت: `2966a9b | 2026-11-18 | Parsa.Rad | citizen level contract Add files via upload (#6)`)*: Permanent ETH lock, ERC-721 CEI reentrancy & stranded XP in `ProductionLevelSystem`; wallet overwrite in `WhitelistWithLevelsAdvanced`.
- **`SEC-CLV-03` (HIGH) — `tokens/PSDToken.sol:18 vs token-psd/PSD.sol:15; blockchain-abi/dist/index.json; shared-sdk/src/contracts/abis.ts`** *(منشأ کامیت: `f36f2ae | 2026-11-28 | Parsa.Rad | Create PSDToken.sol (#16); 2966a9b | 2026-11-18 | Parsa.Rad`)*: 10,000x `PSDToken` supply cap conflict vs `token-psd` & missing ABIs for `HadETasarEngine` + 7 contracts.
- **`SEC-CLV-04` (MEDIUM) — `HadETasarEngine.sol:1065; hardhat/hardhat.config.js; Root (missing package.json); .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `2641ef3 | 2026-12-06 | Parsa.Rad; c6369be | 2026-11-28 | Parsa.Rad; 7be5e85 | 2026-12-17 | hosseinqadiri`)*: Inline static-analysis suppression comment, unrunnable Hardhat suite, 12 CRLF contracts & CI queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-CLV-01-GOVERNANCE-HARDEN` (P0):** Enforce minimum protocol quorum floor & admin-controlled multipliers in `HadETasarEngine.sol`, block proposer self-voting & Level-0 Sybil voting, track locked leased capacity against lessor recharge to eliminate 60x inflation, reconcile Tier-13 capacity (`16,896` vs `16,369`) across `HadETasarEngine`/`dao-governance`/`core-algorithms`, and remove the inline Slither suppression comment at line 1065. — دستور راستی‌آزمایی: `npx hardhat test test/HadETasarEngine.CoreAndPlugins.test.js && slither HadETasarEngine.sol --fail-high`
- **`MR-CLV-02-LEVELS-CEI-ABI` (P1):** Deprecate or fix `ProductionLevelSystem.sol` (add `nonReentrant`, CEI ordering, `withdraw()`, `addXP()`), guard duplicate wallet assignment in `WhitelistWithLevelsAdvanced.assignWallet()`, resolve `tokens/PSDToken.sol` vs `token-psd/PSD.sol` supply cap authority, add root `package.json`/`hardhat.config.js`, normalize 12 CRLF `.sol` files to LF, publish `HadETasarEngine` + `ThirteenLevelAccess` ABIs to `blockchain-abi` & `LevelAssets1155` to `shared-sdk`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `npx hardhat compile && npx hardhat test && ! grep -rn $'\r' *.sol interfaces/ tokens/`

</div>
