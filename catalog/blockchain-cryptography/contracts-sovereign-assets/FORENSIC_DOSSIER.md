# WORLD-OF-METARANG / `contracts-sovereign-assets` (`REPO-034`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8b-web3` (`40/40 COMPLETE` · `MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `409bdce0c0269b638b48a78f3b227bca1479dc94` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + `differential-review` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/contracts-sovereign-assets` (`REPO-034`, `Metaverse-Rang-Sovereign-Assets-NFT`, `AGPL-3.0-only (root LICENSE; .sol headers declare MIT)`) — Sovereign virtual real-estate, island, tower, floor, and planetary ERC-721 NFT smart-contract monorepo for **World of MetaRang** (`REPO-034`), spanning `8` distinct ERC-721 contracts across `3` Foundry workspaces (`The Aryana Island/src/AryanaIsland.sol`, `The Middle Tower/src/MiddleTower.sol`, `The Earth NFT/src/TheEarth.sol`) and `5` standalone hierarchical ERC-721Royalty collections (`AriyanaTower`, `AriyanaF1`, `AriyanaF1U1`, `greateTunb`, `the Earth/TheEarth`). Notably, no ERC-1155 contract resides here (`LevelAssets1155.sol` lives in `contracts-citizen-levels`, and `shared-sdk` omits it). Forensic audit uncovered **1 CRITICAL & 2 HIGH defects**: (1) `SEC-SOV-01` (**CRITICAL**) — `AryanaIsland.rentIsland(uint256 _days)` checks neither `msg.value` nor existing occupancy and has zero `withdraw()` function, enabling anonymous `0 wei` lease hijacking for arbitrary duration and permanently locking any sent ETH; (2) `SEC-SOV-02` (**HIGH**) — `MiddleTower.rentFloor()` accepts `_days = 0`, traps excess `msg.value`, lacks `ReentrancyGuard`, routes rent to contract `owner()` instead of NFT `ownerOf()`, and `mintFloor()` violates CEI; (3) `SEC-SOV-03` (**HIGH**) — all 5 `^0.8.27` collections permanently bind `updateTokenURI()` and 6% ERC-2981 royalties to `immutable initialOwner`, use single-step `Ownable`, duplicate `TheEarth`, target Polygon Amoy (`80002`) instead of Arbitrum One (`42161`), and have `0/8` ABIs in `blockchain-abi`.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-034` · `WORLD-OF-METARANG/contracts-sovereign-assets` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`) |
| **Criticality Tier** | `Tier-1-Mission-Critical` |
| **Audit Readiness** | **`78%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `409bdce0c0269b638b48a78f3b227bca1479dc94` |
| **Footprint** | `1879` tracked files · `15` non-test code modules · `1471` code LOC · `3` test files (`10` cases, `220` LOC) · `31` indexed symbols |
| **Web3 & ABI Posture** | **`REQUIRES_CRITICAL_RENTAL_AND_ARB_MIGRATION`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `blockchain-abi, contracts-citizen-levels, geo-maps, shared-contracts, shared-sdk, ci-actions` |
| **Bale Working Group** | `repo:contracts-sovereign-assets` (`team_chat_id: 6398858040`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `The Aryana Island/src/AryanaIsland.sol`
- `The Middle Tower/src/MiddleTower.sol`
- `The Earth NFT/src/TheEarth.sol`
- `Ariyana tower/AriyanaTower.sol`
- `Ariyana F1/AriyanaF1.sol`
- `Ariyana F1-U1/Ariyana-floor1-u1.sol`
- `greate tunb/great Tunb.sol`
- `the Earth/The Earth.sol`
- `The Middle Tower/test/MiddleTower.t.sol`
- `The Aryana Island/foundry.toml`
- `The Middle Tower/foundry.toml`
- `The Earth NFT/foundry.toml`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `31`-symbol snapshot archived in `code-graph/snapshots/repos/contracts-sovereign-assets.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `AryanaIsland` | `contract` | `The Aryana Island/src/AryanaIsland.sol:12` |
| `AryanaIsland.initializeIsland` | `function` | `The Aryana Island/src/AryanaIsland.sol:62` |
| `AryanaIsland.connectToEarth` | `function` | `The Aryana Island/src/AryanaIsland.sol:71` |
| `AryanaIsland.registerTower` | `function` | `The Aryana Island/src/AryanaIsland.sol:81` |
| `AryanaIsland.rentIsland` | `function` | `The Aryana Island/src/AryanaIsland.sol:100` |
| `AryanaIsland.getTowerStatusForTenant` | `function` | `The Aryana Island/src/AryanaIsland.sol:112` |
| `AryanaIsland.getTotalTowers` | `function` | `The Aryana Island/src/AryanaIsland.sol:120` |
| `AryanaIsland.isIslandRented` | `function` | `The Aryana Island/src/AryanaIsland.sol:124` |
| `MiddleTower` | `contract` | `The Middle Tower/src/MiddleTower.sol:12` |
| `MiddleTower.setContractURI` | `function` | `The Middle Tower/src/MiddleTower.sol:46` |
| `MiddleTower.contractURI` | `function` | `The Middle Tower/src/MiddleTower.sol:50` |
| `MiddleTower.mintFloor` | `function` | `The Middle Tower/src/MiddleTower.sol:60` |
| `MiddleTower.updateRentalPrice` | `function` | `The Middle Tower/src/MiddleTower.sol:79` |
| `MiddleTower.rentFloor` | `function` | `The Middle Tower/src/MiddleTower.sol:90` |
| `MiddleTower.isAvailable` | `function` | `The Middle Tower/src/MiddleTower.sol:104` |
| `MiddleTower.withdraw` | `function` | `The Middle Tower/src/MiddleTower.sol:111` |
| `TheEarth (Foundry)` | `contract` | `The Earth NFT/src/TheEarth.sol:12` |
| `TheEarth.mintRegion` | `function` | `The Earth NFT/src/TheEarth.sol:26` |
| `TheEarth.getRegionDetails` | `function` | `The Earth NFT/src/TheEarth.sol:41` |
| `AriyanaTower` | `contract` | `Ariyana tower/AriyanaTower.sol:11` |
| `AriyanaF1` | `contract` | `Ariyana F1/AriyanaF1.sol:11` |
| `AriyanaF1.addCollection` | `function` | `Ariyana F1/AriyanaF1.sol:58` |
| `AriyanaF1.safeMint` | `function` | `Ariyana F1/AriyanaF1.sol:126` |
| `AriyanaF1.updateTokenURI` | `function` | `Ariyana F1/AriyanaF1.sol:161` |
| `AriyanaF1U1` | `contract` | `Ariyana F1-U1/Ariyana-floor1-u1.sol:11` |
| `greateTunb` | `contract` | `greate tunb/great Tunb.sol:11` |
| `TheEarth (Royalty)` | `contract` | `the Earth/The Earth.sol:11` |
| `MiddleTowerTest` | `test_contract` | `The Middle Tower/test/MiddleTower.t.sol:7` |
| `DeployAryana` | `script_contract` | `The Aryana Island/script/DeployAryana.s.sol:7` |
| `DeployEarth` | `script_contract` | `The Earth NFT/script/DeployEarth.s.sol:7` |
| `DeployMiddleTower` | `script_contract` | `The Middle Tower/script/DeployMiddleTower.s.sol:11` |

### 3. Layer-3 Cross-Repository Protocol, Governance Math & 3-Way ABI Verification

- **`blockchain_abi_and_shared_sdk_parity`:** BROKEN (`0/8` CONTRACTS PUBLISHED): None of the 8 ERC-721 contracts in `contracts-sovereign-assets` appear in `blockchain-abi/dist/index.json` or `shared-sdk/src/contracts/abis.ts`. Conversely, `LevelAssets1155.abi` (23 fns / 9 events / 15 errors) matches `contracts-citizen-levels/LevelAssets1155.sol` (100% parity) rather than any contract in `contracts-sovereign-assets`, yet `shared-sdk/src/contracts/abis.ts` omits `LevelAssets1155` entirely.
- **`arbitrum_one_vs_polygon_amoy_network_drift`:** MISALIGNED: All 3 Foundry deployment scripts (`DeployAryana.s.sol`, `DeployMiddleTower.s.sol`, `DeployEarth.s.sol`) and committed `broadcast/*/80002/run-*.json` receipts target Polygon Amoy Testnet (`chainId: 80002`) with hardcoded `islandAddress = 0x0476985334f93524DE24743D028e6E257498C1ef`, rather than canonical Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`).
- **`geo_maps_spatial_binding`:** PARTIAL / UNLINKED: `AryanaIsland`, `MiddleTower`, `AriyanaTower`, and `AriyanaF1` correspond to spatial parcels in `WORLD-OF-METARANG/geo-maps` (`Earh/AryanaIsland/{ArianaTower,MiddleTower}`), but on-chain `RegionDetails`/`FloorInfo` structs store unvalidated free-text strings with no deterministic link to GeoJSON parcel IDs or RFC 7946 coordinates.
- **`web3_security_and_abi_assessment` (`REQUIRES_CRITICAL_RENTAL_AND_ARB_MIGRATION`):** CRITICAL unauthenticated `0 wei` lease hijacking & permanent ETH lock in `AryanaIsland.rentIsland()`, HIGH zero-day overwrite/overpayment trap & CEI violation in `MiddleTower.sol`, HIGH immutable `initialOwner` metadata/royalty lock-in across 5 ERC-721 contracts, Polygon Amoy (`80002`) network drift instead of Arbitrum One (`42161`), misplaced `README.md` documenting `ThirteenLevelAccessKeyDeployable`, and `0/8` ABI presence in `blockchain-abi`/`shared-sdk` block production deployment.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-SOV-01` | **CRITICAL** | `The Aryana Island/src/AryanaIsland.sol:62-65,100-106` | **Unauthenticated `0 wei` island lease hijacking & permanent ETH lock (zero `withdraw()`)** *(Commit: `b050226 | 2026-05-05 | alinasirlou2020 | Final fix: cleanup embedded git and restructure as monorepo`)* — `AryanaIsland.rentIsland(uint256 _days)` is `external payable` with zero payment verification (`msg.value` completely unchecked), zero occupancy check (`block.timestamp > islandRental.expiresAt` absent), zero upper bound on `_days`, and zero `withdraw()` function in the entire contract. Any anonymous caller can invoke `rentIsland(3650000)` with `0 wei` to overwrite an active tenant and lock the island indefinitely (or trigger arithmetic overflow DoS), while any ETH sent to `rentIsland()` is permanently irrecoverable. |
| `SEC-SOV-02` | **HIGH** | `The Middle Tower/src/MiddleTower.sol:36-41,60-74,90-99,111-117` | **Zero-day rental overwrite, excess-ETH trap, missing `ReentrancyGuard`, CEI violation & misrouted rent in `MiddleTower`** *(Commit: `b050226 | 2026-05-05 | alinasirlou2020; 21dcab8 | 2026-05-06 | Ali Nasirlou`)* — `MiddleTower.rentFloor(uint256 _tokenId, uint256 _days)` omits `require(_days > 0)` (permitting `0 wei` calls with `_days = 0` to hijack `currentTenant` and emit spurious `FloorRented` events), omits refunding excess `msg.value > rentalPrice * _days`, lacks `ReentrancyGuard`, and credits all rental revenue to contract `owner()` rather than `ownerOf(_tokenId)` after NFT transfer. `mintFloor()` invokes `_safeMint(msg.sender, tokenId)` before setting `floors[tokenId]` and incrementing `nextTokenId++` (CEI violation), and the constructor does not validate `_island != address(0)`. |
| `SEC-SOV-03` | **HIGH** | `Ariyana F1/AriyanaF1.sol:22-32,152-173; Ariyana F1-U1/Ariyana-floor1-u1.sol:22-32,64-85; Ariyana tower/AriyanaTower.sol:22-32,152-173; greate tunb/great Tunb.sol:22-32,152-173; the Earth/The Earth.sol:22-32,151-172` | **Immutable EOA metadata/royalty lock-in (`onlyInitialOwner`), single-step `Ownable`, duplicate `TheEarth` & Polygon `80002` / `0/8` ABI drift** *(Commit: `4dc2a3f | 2026-06-21 | abfzlw | first commit`)* — All 5 `^0.8.27` ERC-721 collections hardcode `immutable initialOwner` with `onlyInitialOwner` gating `updateTokenURI()` and lock `_setDefaultRoyalty(_initialOwner, 600)` (6%) in the constructor with no rotation setter—so even after transferring single-step `Ownable` ownership to a Gnosis Safe, the original deployer EOA retains permanent unilateral metadata overwrite power and royalty capture. `updateTokenURI()` omits token-existence checks (`_ownerOf(tokenId) != address(0)`); two conflicting `TheEarth` contracts coexist; Foundry deployments target Polygon Amoy (`80002`) instead of Arbitrum One (`42161`); and `0/8` sovereign-asset ABIs are published in `blockchain-abi` or `shared-sdk`. |
| `SEC-SOV-04` | **MEDIUM** | `README.md:1-30; The Aryana Island/lib/ & The Middle Tower/lib/; The Earth NFT/; .github/workflows/metarang-core.yml:34` | **Misplaced `README.md`, 1,802 vendored dependency files (10 Dependabot alerts), 7/8 untested contracts, CRLF & CI queue drift** *(Commit: `f2ce89d | 2026-05-30 | Parsa.Rad; b050226 | 2026-05-05 | alinasirlou2020; 3f74c08 | 2026-05-15 | Ali Nasirlou; 409bdce | 2026-12-17 | hosseinqadiri`)* — Root `README.md` erroneously documents `ThirteenLevelAccessKeyDeployable` (from `contracts-citizen-levels`). Two vendored copies of `lib/openzeppelin-contracts` + `lib/forge-std` (`1,802` tracked files) trigger 10 open Dependabot PRs (`#44–#53`), `The Middle Tower/assets/desktop.ini` is tracked, `7/8` contracts lack unit tests, `The Earth NFT/` retains `13` CRLF files + copied `DeployAryana.s.sol` receipts, and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 1 Foundry test file (`The Middle Tower/test/MiddleTower.t.sol`, `10` `test_*` functions, `144` LOC) covers only `MiddleTower.sol`, while the other `7` sovereign-asset contracts have `0` automated tests; `forge` is not preinstalled in the audit container, so full static Solidity, Trail of Bits `sharp-edges`/`insecure-defaults`, metadata JSON (`python3 -m json.tool`), and 3-way ABI parity audits were performed across all `8` contracts (`1,471` non-vendor LOC). `1,802` vendored `lib/openzeppelin-contracts` and `lib/forge-std` files are committed directly, generating 10 open Dependabot PRs (`#44–#53`).
- **Primary Stack:** Solidity ^0.8.20 & ^0.8.27 (OpenZeppelin v5 ERC721, ERC721URIStorage, ERC721Pausable, ERC721Burnable, ERC721Royalty, Ownable) + 3 Foundry workspaces (`The Aryana Island`, `The Middle Tower`, `The Earth NFT`) + 5 Remix/standalone ERC-721 collections (`AriyanaF1`, `AriyanaF1U1`, `AriyanaTower`, `greateTunb`, `the Earth/TheEarth`)

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-SOV-01-RENTAL-ROYALTY-HARDEN` | **P0** | `WORLD-OF-METARANG/contracts-sovereign-assets (atomic peers: blockchain-abi, shared-sdk)` | Fix `AryanaIsland.rentIsland()` (enforce price, occupancy, `_days` bounds, `ReentrancyGuard`, pull-payment `withdraw()`), fix `MiddleTower` (`_days > 0`, exact payment or excess refund, CEI ordering in `mintFloor()`, `ownerOf` rent routing, `Ownable2Step`), replace `immutable initialOwner` + hardcoded 6% royalty in all 5 `^0.8.27` ERC-721 collections with `AccessControl`/`Ownable2Step` + Safe-governed royalty/URI rotation, and consolidate duplicate `TheEarth` into a single canonical Arbitrum One (`42161`) contract suite. | `forge test -vvv && slither src/ --fail-high` |
| `MR-SOV-02-MONOREPO-SUBMODULES-ABI` | **P1** | `WORLD-OF-METARANG/contracts-sovereign-assets (atomic peers: blockchain-abi, shared-contracts, shared-sdk, geo-maps, ci-actions)` | Replace 1,802 vendored `lib/` files with a unified root Foundry workspace + pinned git submodules (closing 10 Dependabot alerts), remove `desktop.ini` and stale Polygon Amoy `80002` receipts, normalize CRLF to LF, write Foundry test suites for all 8 contracts, export compiled Arbitrum One ABIs to `blockchain-abi` & `shared-sdk`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `forge build --sizes && forge test --gas-report && ! grep -rn $'\r' src/ test/` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/contracts-sovereign-assets`** (`REPO-034`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-1-Mission-Critical`** با امتیاز آمادگی **`78%`** روی کامیت پایه `409bdce0c0269b638b48a78f3b227bca1479dc94` ممیزی شد. مخزن قراردادهای هوشمند NFT دارایی‌های حاکمیتی، اراضی، جزایر و برج‌های **متاورس رنگ (متارنگ)** (`REPO-034`) شامل ۸ قرارداد ERC-721 در ۳ فضای کاری Foundry (`AryanaIsland`، `MiddleTower`، `TheEarth`) و ۵ مجموعه مستقل `ERC721Royalty` (`AriyanaTower`، `AriyanaF1`، `AriyanaF1U1`، `greateTunb`، `the Earth/TheEarth`). هیچ قرارداد ERC-1155 در این مخزن وجود ندارد (`LevelAssets1155.sol` در `contracts-citizen-levels` قرار دارد و در `shared-sdk` غایب است). ممیزی ۴ لایه **۱ یافته CRITICAL و ۲ یافته HIGH** را اثبات کرد: (۱) `SEC-SOV-01` (**CRITICAL**) — تابع `AryanaIsland.rentIsland()` هیچ بررسی برای `msg.value` و اشغال‌بودن ندارد و فاقد `withdraw()` است؛ مهاجم ناشناس با `0 wei` اجاره جزیره را تصاحب می‌کند و تمام اتر واریزی برای همیشه قفل می‌شود؛ (۲) `SEC-SOV-02` (**HIGH**) — `MiddleTower.rentFloor()` مقدار `_days = 0` را می‌پذیرد، اضافه پرداخت را برنمی‌گرداند، فاقد `ReentrancyGuard` است و `mintFloor()` الگوی CEI را نقض می‌کند؛ (۳) `SEC-SOV-03` (**HIGH**) — قفل دائمی متادیتا و رویالتی ۶٪ روی `immutable initialOwner` در ۵ قرارداد `^0.8.27`، دو نسخه متعارض `TheEarth`، استقرار روی Polygon Amoy (`80002`) به‌جای Arbitrum One (`42161`)، انطباق `0/8` در `blockchain-abi` و فایل `README.md` اشتباه.

- **ابعاد کد منبع:** `1879` فایل ردیابی‌شده، `15` ماژول غیرتست (`1471` خط کد)، `3` فایل تست (`10` تست، `220` خط) و `31` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `REQUIRES_CRITICAL_RENTAL_AND_ARB_MIGRATION` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `blockchain-abi, contracts-citizen-levels, geo-maps, shared-contracts, shared-sdk, ci-actions` · **گروه بله:** `6398858040`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-SOV-01` (CRITICAL) — `The Aryana Island/src/AryanaIsland.sol:62-65,100-106`** *(منشأ کامیت: `b050226 | 2026-05-05 | alinasirlou2020 | Final fix: cleanup embedded git and restructure as monorepo`)*: Unauthenticated `0 wei` island lease hijacking & permanent ETH lock (zero `withdraw()`).
- **`SEC-SOV-02` (HIGH) — `The Middle Tower/src/MiddleTower.sol:36-41,60-74,90-99,111-117`** *(منشأ کامیت: `b050226 | 2026-05-05 | alinasirlou2020; 21dcab8 | 2026-05-06 | Ali Nasirlou`)*: Zero-day rental overwrite, excess-ETH trap, missing `ReentrancyGuard`, CEI violation & misrouted rent in `MiddleTower`.
- **`SEC-SOV-03` (HIGH) — `Ariyana F1/AriyanaF1.sol:22-32,152-173; Ariyana F1-U1/Ariyana-floor1-u1.sol:22-32,64-85; Ariyana tower/AriyanaTower.sol:22-32,152-173; greate tunb/great Tunb.sol:22-32,152-173; the Earth/The Earth.sol:22-32,151-172`** *(منشأ کامیت: `4dc2a3f | 2026-06-21 | abfzlw | first commit`)*: Immutable EOA metadata/royalty lock-in (`onlyInitialOwner`), single-step `Ownable`, duplicate `TheEarth` & Polygon `80002` / `0/8` ABI drift.
- **`SEC-SOV-04` (MEDIUM) — `README.md:1-30; The Aryana Island/lib/ & The Middle Tower/lib/; The Earth NFT/; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `f2ce89d | 2026-05-30 | Parsa.Rad; b050226 | 2026-05-05 | alinasirlou2020; 3f74c08 | 2026-05-15 | Ali Nasirlou; 409bdce | 2026-12-17 | hosseinqadiri`)*: Misplaced `README.md`, 1,802 vendored dependency files (10 Dependabot alerts), 7/8 untested contracts, CRLF & CI queue drift.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-SOV-01-RENTAL-ROYALTY-HARDEN` (P0):** Fix `AryanaIsland.rentIsland()` (enforce price, occupancy, `_days` bounds, `ReentrancyGuard`, pull-payment `withdraw()`), fix `MiddleTower` (`_days > 0`, exact payment or excess refund, CEI ordering in `mintFloor()`, `ownerOf` rent routing, `Ownable2Step`), replace `immutable initialOwner` + hardcoded 6% royalty in all 5 `^0.8.27` ERC-721 collections with `AccessControl`/`Ownable2Step` + Safe-governed royalty/URI rotation, and consolidate duplicate `TheEarth` into a single canonical Arbitrum One (`42161`) contract suite. — دستور راستی‌آزمایی: `forge test -vvv && slither src/ --fail-high`
- **`MR-SOV-02-MONOREPO-SUBMODULES-ABI` (P1):** Replace 1,802 vendored `lib/` files with a unified root Foundry workspace + pinned git submodules (closing 10 Dependabot alerts), remove `desktop.ini` and stale Polygon Amoy `80002` receipts, normalize CRLF to LF, write Foundry test suites for all 8 contracts, export compiled Arbitrum One ABIs to `blockchain-abi` & `shared-sdk`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `forge build --sizes && forge test --gas-report && ! grep -rn $'\r' src/ test/`

</div>
