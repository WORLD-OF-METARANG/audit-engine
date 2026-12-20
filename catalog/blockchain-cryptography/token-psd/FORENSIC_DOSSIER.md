# WORLD-OF-METARANG / `token-psd` (`REPO-032`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage8a-web3` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `fcaa2d76257dcd3ef244aad5ebcc7a37c1324963` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect, Lead Web3/Smart-Contract Auditor & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Applied Audit Frameworks:** Trail of Bits `sharp-edges` + `insecure-defaults` + Arbitrum One (`42161`) 3-Way ABI Reconciliation  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SMART-CONTRACT AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/token-psd` (`REPO-032`, `Metaverse-Rang-PSD-Governance-Token`, `MISSING_LICENSE_FILE (PSD.sol declares MIT; README cites MIT; org target AGPL-3.0-only)`) — Constitutional governance token repository for **World of MetaRang** (`REPO-032`, `PSD`), currently containing a single `343`-line Solidity monolith (`PSD.sol`) bundling 6 contracts (`ParadiasToken` with `200,000 * 1e18` cap, `LinearVesting`, `Treasury`, `SimpleDAO`, `MerkleAirdrop`, and `ParadiasSupplyChain` orchestrator). Deep Trail of Bits `sharp-edges` and Solidity forensics uncovered **2 CRITICAL production blockers**: (1) `ParadiasSupplyChain`'s constructor reverts 100% of deployments because `ParadiasToken` mints all `200,000` PSD to `initialOwner` while the constructor tries to approve/transfer from `address(this)`, permanently locks `20,000` PSD (`10%`) inside `SimpleDAO` (no withdraw), and traps ownership of all 4 sub-contracts inside `ParadiasSupplyChain` with zero proxy functions; (2) `SimpleDAO.vote()` allows 1-wei Sybil / flash-loan infinite vote multiplication (`balanceOf > 0` -> `forVotes++`, no `ERC20Votes` snapshot, no quorum, no-op `executeProposal()`). Additionally, `0` tests, `0` build files, `0` `LICENSE` file, and `0%` ABI registration exist.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-032` · `WORLD-OF-METARANG/token-psd` |
| **Science Branch** | `blockchain-cryptography` |
| **Execution Plane** | `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`) |
| **Criticality Tier** | `Tier-0-Constitutional` |
| **Audit Readiness** | **`92%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `fcaa2d76257dcd3ef244aad5ebcc7a37c1324963` |
| **Footprint** | `4` tracked files · `1` non-test modules · `343` code LOC · `0` test files (`0` cases, `0` LOC) · `24` indexed symbols |
| **Web3 & ABI Posture** | **`CRITICAL_UNDEPLOYABLE_DO_NOT_DEPLOY`** (`Arbitrum One (chainId: 42161)`) |
| **Atomic-Lock Peers** | `blockchain-abi, dao-governance, shared-contracts, shared-sdk, ci-actions` |
| **Bale Working Group** | `repo:token-psd` (`team_chat_id: 4577890990`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `PSD.sol`
- `README.md`
- `.github/workflows/metarang-core.yml`

Indexed symbols (full `24`-symbol snapshot archived in `code-graph/snapshots/repos/token-psd.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `ParadiasToken` | `contract` | `PSD.sol:14` |
| `ParadiasToken.MAX_SUPPLY` | `constant` | `PSD.sol:15` |
| `ParadiasToken.mint` | `function` | `PSD.sol:25` |
| `LinearVesting` | `contract` | `PSD.sol:32` |
| `LinearVesting.releasableAmount` | `function` | `PSD.sol:66` |
| `LinearVesting.release` | `function` | `PSD.sol:77` |
| `LinearVesting.getVestingInfo` | `function` | `PSD.sol:86` |
| `Treasury` | `contract` | `PSD.sol:99` |
| `Treasury.deposit` | `function` | `PSD.sol:119` |
| `Treasury.withdraw` | `function` | `PSD.sol:125` |
| `Treasury.setWhitelist` | `function` | `PSD.sol:133` |
| `Treasury.getBalance` | `function` | `PSD.sol:138` |
| `SimpleDAO` | `contract` | `PSD.sol:145` |
| `SimpleDAO.createProposal` | `function` | `PSD.sol:171` |
| `SimpleDAO.vote` | `function` | `PSD.sol:181` |
| `SimpleDAO.executeProposal` | `function` | `PSD.sol:197` |
| `SimpleDAO.getProposal` | `function` | `PSD.sol:206` |
| `MerkleAirdrop` | `contract` | `PSD.sol:220` |
| `MerkleAirdrop.updateMerkleRoot` | `function` | `PSD.sol:235` |
| `MerkleAirdrop.claim` | `function` | `PSD.sol:241` |
| `MerkleAirdrop.getClaimableAmount` | `function` | `PSD.sol:254` |
| `ParadiasSupplyChain` | `contract` | `PSD.sol:265` |
| `ParadiasSupplyChain.getSystemInfo` | `function` | `PSD.sol:328` |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |

### 3. Layer-3 Cross-Repository Protocol, Tokenomics & 3-Way ABI Verification

- **`psd_architecture_vs_charter`:** CRITICAL DIVERGENCE: `repo-topology` & Bale metadata describe PSD as a Soulbound Governance Token with mathematical staking logic and DAO voting power, whereas `PSD.sol` implements a plain transferable `ERC20` (`ParadiasToken`, misspelled `'Paradias Supply Chain'`) with `1`-wei = `1`-vote non-weighted `SimpleDAO` and zero staking.
- **`blockchain_abi_and_shared_contracts_parity`:** ABSENT (`0%`): No PSD ABI (`ParadiasToken`, `LinearVesting`, `Treasury`, `SimpleDAO`, `MerkleAirdrop`, `ParadiasSupplyChain`) is registered in `blockchain-abi/dist/index.json`, `shared-contracts/abis/index.json`, or `shared-sdk/src/contracts/abis.ts`.
- **`dao_governance_integration`:** UNLINKED: `SimpleDAO` in `PSD.sol:145-216` is a no-op stub disconnected from `WORLD-OF-METARANG/dao-governance` OpenZeppelin Governor / Timelock architecture.
- **`web3_security_and_abi_assessment` (`CRITICAL_UNDEPLOYABLE_DO_NOT_DEPLOY`):** CRITICAL: ParadiasSupplyChain constructor reverts deterministically, SimpleDAO is trivially exploitable via 1-wei Sybil voting, ParadiasToken allows burn-and-remint by EOA owner, and repository lacks tests, Foundry/Hardhat configs, LICENSE, and blockchain-abi entry.

### 4. Layer-4 Smart-Contract, `sharp-edges`, `insecure-defaults` & Zero-Override CI Forensics (with `git log` Attribution)

| Finding ID | Severity | File / Line Anchor | Forensic Evidence, Commit Attribution & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-PSD-01` | **CRITICAL** | `PSD.sol:280-325` | **100% un-deployable `ParadiasSupplyChain` constructor, permanently locked `20,000` PSD DAO allocation & child-contract ownership lockout** *(Commit: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)* — `ParadiasSupplyChain` constructor deploys `new ParadiasToken(initialOwner)` (minting all `200,000 * 1e18` PSD to `initialOwner`), then calls `token.approve(address(this), vestingAmount)`, `new LinearVesting(...)` (which calls `transferFrom(msg.sender, ...)` from `ParadiasSupplyChain` with `0` balance and `0` allowance — guaranteed revert!), and `token.transfer(...)` from `address(this)`. Furthermore, `token.transfer(address(dao), daoAmount)` permanently traps `20,000` PSD (`10%`) inside `SimpleDAO` (no withdrawal function exists), and all 4 sub-contracts assign `Ownable(msg.sender)` to `ParadiasSupplyChain`, which has zero admin proxy functions — permanently bricking `Treasury.setWhitelist`, `SimpleDAO.createProposal`, and `MerkleAirdrop.updateMerkleRoot`. |
| `SEC-PSD-02` | **CRITICAL** | `PSD.sol:145-216` | **`SimpleDAO` 1-wei Sybil / flash-loan infinite vote multiplication, missing `proposalId` check, zero quorum & no-op execution** *(Commit: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)* — `SimpleDAO.vote()` checks only `token.balanceOf(msg.sender) > 0` (line 186) and increments `p.forVotes++` / `p.againstVotes++` without `ERC20Votes` historical snapshots, token locking, or `proposalId` bounds validation. An attacker with `1 wei` of PSD can relay it across arbitrary newly created addresses in a single transaction to fabricate unlimited votes. `executeProposal()` enforces zero quorum and performs no on-chain state execution beyond `p.executed = true`. |
| `SEC-PSD-03` | **HIGH** | `PSD.sol:14-29, 62, 109-136, 220-261` | **Burn-and-remint inflation loop, raw `transferFrom`, single-EOA `Ownable` custody & single-hash `MerkleAirdrop` root overwrite** *(Commit: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)* — `ParadiasToken` mints `100%` of `MAX_SUPPLY` in constructor yet exposes `mint()` checking `totalSupply() + amount <= MAX_SUPPLY`, allowing the single EOA `owner` to re-mint tokens whenever holders call `burn()` (`ERC20Burnable`). `LinearVesting` constructor (line 62) uses raw `transferFrom` instead of `safeTransferFrom`; `Treasury` (line 109) and `MerkleAirdrop` (line 230) lack `_token != address(0)` checks; `MerkleAirdrop` uses single-hash `keccak256(abi.encodePacked(msg.sender, amount))` without `chainid`/`address(this)` domain separation and permits instant un-timelocked `updateMerkleRoot()`. |
| `SEC-PSD-04` | **HIGH** | `PSD.sol:1,18; README.md:6,182; .github/workflows/metarang-core.yml:34` | **Zero test suite, zero build/dependency manifest, missing `LICENSE`, misspelled token name, zero ABI registration & CI queue violation** *(Commit: `18da8dfd | 2026-07-25 | Parsa.Rad; 886bf5c9 | 2026-07-28 | Parsa.Rad; fcaa2d76 | 2026-12-17 | hosseinqadiri`)* — Repository contains only 4 tracked files with `0` unit tests (contradicting fake `Tests-Passing` badge in `README.md:6`), no `foundry.toml` or `package.json`, no `LICENSE` file (contradicting `README.md:182` and org `AGPL-3.0-only` standard), misspelled `'Paradias Supply Chain'` ERC-20 name, zero ABI entry in `blockchain-abi`, and `metarang-core.yml:34` setting `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated test files (`0` tests, `0` Foundry/Hardhat config, `0` LICENSE file) contradicting the static `Tests-Passing` badge in legacy `README.md:6`; deep static Solidity + Trail of Bits `sharp-edges`/`insecure-defaults` audit uncovered `2` CRITICAL deployment/security blockers (`SEC-PSD-01`, `SEC-PSD-02`) and `2` HIGH findings (`SEC-PSD-03`, `SEC-PSD-04`).
- **Primary Stack:** Solidity ^0.8.20 (OpenZeppelin ERC20, ERC20Burnable, Ownable, ReentrancyGuard, SafeERC20, MerkleProof) — zero build/test framework committed

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-PSD-01-CONTRACT-REWRITE` | **P0** | `WORLD-OF-METARANG/token-psd (atomic peers: dao-governance, blockchain-abi)` | Split `PSD.sol` into modular `src/` contracts under Foundry (`foundry.toml`); fix `ParadiasSupplyChain` funding & ownership handoff to Timelock/Safe (`Ownable2Step`/`AccessControl`); remove post-burn `mint()` or implement immutable cap; replace `SimpleDAO` with `ERC20Votes` snapshot-weighted Governor integration (or remove stub); enforce `SafeERC20`, zero-address checks, and double-hashed domain-separated Merkle leaves; correct spelling to `Paradise Supply Chain` / PSD charter. | `forge build --sizes && forge test -vvv && slither src/ --fail-high` |
| `MR-PSD-02-LICENSE-ABI-CI` | **P1** | `WORLD-OF-METARANG/token-psd (atomic peers: blockchain-abi, shared-contracts, ci-actions)` | Add canonical `LICENSE` (`AGPL-3.0-only`), achieve `>= 95%` Foundry branch/fuzz test coverage, publish verified PSD ABIs into `blockchain-abi` and `shared-contracts`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `forge coverage --fail-under 95 && test -s LICENSE` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی قراردادهای هوشمند (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/token-psd`** (`REPO-032`) در شاخه علمی **`blockchain-cryptography`**، لایه اجرایی **`OnChain-Web3-Arbitrum`** و سطح حیاتی **`Tier-0-Constitutional`** با امتیاز آمادگی **`92%`** روی کامیت پایه `fcaa2d76257dcd3ef244aad5ebcc7a37c1324963` ممیزی شد. مخزن توکن حاکمیتی **متاورس رنگ (متارنگ)** (`REPO-032`، `PSD`) که در وضعیت فعلی شامل یک فایل یکپارچه `343` خطی (`PSD.sol`) با ۶ قرارداد (`ParadiasToken` با سقف `200,000 * 1e18`، `LinearVesting`، `Treasury`، `SimpleDAO`، `MerkleAirdrop` و ارکستراتور `ParadiasSupplyChain`) است. کالبدشکافی عمیق سالیدیتی و تحلیل `sharp-edges` **دو آسیب‌پذیری بحرانی (`CRITICAL`)** را کشف کرد: (۱) سازنده `ParadiasSupplyChain` در ۱۰۰٪ استقرارها Revert می‌شود زیرا تمام `200,000` PSD به `initialOwner` مینت شده ولی قرارداد تلاش می‌کند از موجودی صفر `address(this)` انتقال دهد، همچنین `20,000` PSD در `SimpleDAO` برای همیشه قفل می‌شود و مالکیت ۴ قرارداد فرزند بدون هیچ تابع مدیریتی در `ParadiasSupplyChain` حبس می‌گردد؛ (۲) در `SimpleDAO.vote()` هر آدرس با `1 wei` یک رأی کامل بدون اسنپ‌شات `ERC20Votes` دریافت می‌کند (حمله سیبیل/فلش‌لون بی‌نهایت رأی) و `executeProposal()` عملاً هیچ دستوری اجرا نمی‌کند. علاوه‌براین، `0` تست، `0` پیکربندی بیلد، نبود فایل `LICENSE` و عدم ثبت `ABI` در `blockchain-abi` وجود دارد.

- **ابعاد کد منبع:** `4` فایل ردیابی‌شده، `1` ماژول غیرتست (`343` خط کد)، `0` فایل تست (`0` تست، `0` خط) و `24` نماد استخراج‌شده در `code-graph`.
- **وضعیت امنیتی Web3 و ABI:** `CRITICAL_UNDEPLOYABLE_DO_NOT_DEPLOY` (`Arbitrum One (chainId: 42161)`).
- **همسایگان قفل اتمی:** `blockchain-abi, dao-governance, shared-contracts, shared-sdk, ci-actions` · **گروه بله:** `4577890990`.

### ۲. یافته‌های کلیدی امنیتی (`sharp-edges` / `insecure-defaults`) و بدهی فنی
- **`SEC-PSD-01` (CRITICAL) — `PSD.sol:280-325`** *(منشأ کامیت: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: 100% un-deployable `ParadiasSupplyChain` constructor, permanently locked `20,000` PSD DAO allocation & child-contract ownership lockout.
- **`SEC-PSD-02` (CRITICAL) — `PSD.sol:145-216`** *(منشأ کامیت: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: `SimpleDAO` 1-wei Sybil / flash-loan infinite vote multiplication, missing `proposalId` check, zero quorum & no-op execution.
- **`SEC-PSD-03` (HIGH) — `PSD.sol:14-29, 62, 109-136, 220-261`** *(منشأ کامیت: `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: Burn-and-remint inflation loop, raw `transferFrom`, single-EOA `Ownable` custody & single-hash `MerkleAirdrop` root overwrite.
- **`SEC-PSD-04` (HIGH) — `PSD.sol:1,18; README.md:6,182; .github/workflows/metarang-core.yml:34`** *(منشأ کامیت: `18da8dfd | 2026-07-25 | Parsa.Rad; 886bf5c9 | 2026-07-28 | Parsa.Rad; fcaa2d76 | 2026-12-17 | hosseinqadiri`)*: Zero test suite, zero build/dependency manifest, missing `LICENSE`, misspelled token name, zero ABI registration & CI queue violation.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-PSD-01-CONTRACT-REWRITE` (P0):** Split `PSD.sol` into modular `src/` contracts under Foundry (`foundry.toml`); fix `ParadiasSupplyChain` funding & ownership handoff to Timelock/Safe (`Ownable2Step`/`AccessControl`); remove post-burn `mint()` or implement immutable cap; replace `SimpleDAO` with `ERC20Votes` snapshot-weighted Governor integration (or remove stub); enforce `SafeERC20`, zero-address checks, and double-hashed domain-separated Merkle leaves; correct spelling to `Paradise Supply Chain` / PSD charter. — دستور راستی‌آزمایی: `forge build --sizes && forge test -vvv && slither src/ --fail-high`
- **`MR-PSD-02-LICENSE-ABI-CI` (P1):** Add canonical `LICENSE` (`AGPL-3.0-only`), achieve `>= 95%` Foundry branch/fuzz test coverage, publish verified PSD ABIs into `blockchain-abi` and `shared-contracts`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `forge coverage --fail-under 95 && test -s LICENSE`

</div>
