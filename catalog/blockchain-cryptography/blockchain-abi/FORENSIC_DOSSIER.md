# WORLD-OF-METARANG / `blockchain-abi` (`REPO-036`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8a-web3` (`MR-README-00-INTEL-MESH` / `MR-README-01-WAVE1`)  
> **Baseline Commit SHA:** `b0b6cb5dbc642be5fe6e8b746068f88ffb883533` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/blockchain-abi` (`REPO-036`, `@world-of-metarang/blockchain-abi`, `MIT`) — Canonical Arbitrum One (`chainId: 42161`) ABI registry and deterministic SHA-256 build pipeline (`@world-of-metarang/blockchain-abi@1.1.0`, `REPO-036`) for **World of MetaRang**, normalizing `11` legacy `.abi`/`.json.txt` source artifacts into typed ESM (`dist/index.mjs`, `dist/index.d.ts`), per-contract envelopes (`dist/abis/*.abi.json`), and `dist/index.json` (`bundle_sha256 = 19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`). Three-way forensic reconciliation against `shared-contracts`, `shared-sdk`, and live Stage-8a Solidity repositories uncovered **2 HIGH parity defects**: (1) `PSCToken.abi.json` (`PSC_ABI.json.txt`) is a legacy `StepVestingWallet` ABI (`0/21` overlap with live `token-psc/src/ParadiseSupplyChain.sol`) and `UniswapV3Liquidity.abi.json` (`LqABI.json.txt`) is a Uniswap **V2** Factory ABI (`createPair`, `getPair`, `0/7` overlap with Uniswap V3 `defi-uniswap-liquidity`), while `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` are completely absent; (2) `11/11` ABI ASTs match `shared-contracts/abis/*.abi.json` identically yet `0/11` SHA-256 hashes match (`19082e23...` vs `cf221a91...`) due to compact JS `JSON.stringify` vs spaced Python `json.dumps` canonicalization drift, and `shared-sdk` omits 3 of 11 contracts (`CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`).

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-036` · `WORLD-OF-METARANG/blockchain-abi` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`declarative-schema-or-ci`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`89%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `b0b6cb5dbc642be5fe6e8b746068f88ffb883533` |
| **Footprint** | `38` tracked files · `3` non-test modules · `288` code LOC · `1` test files (`2` cases, `36` LOC) · `21` indexed symbols |
| **Web3 & ABI Posture** | **`PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `shared-contracts, shared-sdk, token-psc, token-psd, defi-uniswap-liquidity, contracts-citizen-levels, contracts-sovereign-assets, ci-actions` |
| **Bale Working Group** | `repo:blockchain-abi` (`team_chat_id: 4529250228`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `scripts/build-abi-registry.mjs`
- `dist/index.json`
- `dist/index.mjs`
- `dist/index.d.ts`
- `tests/abi-pipeline.test.mjs`
- `package.json`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `21`-symbol snapshot archived in `code-graph/snapshots/repos/blockchain-abi.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `CONTRACT_SOURCES` | `constant` | `scripts/build-abi-registry.mjs:10` |
| `sha256Hex` | `function` | `scripts/build-abi-registry.mjs:24` |
| `parseRawAbi` | `function` | `scripts/build-abi-registry.mjs:28` |
| `compileRegistry` | `function` | `scripts/build-abi-registry.mjs:38` |
| `ABI_MANIFEST` | `constant` | `dist/index.mjs:2` |
| `CONTRACT_NAMES` | `constant` | `dist/index.mjs:122` |
| `getContractManifestEntry` | `function` | `dist/index.mjs:123` |
| `AbiManifestEntry` | `interface` | `dist/index.d.ts:1` |
| `AbiRegistryManifest` | `interface` | `dist/index.d.ts:10` |
| `ABI::BatchUserStorage (7f/3e/5err)` | `abi_contract` | `dist/abis/BatchUserStorage.abi.json:1` |
| `ABI::CitizenLevelCore (1f/0e/0err)` | `abi_contract` | `dist/abis/CitizenLevelCore.abi.json:1` |
| `ABI::CitizenLevelsPele (1f/0e/0err)` | `abi_contract` | `dist/abis/CitizenLevelsPele.abi.json:1` |
| `ABI::LevelAssets1155 (23f/9e/15err)` | `abi_contract` | `dist/abis/LevelAssets1155.abi.json:1` |
| `ABI::LevelKeyNFT (24f/7e/14err)` | `abi_contract` | `dist/abis/LevelKeyNFT.abi.json:1` |
| `ABI::LevelRewardNFT (24f/7e/13err)` | `abi_contract` | `dist/abis/LevelRewardNFT.abi.json:1` |
| `ABI::LevelRewardNFTLegacy (22f/6e/12err)` | `abi_contract` | `dist/abis/LevelRewardNFTLegacy.abi.json:1` |
| `ABI::PSCToken [DRIFT: StepVestingWallet] (11f/2e/3err)` | `abi_contract` | `dist/abis/PSCToken.abi.json:1` |
| `ABI::UniswapV3Liquidity [DRIFT: UniswapV2Factory] (2f/0e/0err)` | `abi_contract` | `dist/abis/UniswapV3Liquidity.abi.json:1` |
| `ABI::UserStorage (8f/4e/5err)` | `abi_contract` | `dist/abis/UserStorage.abi.json:1` |
| `ABI::WhitelistWithLevelsAdvanced (13f/4e/8err)` | `abi_contract` | `dist/abis/WhitelistWithLevelsAdvanced.abi.json:1` |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |

### 3. Layer-3 Cross-Repository Protocol, Tokenomics & 3-Way ABI Verification

- **`shared_contracts_3way_parity`:** AST EQUAL (`11/11`) / SHA-256 DIVERGENT (`0/11`): `blockchain-abi` hashes compact `JSON.stringify(abi)` (`19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`) whereas `shared-contracts` hashes Python default spaced `json.dumps(abi)` (`cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`). Both must converge on RFC 8785 JCS or compact sorted JSON.
- **`shared_sdk_3way_parity`:** PARTIAL (`8/11`): `shared-sdk/src/contracts/abis.ts` exports `PSCTokenAbi`, `CitizenLevelCoreAbi`, `LevelKeyNFTAbi`, `LevelRewardNFTAbi`, `BatchUserStorageAbi`, `UniswapV3LiquidityAbi`, `UserStorageAbi`, `WhitelistWithLevelsAdvancedAbi`, omitting `CitizenLevelsPele`, `LevelAssets1155`, and `LevelRewardNFTLegacy` (tracked in `MR-SDK-02-ABI-CODEGEN`).
- **`live_solidity_stage8a_parity`:** BROKEN (`0%` OVERLAP): `PSCToken.abi.json` is `StepVestingWallet` (`11` functions, `0/21` match with `token-psc/src/ParadiseSupplyChain.sol`); `UniswapV3Liquidity.abi.json` is `UniswapV2Factory` (`createPair`/`getPair`, `0/7` match with `defi-uniswap-liquidity`); `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` (`ParadiasToken`) are absent; `CitizenLevelCore` (`mintLevelReward`) and `CitizenLevelsPele` (`mintLevelKey`) are 1-function stubs.
- **`web3_security_and_abi_assessment` (`PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT`):** Build & node:test pipeline passes 2/2 cleanly, but semantic ABI mismatch for PSCToken/UniswapV3Liquidity, compact-vs-spaced SHA-256 drift vs shared-contracts, and 3 missing exports in shared-sdk require coordinated cross-repo sync.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-ABI-01` | **HIGH** | `PSC_ABI.json.txt; LqABI.json.txt; dist/abis/PSCToken.abi.json; dist/abis/UniswapV3Liquidity.abi.json` | **Semantic ABI mismatch vs live Solidity contracts (`PSCToken` = `StepVestingWallet`, `UniswapV3Liquidity` = `UniswapV2Factory`, `token-psd` absent)** *(Commit: `e46f869d | 2026-06-16 | Parsa.Rad | Add files via upload; b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13)`)* — `dist/abis/PSCToken.abi.json` (`11` functions: `beneficiary`, `release`, `stepDuration`, `totalSteps`, `vestedAmount`, etc.) is a legacy `StepVestingWallet` ABI with `0/21` overlap against live `token-psc/src/ParadiseSupplyChain.sol` (`ERC20`/`ERC20Burnable`/`ERC20Permit`/`setTreasury`). `dist/abis/UniswapV3Liquidity.abi.json` (`createPair`, `getPair`) is a Uniswap V2 Factory ABI with `0/7` overlap against Uniswap V3 `defi-uniswap-liquidity`. `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` are completely absent from the registry, and `CitizenLevelCore`/`CitizenLevelsPele` are 1-function stubs. |
| `SEC-ABI-02` | **HIGH** | `scripts/build-abi-registry.mjs:46-47,76-78; dist/index.json:6 vs shared-contracts/abis/index.json:6` | **Compact vs spaced JSON SHA-256 canonicalization drift (`19082e23...` vs `cf221a91...`) across 11/11 contracts** *(Commit: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri | feat(abi): add canonical 11-contract SHA-256 ABI build pipeline (#13)`)* — All `11/11` ABI ASTs are 100% identical between `blockchain-abi/dist/abis/*.abi.json` and `shared-contracts/abis/*.abi.json`, yet `0/11` per-contract digests match (`bundle_sha256` = `19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4` vs `cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`). `build-abi-registry.mjs:46` hashes compact JS `JSON.stringify(abi)`, whereas `shared-contracts` hashed Python's default spaced `json.dumps(abi)`, breaking cross-repo cryptographic provenance verification. |
| `SEC-ABI-03` | **MEDIUM** | `dist/index.json vs shared-sdk/src/contracts/abis.ts; Pele.jason.txt` | **Downstream `shared-sdk` missing 3/11 ABIs, zero deployed Arbitrum addresses & 5 legacy CRLF `.txt` source files** *(Commit: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); e46f869d | 2026-06-16 | Parsa.Rad`)* — `shared-sdk/src/contracts/abis.ts` exports only `8/11` contracts (omitting `CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`); `dist/index.json` carries no Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`) deployment address map; and `5` root legacy ABI files (`LevelRewardNFT_ABI.json.txt`, `LqABI.json.txt`, `PSC_ABI.json.txt`, `Pele.jason.txt`, `levelABI.json.txt`) retain `CRLF` endings and typo extensions. |
| `SEC-ABI-04` | **MEDIUM** | `scripts/build-abi-registry.mjs:96-109; .github/workflows/metarang-core.yml:34` | **`--check` mode skips per-file `dist/abis/*.abi.json` & `dist/index.{mjs,d.ts}` verification + CI queue drift** *(Commit: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); 49462f5c | 2026-12-17 | hosseinqadiri`)* — `scripts/build-abi-registry.mjs:96-109` checks only `dist/index.json`'s `bundle_sha256` without verifying individual `dist/abis/*.abi.json`, `dist/index.mjs`, or `dist/index.d.ts` byte-for-byte against regenerated output; `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** `npm run lint` (`[ABI-CHECK-PASS] 11/11 contracts verified, bundle_sha256=19082e2373813c11...`) and `npm test` (`2/2` `node --test` cases passing in `140ms`); 3-way reconciliation proved `11/11` AST equality vs `0/11` SHA-256 parity against `shared-contracts` (compact JS vs spaced Python JSON serialization), `8/11` export coverage in `shared-sdk`, and `0%` semantic overlap for `PSCToken` (`StepVestingWallet`) and `UniswapV3Liquidity` (`UniswapV2Factory`) against live Solidity repos.
- **Primary Stack:** Node.js >=22 ESM (`scripts/build-abi-registry.mjs`, `dist/index.{json,mjs,d.ts}`, `node:test`) + 11 Arbitrum One (`chainId: 42161`) Contract ABIs

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-ABI-01-CANONICAL-SYNC` | **P0** | `WORLD-OF-METARANG/blockchain-abi (atomic peers: shared-contracts, shared-sdk, token-psc, token-psd, defi-uniswap-liquidity)` | Replace `PSC_ABI.json.txt` (`StepVestingWallet`) and `LqABI.json.txt` (`UniswapV2Factory`) with Foundry-compiled ABIs for `PSCToken`, `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, `PSDToken`, and Uniswap V3 `INonfungiblePositionManager`/`IUniswapV3Factory`/`IUniswapV3Pool`; standardize compact sorted RFC 8785 JSON SHA-256 across `blockchain-abi` and `shared-contracts` (`100%` hash parity); export all contracts + typed Arbitrum `42161`/`421614` address registries to `shared-sdk`. | `npm run lint && npm test && node scripts/verify-shared-contracts-parity.mjs` |
| `MR-ABI-02-DEEP-CHECK-CI` | **P1** | `WORLD-OF-METARANG/blockchain-abi (atomic peers: ci-actions)` | Extend `build-abi-registry.mjs --check` to verify every `dist/abis/*.abi.json`, `dist/index.mjs`, and `dist/index.d.ts` byte-for-byte, normalize legacy `CRLF` files to `LF`, deprecate `Pele.jason.txt` typo alias, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npm run build && npm run lint && npm test` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/blockchain-abi`** (`REPO-036`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`89%`** روی کامیت پایه `b0b6cb5dbc642be5fe6e8b746068f88ffb883533` ممیزی شد. رجیستری رسمی ABI قراردادهای هوشمند شبکه Arbitrum One (`chainId: 42161`) و پایپ‌لاین بیلد قطعی SHA-256 (`@world-of-metarang/blockchain-abi@1.1.0`، `REPO-036`) برای **متاورس رنگ (متارنگ)** که ۱۱ فایل قدیمی `.abi`/`.json.txt` را به ماژول تایپ‌دار ESM و مانیفست `dist/index.json` (`bundle_sha256 = 19082e2373813c11...`) تبدیل می‌کند. تطبیق سه‌جانبه با `shared-contracts`، `shared-sdk` و کدهای زنده سالیدیتی مرحله `stage8a-web3` دو یافته `HIGH` بحرانی را ثابت کرد: (۱) فایل `PSCToken.abi.json` در واقع ABI قرارداد قدیمی `StepVestingWallet` است (`0/21` انطباق با `PSCToken` زنده) و `UniswapV3Liquidity.abi.json` مربوط به `UniswapV2Factory` (`createPair`/`getPair`، `0/7` انطباق با V3) است، در حالی که `PSCTreasury`، `SupplyChainModule`، `MerkleAirdrop` و `token-psd` اصلاً ثبت نشده‌اند؛ (۲) هر ۱۱ AST با `shared-contracts` صددرصد برابرند اما به دلیل تفاوت سریال‌سازی فشرده JS در برابر فاصله‌دار Python، هیچ‌یک از ۱۱ هش SHA-256 یکسان نیست (`19082e23...` در برابر `cf221a91...`) و `shared-sdk` سه قرارداد را حذف کرده است.

- **ابعاد کد منبع:** `38` فایل ردیابی‌شده، `3` ماژول غیرتست (`288` خط کد)، `1` فایل تست (`2` تست، `36` خط) و `21` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `shared-contracts, shared-sdk, token-psc, token-psd, defi-uniswap-liquidity, contracts-citizen-levels, contracts-sovereign-assets, ci-actions` · **گروه بله:** `4529250228`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-ABI-01` (HIGH) — `PSC_ABI.json.txt; LqABI.json.txt; dist/abis/PSCToken.abi.json; dist/abis/UniswapV3Liquidity.abi.json`** *(منشأ کامیت: `e46f869d | 2026-06-16 | Parsa.Rad | Add files via upload; b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13)`)*: Semantic ABI mismatch vs live Solidity contracts (`PSCToken` = `StepVestingWallet`, `UniswapV3Liquidity` = `UniswapV2Factory`, `token-psd` absent).
- **`SEC-ABI-02` (HIGH) — `scripts/build-abi-registry.mjs:46-47,76-78; dist/index.json:6 vs shared-contracts/abis/index.json:6`** *(منشأ کامیت: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri | feat(abi): add canonical 11-contract SHA-256 ABI build pipeline (#13)`)*: Compact vs spaced JSON SHA-256 canonicalization drift (`19082e23...` vs `cf221a91...`) across 11/11 contracts.
- **`SEC-ABI-03` (MEDIUM) — `dist/index.json vs shared-sdk/src/contracts/abis.ts; Pele.jason.txt`** *(منشأ کامیت: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); e46f869d | 2026-06-16 | Parsa.Rad`)*: Downstream `shared-sdk` missing 3/11 ABIs, zero deployed Arbitrum addresses & 5 legacy CRLF `.txt` source files.
- **`SEC-ABI-04` (MEDIUM) — `scripts/build-abi-registry.mjs:96-109; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); 49462f5c | 2026-12-17 | hosseinqadiri`)*: `--check` mode skips per-file `dist/abis/*.abi.json` & `dist/index.{mjs,d.ts}` verification + CI queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-ABI-01-CANONICAL-SYNC` (P0):** Replace `PSC_ABI.json.txt` (`StepVestingWallet`) and `LqABI.json.txt` (`UniswapV2Factory`) with Foundry-compiled ABIs for `PSCToken`, `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, `PSDToken`, and Uniswap V3 `INonfungiblePositionManager`/`IUniswapV3Factory`/`IUniswapV3Pool`; standardize compact sorted RFC 8785 JSON SHA-256 across `blockchain-abi` and `shared-contracts` (`100%` hash parity); export all contracts + typed Arbitrum `42161`/`421614` address registries to `shared-sdk`. — دستور راستی‌آزمایی: `npm run lint && npm test && node scripts/verify-shared-contracts-parity.mjs`
- **`MR-ABI-02-DEEP-CHECK-CI` (P1):** Extend `build-abi-registry.mjs --check` to verify every `dist/abis/*.abi.json`, `dist/index.mjs`, and `dist/index.d.ts` byte-for-byte, normalize legacy `CRLF` files to `LF`, deprecate `Pele.jason.txt` typo alias, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `npm run build && npm run lint && npm test`

</div>
