# WORLD-OF-METARANG / `shared-sdk` (`REPO-007`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Pilot Stage:** `stage0-pilot` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `361c05761616fe150fbbd6cc7e2d6eb4ede317b6` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/shared-sdk` (published as `@world-of-metarang/shared-sdk`, version `1.0.0`, license `AGPL-3.0-only`) is the canonical TypeScript runtime SDK bridging declarative ecosystem contracts (`WORLD-OF-METARANG/shared-contracts`, `WORLD-OF-METARANG/blockchain-abi`, `WORLD-OF-METARANG/i18n-engine`) to browser portals (`web-nextjs`, `app-reactjs`), identity flows (`sso-core` / `accounts.irpsc.com`), and Edge/MCP runtimes (`ai-mcp-server`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-007` · `WORLD-OF-METARANG/shared-sdk` | `audit-engine/catalog/index-40-repos.json` |
| **NPM Package & Version** | `@world-of-metarang/shared-sdk` · `1.0.0` (`type: "module"`) | `package.json` |
| **Dimension 1 — Science Branch** | `frontend-engineering` (DNA local label: `shared-client-runtime-sdk`) | `catalog/index-40-repos.json`, `metarang.dna.json` |
| **Dimension 2 — Execution Plane** | `Web-Portal-SSR-SPA` (DNA deployment plane: `declarative-schema-or-ci`) | `catalog/index-40-repos.json`, `metarang.dna.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` (`tier-1-core-runtime`) | `catalog/index-40-repos.json`, `metarang.dna.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`93%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `361c05761616fe150fbbd6cc7e2d6eb4ede317b6` | `git rev-parse origin/main` |
| **License & Ownership** | `GNU AGPL-3.0` (`AGPL-3.0-only`) · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **TypeScript Source Files** | **12** `.ts` files (`5` barrel entrypoints + `7` implementation modules) | AST scan of `src/**/*.ts` |
| **Source Code Size (LOC)** | **3,292** TypeScript LOC (`3,474` total code LOC incl. `scripts/` & `tests/`) | `wc -l` / AST line counter |
| **Automated Scripts & Tests** | **1** sync/codegen script (`77` LOC) · **1** test suite (`105` LOC, **5** test cases) | `scripts/sync-contracts.mjs`, `tests/sdk.test.mjs` |
| **Exported TypeScript Symbols** | **47** public symbols across 5 ESM subpath entrypoints | AST export extraction |
| **Runtime Dependencies** | `@wagmi/core@^2.16.0`, `viem@^2.22.0`, `wagmi@^2.14.0` (dev: `typescript@^5.7.2`) | `package.json` |
| **Target Scale & Statelessness** | `100M+` concurrent ecosystem citizens · 100% stateless client runtime | `metarang.dna.json` |
| **Task-Hub Roadmap Link** | `EP-02-SDK` (blocked pending contract parity & hardening) | `audit-engine/catalog/index-40-repos.json` |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

The package compiles strictly (`"strict": true`, `target: "ES2022"`, `module: "NodeNext"`, `moduleResolution: "NodeNext"`, `declaration: true`, `declarationMap: true`, `sourceMap: true`) from `src/` into `dist/` and exposes **5 ESM subpath exports** in `package.json`: `.`, `./contracts`, `./web3`, `./sso`, and `./i18n`.

| File Path | LOC | Subpath Export | Exported Symbols (`47` Total) | Technical Responsibility & Runtime Mechanics |
| :--- | :---: | :--- | :--- | :--- |
| `src/index.ts` | 4 | `.` | Re-exports all 4 sub-barrels (`./contracts/index.js`, `./web3/index.js`, `./sso/index.js`, `./i18n/index.js`) | Root barrel entrypoint aggregating all 47 symbols. |
| `src/contracts/index.ts` | 2 | `./contracts` | Re-exports `./abis.js` and `./canonicalAuth.js` | Contracts domain barrel. |
| `src/contracts/abis.ts` | 2,817 | `./contracts` | `ARBITRUM_ONE_CHAIN_ID` (`42161`), `ARBITRUM_SEPOLIA_CHAIN_ID` (`421614`), `PSCTokenAbi`, `CitizenLevelCoreAbi`, `LevelKeyNFTAbi`, `LevelRewardNFTAbi`, `BatchUserStorageAbi`, `UniswapV3LiquidityAbi`, `UserStorageAbi`, `WhitelistWithLevelsAdvancedAbi`, `MetarangContractAbis`, `MetarangContractName` (`12` symbols) | Strongly-typed `as const` Arbitrum JSON ABIs enabling compile-time `viem` ABI inference. Accounts for **85.6%** of all TypeScript LOC in the repo. |
| `src/contracts/canonicalAuth.ts` | 27 | `./contracts` | `CitizenIdentityRef`, `StandardStatus`, `VerifyAccessTokenRequest`, `VerifyAccessTokenResponse`, `isValidCitizenId()` (`5` symbols) | TypeScript mirror of `shared-contracts/proto/canonical/v1/auth_bridge.proto` & `common.proto`. Validates Citizen-ID via `/^HM-\d{4,10}$/i` on trimmed input. |
| `src/web3/index.ts` | 3 | `./web3` | Re-exports `./transports.js`, `./wagmiConfig.js`, `./accountAbstraction.js` | Web3 runtime domain barrel. |
| `src/web3/transports.ts` | 70 | `./web3` | `HyperscaleRpcOptions`, `DEFAULT_ARBITRUM_ONE_RPCS`, `DEFAULT_ARBITRUM_SEPOLIA_RPCS`, `createArbitrumFallbackTransport()`, `createMetarangPublicClient()`, `MetarangContractAddresses` (`6` symbols) | Builds `viem` multi-RPC `fallback()` transports over `http()` (batch multicall enabled by default, `10_000ms` timeout, `retryCount: 2`, `rank: false`) and `PublicClient` instances (`pollingInterval: 4_000ms`) for Arbitrum One (`42161`) and Arbitrum Sepolia (`421614`). |
| `src/web3/wagmiConfig.ts` | 50 | `./web3` | `MetarangWagmiConfigOptions`, `createMetarangBrowserWagmiConfig()` (`2` symbols) | Creates SSR-safe `@wagmi/core` v2 `Config` using `createStorage()` (`window.localStorage` in browser, `noopStorage` on SSR/Edge), `injected({ shimDisconnect: true })`, EIP-6963 `multiInjectedProviderDiscovery: true`, and Arbitrum fallback transports. Private keys remain strictly inside the citizen's browser wallet. |
| `src/web3/accountAbstraction.ts` | 48 | `./web3` | `SmartAccountConfig`, `ScopedSessionKeyGrant`, `ENTRYPOINT_V07_ADDRESS` (`0x0000000071727De22E5E9d8BAf0edAc6f37da032`), `createDefaultSmartAccountConfig()`, `isSessionKeyActive()`, `UserOperationCall` (`6` symbols) | ERC-4337 v0.7 & EIP-7702 readiness types and guards for future Paymaster-sponsored gas and scoped 3D metaverse session keys. Validates HTTPS scheme on `bundlerRpcUrl` and checks `expiresAtUnix > nowUnix && allowedContracts.length > 0 && maxGasSpendWei >= 0n`. |
| `src/sso/index.ts` | 1 | `./sso` | Re-exports `./timeTunnelClient.js` | SSO authentication domain barrel. |
| `src/sso/timeTunnelClient.ts` | 154 | `./sso` | `TIME_TUNNEL_DEFAULT_ISSUER` (`https://accounts.irpsc.com`), `TimeTunnelOAuthConfig`, `PkceChallengePair`, `TimeTunnelTokenSet`, `generatePkceChallenge()`, `TimeTunnelSsoClient` (methods: `buildAuthorizationUrl()`, `exchangeAuthorizationCode()`) (`6` symbols) | Universal zero-dependency OAuth 2.1 + RFC 7636 PKCE (`S256`) client built on standard `globalThis.crypto` (`getRandomValues` + `subtle.digest("SHA-256")`) and a custom RFC 4648 base64url encoder (`base64UrlEncode`). Runs identically across Browsers, Next.js Edge Runtime, and Cloudflare Workers (`/mcp`). |
| `src/i18n/index.ts` | 1 | `./i18n` | Re-exports `./locales.js` | Internationalization domain barrel. |
| `src/i18n/locales.ts` | 115 | `./i18n` | `LocaleCode`, `LocaleDescriptor`, `SUPPORTED_LOCALES`, `DEFAULT_LOCALE` (`"fa"`), `I18N_BUNDLE_SHA256`, `ABI_BUNDLE_SHA256`, `LOCALE_REGISTRY`, `isSupportedLocale()`, `isRtlLocale()`, `getLocaleMetadata()` (`10` symbols) | Frozen 7-locale registry (`fa`, `en`, `ar`, `ru`, `zh`, `tr`, `ja`) with BCP-47 tags, RTL flags (`fa`, `ar`), SVG flag paths, 1,819 keys/locale, and cryptographic SHA-256 bundle digests auto-generated by `scripts/sync-contracts.mjs`. |
| `scripts/sync-contracts.mjs` | 77 | *(build tool)* | CLI generator (`npm run sync:contracts`) | Reads sibling `../shared-contracts/abis/index.json` and `../shared-contracts/i18n/locales-manifest.json`, asserts `total_contracts === 11` and `total_locales === 7`, and regenerates `src/i18n/locales.ts` + `src/i18n/index.ts`. Gracefully verifies committed files in standalone CI checkouts. |
| `tests/sdk.test.mjs` | 105 | *(test suite)* | 5 `node:test` cases against compiled `dist/` | Validates ABI presence, Citizen-ID regex, `viem`/`wagmi` initialization, ERC-4337 config/session key, Time-Tunnel PKCE + mock token exchange, and 7-locale registry + SHA-256 digests. |

---

### 3. Cross-Repository Contract Mesh & Blast-Radius Topology

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Upstream["Upstream Constitutional Contract Sources (Tier-0)"]
        ABI["blockchain-abi\n(11 Legacy ABI Sources)"]
        I18N["i18n-engine\n(registry/locales.json · 7 Locales)"]
        SC["shared-contracts\n(11 Normalized ABIs + Protobuf + i18n Manifest)"]
        SSO["sso-core\n(accounts.irpsc.com · OAuth 2.1 Time-Tunnel)"]
    end

    subgraph CoreSDK["Target Runtime SDK (Tier-1 · REPO-007)"]
        SDK["@world-of-metarang/shared-sdk\n./contracts · ./web3 · ./sso · ./i18n"]
    end

    subgraph Consumers["Downstream Atomic-Lock Consumers"]
        WEB["web-nextjs\n(SSR Portal · wagmi + SSO + i18n)"]
        APP["app-reactjs\n(SPA Metaverse UI · wagmi + ABIs)"]
        MCP["ai-mcp-server\n(Cloudflare Worker · Edge PKCE SSO)"]
        ARB["Arbitrum One (42161) &\nArbitrum Sepolia (421614) RPC Mesh"]
    end

    ABI -->|"normalized into 11 .abi.json"| SC
    I18N -->|"7-locale canonical schema"| SC
    SC -->|"sync-contracts.mjs (SHA-256 verified)"| SDK
    SSO -.->|"OAuth 2.1 /oauth/authorize & /oauth/token"| SDK
    SDK -->|"ESM subpath imports"| WEB
    SDK -->|"ESM subpath imports"| APP
    SDK -->|"Edge Web Crypto SSO"| MCP
    SDK -->|"viem Multi-RPC fallback + Multicall"| ARB
```

#### 3.2 Time-Tunnel OAuth 2.1 + Web3 Signing Sequence Flow

```mermaid
sequenceDiagram
    autonumber
    actor Citizen as Citizen Browser / Edge App (web-nextjs / app-reactjs)
    participant SDK as shared-sdk (./sso + ./web3 + ./contracts)
    participant Wallet as EIP-6963 Browser Wallet (wagmi v2)
    participant SSO as sso-core (accounts.irpsc.com)
    participant Arb as Arbitrum One Multi-RPC Fallback (42161)

    Citizen->>SDK: generatePkceChallenge()
    SDK-->>Citizen: { codeVerifier (32B), codeChallenge (S256), state (16B) }
    Citizen->>SDK: timeTunnelClient.buildAuthorizationUrl(pkce)
    SDK-->>Citizen: https://accounts.irpsc.com/oauth/authorize?...&code_challenge_method=S256
    Citizen->>SSO: User authenticates & approves scopes (openid profile citizen:read)
    SSO-->>Citizen: Redirect with ?code=...&state=...
    Citizen->>SDK: exchangeAuthorizationCode(code, codeVerifier)
    SDK->>SSO: POST /oauth/token (application/x-www-form-urlencoded)
    SSO-->>SDK: { access_token, refresh_token, expires_in, citizen_id: "HM-2000001", sub }
    SDK->>SDK: isValidCitizenId(citizen_id)
    SDK-->>Citizen: TimeTunnelTokenSet { accessToken, citizen: { citizenId, userUuid } }
    Citizen->>SDK: createMetarangBrowserWagmiConfig({ ssr: true })
    SDK->>Wallet: EIP-6963 multi-injected discovery + localStorage hydration
    Citizen->>SDK: createMetarangPublicClient(42161) + PSCTokenAbi / CitizenLevelCoreAbi
    SDK->>Arb: Batched eth_call Multicall (arb1 -> publicnode -> 1rpc fallback)
    Arb-->>Citizen: Typed on-chain Citizen Level & PSC balance state
```

#### 3.3 Forensic Cross-Repo Contract Verification Matrix

| Upstream Source | Verified Digest / Count | `shared-sdk` Implementation State | Parity Verdict |
| :--- | :--- | :--- | :--- |
| `shared-contracts/i18n/locales-manifest.json` | `7` locales · `1,819` keys/locale · `bundle_sha256: dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9` | `src/i18n/locales.ts` exports exact `I18N_BUNDLE_SHA256`, all 7 locales, and identical per-locale SHA-256 digests | **100% SYNCHRONIZED** |
| `i18n-engine/registry/locales.json` | `7` locales (`fa` default, `fa`/`ar` RTL, `en`/`ru`/`zh`/`tr`/`ja` LTR), BCP-47 & flag paths | Exact match with `LOCALE_REGISTRY`, `DEFAULT_LOCALE`, `SUPPORTED_LOCALES`, `isRtlLocale()` | **100% SYNCHRONIZED** |
| `shared-contracts/abis/index.json` & `blockchain-abi/*` | **`11`** normalized Arbitrum One ABIs (`bundle_sha256: cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`) | `ABI_BUNDLE_SHA256` matches, **BUT `src/contracts/abis.ts` exports only `8` ABIs**. Missing **3** contracts: `CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`. Furthermore, `scripts/sync-contracts.mjs` validates `total_contracts === 11` but **never regenerates `src/contracts/abis.ts`**. | **DRIFT DETECTED (High Severity)** |
| `shared-contracts/proto/canonical/v1/auth_bridge.proto` & `common.proto` | 2 RPCs (`VerifyAccessToken`, `IntrospectCitizenSession`) + 7 messages (`PaginationRequest`, `CitizenIdentityRef`, `StandardStatus`, `VerifyAccessTokenRequest/Response`, `IntrospectCitizenSessionRequest/Response`) | `src/contracts/canonicalAuth.ts` mirrors 4 messages; **omits** `IntrospectCitizenSessionRequest`, `IntrospectCitizenSessionResponse`, and `PaginationRequest`. | **PARTIAL DRIFT (Medium Severity)** |
| `MetarangContractAddresses` (`src/web3/transports.ts`) | 8 exported ABIs (11 upstream) | Defines optional address slots for only 4 contracts (`PSCToken`, `CitizenLevelCore`, `LevelKeyNFT`, `BatchUserStorage`). | **INCOMPLETE TYPING (Low-Medium)** |

**Atomic-Lock Blast Radius (`metarang.dna.json`):** Any breaking export or ABI change in `shared-sdk` directly impacts **5 atomic-lock peers** (`shared-contracts`, `sso-core`, `app-reactjs`, `web-nextjs`, `ai-mcp-server`) and indirectly affects `sso-web`, `shop-3d-web`, and `faqhub-web`.

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

#### 4.1 Critical & High-Priority Security Findings

| Finding ID | Severity | Component / Line | Forensic Observation | Remediation Mandate |
| :--- | :---: | :--- | :--- | :--- |
| **SEC-SDK-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:55` | `security-gate` passes `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` (single curly braces instead of `${{ secrets.GEMINI_API_KEY }}`). GitHub Actions interprets this as a literal string rather than a secret expression, breaking AI security red-team authentication. | Fix syntax to `${{ secrets.GEMINI_API_KEY }}` via a governed CI sync PR. |
| **SEC-SDK-02** | **HIGH** | `.github/workflows/metarang-core.yml:37` | `ai-spec-gate` declares `needs: [governance]` instead of `needs: [governance, security-gate]`, violating `ci-actions@v2` Sequential AI Queueing invariant and risking concurrent Gemini `429` collisions with `agent-redteam`. Also top-level `permissions` grants broad `write` across all jobs. | Update to `needs: [governance, security-gate]` and scope `permissions` per job. |
| **SEC-SDK-03** | **HIGH** | `src/sso/timeTunnelClient.ts:110-112` | `buildAuthorizationUrl()` applies caller-supplied `extraParams` *after* setting OAuth 2.1 security parameters (`response_type`, `client_id`, `redirect_uri`, `state`, `code_challenge`, `code_challenge_method`). Unsanitized `extraParams` can silently downgrade `code_challenge_method` or hijack `redirect_uri`/`state`. | Apply `extraParams` *first* or blocklist/reject reserved OAuth 2.1 parameter keys. |
| **SEC-SDK-04** | **MEDIUM** | `src/sso/timeTunnelClient.ts:91-99, 129-152` | (a) Constructor does not enforce HTTPS on `issuerUrl`/`redirectUri` (except `localhost` dev allowlist); (b) `exchangeAuthorizationCode()` has no `AbortSignal.timeout`, does not validate that `raw.access_token` is a non-empty string (returns `""`), hardcodes `tokenType: "Bearer"` without checking `raw.token_type`, and lacks constant-time CSRF `state` verification + refresh/revocation helpers. | Validate `https:` via `new URL()`, require non-empty `access_token`, add timeout (`10_000ms`), expose `verifyOAuthState()` and `refreshAccessToken()`. |
| **SEC-SDK-05** | **MEDIUM** | `src/web3/accountAbstraction.ts:25-42` | `createDefaultSmartAccountConfig()` checks `bundlerRpcUrl.startsWith("https://")` via prefix matching (bypassable by malformed URLs) and never validates `paymasterRpcUrl`. `isSessionKeyActive()` accepts `maxGasSpendWei === 0n`, zero-address `sessionPublicKey`, and unvalidated `citizenId`. | Parse URLs with `new URL()` enforcing `protocol === "https:"` on both URLs; reject `0x000...000` addresses and validate `isValidCitizenId(grant.citizenId)`. |
| **SEC-SDK-06** | **LOW** | `src/contracts/canonicalAuth.ts:25-27` | `isValidCitizenId()` uses `/^HM-\d{4,10}$/i`, accepting lowercase `hm-2000001` while `timeTunnelClient.ts:143` preserves un-trimmed/lowercase `raw.citizen_id`. | Introduce `normalizeCitizenId()` returning trimmed uppercase `HM-XXXX` and enforce canonical casing. |

#### 4.2 Cryptography & Supply-Chain Posture

- **PKCE Cryptography (Strong):** `generatePkceChallenge()` generates `32` bytes (`256` bits of entropy → `43`-char base64url `codeVerifier`, meeting RFC 7636 §4.1 range `43..128`) and `16` bytes (`128` bits of entropy → `22`-char `state`) via CSPRNG `globalThis.crypto.getRandomValues`, hashed with `SHA-256` via `crypto.subtle.digest` — zero Node-only `crypto` imports, 100% Web Crypto compliant.
- **Key Custody (Strong):** `createMetarangBrowserWagmiConfig()` restricts connectors to browser-injected EIP-6963 providers (`injected({ shimDisconnect: true })`) with zero private-key handling in SDK code or server memory.
- **Supply-Chain Controls:** `.github/CODEOWNERS` hard-locks `*`, `/.github/`, `package.json`, and `package-lock.json` to `@hosseinqadiri`. `package.json` enforces `overrides` for transitive security patches (`ws@^8.23.0`, `decode-uri-component@^0.5.1`, `uuid@^13.0.1`, `zod@^4.6.6`). No inline scanner suppressions (`nosemgrep`, `gitleaks:allow`) exist anywhere in the codebase.

---

### 5. Hyperscale Performance (1M+ Concurrent Citizens), Test Coverage Gaps & Technical Debt

#### 5.1 Hyperscale Bottlenecks (1M–100M+ Concurrent Citizens)

1. **RPC Thundering-Herd Risk (`src/web3/transports.ts:46`):** `fallback(..., { rank: false, retryCount })` disables `viem`'s latency/stability ranking and routes **100%** of initial browser traffic to `DEFAULT_ARBITRUM_ONE_RPCS[0]` (`https://arb1.arbitrum.io/rpc`), a public Sequencer endpoint with strict per-IP and global rate limits. Under 1M+ concurrent citizens, every client will first stall/429 on `arb1.arbitrum.io` before failing over to `publicnode` or `1rpc`. *Recommendation:* Support opt-in edge-cached MetaRang RPC gateways first, enable configurable `rank` health scoring or jittered primary selection, and add Retry-After/circuit-breaker backoff.
2. **Polling Amplification (`src/web3/transports.ts:61`):** Default `pollingInterval: 4_000ms` multiplied across 1M open browser tabs produces `250,000` `eth_blockNumber` / filter RPC calls per second if consumers attach block watchers. Recommend documenting WebSocket/SSE event fan-out via `core-microservices` (`websocket-gateway`) and raising default HTTP polling interval for passive portals.
3. **Tree-Shaking & Bundle Payload (`src/contracts/abis.ts` + `package.json`):** `abis.ts` is **2,817 LOC** (~88 KB raw source). Because `package.json` omits `"sideEffects": false`, bundlers in `web-nextjs` and `app-reactjs` that import from the root `@world-of-metarang/shared-sdk` barrel risk retaining unused ABIs and `viem`/`@wagmi/core` modules in client chunks.
4. **Unused React-Coupled Dependency (`package.json:47`):** `wagmi@^2.14.0` is listed in `dependencies` alongside `@wagmi/core@^2.16.0`, yet `src/` **never imports `wagmi`**! Because `wagmi` expects React peer dependencies (`react`, `@tanstack/react-query`), non-React consumers (`ai-mcp-server`, Cloudflare Workers, Node CLI tooling) inherit unnecessary install warnings and dependency graph weight.

#### 5.2 Test Coverage Gaps (`tests/sdk.test.mjs` — 5 Tests / 105 LOC)

The current test suite verifies only happy paths and does not collect code coverage metrics (`c8` / `node --experimental-test-coverage`). Untested code branches include:
- `TimeTunnelSsoClient` constructor missing `clientId` or `redirectUri` error throw, trailing-slash `issuerUrl` normalization, custom `scopes`, and `extraParams` merge behavior.
- `exchangeAuthorizationCode()` non-2xx HTTP error throw, missing `citizen_id` / invalid `citizen_id` handling, and `refreshToken` / `scope` parsing.
- `createDefaultSmartAccountConfig()` non-HTTPS `bundlerRpcUrl` rejection and `paymasterRpcUrl` propagation.
- `isSessionKeyActive()` expired timestamp, empty `allowedContracts`, negative `maxGasSpendWei`, and custom `nowUnix` parameter.
- `createMetarangBrowserWagmiConfig()` default mainnet-only branch (`enableTestnet: false`) and `createArbitrumFallbackTransport()` Sepolia (`421614`) + custom RPC arrays.
- `getLocaleMetadata()` error throw on unsupported locale codes.
- `scripts/sync-contracts.mjs` standalone vs monorepo execution paths.

#### 5.3 Technical Debt Ledger

- **TD-01:** `scripts/sync-contracts.mjs` omits codegen for `src/contracts/abis.ts`, leaving 3 upstream ABIs (`CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`) out of sync.
- **TD-02:** Unused `wagmi@^2.14.0` runtime dependency in `package.json` + missing `"sideEffects": false` + missing `"engines": { "node": ">=20.0.0" }`.
- **TD-03:** `README.md` on `main` (9 lines) still says "39-repository" instead of the current **40-repository** audited organization (`audit-engine` `REPO-040` added) and omits `./i18n` in its module list.
- **TD-04:** `metarang.dna.json` (`science_branch: "shared-client-runtime-sdk"`) diverges from `audit-engine/catalog/index-40-repos.json` (`science_branch: "frontend-engineering"`).

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SDK-01-CI-GATE-FIX` | `EP-02-SDK` | Fix `.github/workflows/metarang-core.yml` line 55 (`${{ secrets.GEMINI_API_KEY }}`), add `needs: [governance, security-gate]` on `ai-spec-gate`, and tighten per-job `permissions`. | Restores 100% `ci-actions@v2` Zero-Override compliance. |
| **P0** | `MR-SDK-02-ABI-CODEGEN` | `EP-02-SDK` | Upgrade `scripts/sync-contracts.mjs` to auto-generate `src/contracts/abis.ts` for all **11** `shared-contracts` ABIs (adding `CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`) and expand `MetarangContractAddresses`. | Eliminates 3-contract ABI drift across all Web3 frontends. |
| **P1** | `MR-SDK-03-SSO-HARDENING` | `EP-02-SDK` | Prevent `extraParams` from overwriting OAuth 2.1/PKCE params, enforce `new URL()` HTTPS validation on `issuerUrl`/`redirectUri`/`paymasterRpcUrl`, add `AbortSignal.timeout`, `verifyOAuthState()`, `refreshAccessToken()`, and `IntrospectCitizenSession` proto types. | Hardens Time-Tunnel SSO & ERC-4337 against parameter injection and hung requests. |
| **P1** | `MR-SDK-04-HYPERSCALE-BUNDLE` | `EP-02-SDK` | Remove unused `wagmi` dependency (keep `@wagmi/core` + `viem`), add `"sideEffects": false`, add configurable RPC `rank` / edge-gateway routing, and split ABI exports for granular tree-shaking. | Cuts frontend bundle overhead & removes public-RPC thundering herd at 1M+ CCU. |
| **P2** | `MR-SDK-05-COVERAGE-95` | `EP-02-SDK` | Expand `tests/sdk.test.mjs` with full negative-path, mock-RPC, and Edge-runtime tests using `node --test --experimental-test-coverage` enforcing `>= 95%` branch coverage. | Elevates audit readiness from `93%` to `99%+`. |
| **P3** | `MR-SDK-06-AA-EXECUTION` | `EP-02-SDK` | Implement full ERC-4337 v0.7 `UserOperation` builder and EIP-7702 Paymaster sponsor client bindings for gasless 3D metaverse citizen onboarding. | Unlocks zero-gas citizen onboarding in `web-nextjs` & `app-reactjs`. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/shared-sdk`** (پکیج رسمی `@world-of-metarang/shared-sdk` نسخه `1.0.0` با مجوز `GNU AGPL-3.0`) کتابخانه زمان‌اجرای تایپ‌اسکریپت مرجع در **متاورس رنگ (متارنگ)** است که قراردادهای اکوسیستم (`shared-contracts`، `blockchain-abi`، `i18n-engine`) را به پورتال‌های وب (`web-nextjs`، `app-reactjs`)، جریان **احراز هویت یکپارچه تونل زمان (SSO)** در `sso-core` و ورکرهای لبه (`ai-mcp-server`) متصل می‌کند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-007` · `WORLD-OF-METARANG/shared-sdk` | `audit-engine/catalog/index-40-repos.json` |
| **پکیج NPM و ماژول** | `@world-of-metarang/shared-sdk` · نسخه `1.0.0` (`ESM / type: module`) | `package.json` |
| **بُعد ۱ — شاخه علمی** | `frontend-engineering` (برچسب محلی DNA: `shared-client-runtime-sdk`) | `catalog/index-40-repos.json` و `metarang.dna.json` |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Web-Portal-SSR-SPA` (صفحه استقرار DNA: `declarative-schema-or-ci`) | `catalog/index-40-repos.json` و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-1-Mission-Critical` (`tier-1-core-runtime`) | `catalog/index-40-repos.json` و `metarang.dna.json` |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`93%`** | کاتالوگ مرجع `audit-engine` |
| **هش کامیت پایه (`main`)** | `361c05761616fe150fbbd6cc7e2d6eb4ede317b6` | `git rev-parse origin/main` |
| **مجوز و مالکیت کد** | `AGPL-3.0-only` · مالک سراسری `@hosseinqadiri` | `LICENSE` و `.github/CODEOWNERS` |
| **تعداد فایل‌های منبع TypeScript** | **۱۲** فایل `.ts` (`۵` فایل نقطه ورود Barrel + `۷` ماژول پیاده‌سازی) | تحلیل AST شاخه `src/**/*.ts` |
| **حجم کد منبع (LOC)** | **۳٬۲۹۲** خط TypeScript (`۳٬۴۷۴` خط کل کد با احتساب اسکریپت و تست) | شمارش دقیق خطوط فایل‌ها |
| **اسکریپت و مجموعه تست** | **۱** اسکریپت همگام‌سازی (`۷۷` خط) · **۱** فایل تست (`۱۰۵` خط، **۵** آزمون واحد) | `scripts/sync-contracts.mjs` و `tests/sdk.test.mjs` |
| **نمادهای عمومی صادرشده (Symbols)** | **۴۷** نماد تایپ‌شده در ۵ نقطه ورود زیرمسیر (`subpath exports`) | استخراج مستقیم AST |
| **وابستگی‌های زمان اجرا** | `@wagmi/core@^2.16.0`، `viem@^2.22.0`، `wagmi@^2.14.0` (توسعه: `typescript@^5.7.2`) | `package.json` |
| **مقیاس هدف و وضعیت‌پذیری** | `100M+` شهروند همزمان · زمان‌اجرای کاملاً بی‌حالت (`Stateless`) | `metarang.dna.json` |
| **وضعیت نقشه راه در Task-Hub** | `EP-02-SDK` (نیازمند رفع ناهماهنگی ABI و سخت‌سازی امنیتی) | `audit-engine/catalog/index-40-repos.json` |

---

### ۲. کالبدشکافی ماژول‌به‌ماژول کد منبع و نمادهای صادرشده

کل کدبیس با حالت سخت‌گیرانه (`strict: true`، `ES2022`، `NodeNext`) کامپایل شده و ۵ زیرمسیر `.`، `./contracts`، `./web3`، `./sso` و `./i18n` را صادر می‌کند:

| مسیر فایل | خطوط (LOC) | زیرمسیر | نمادهای صادرشده (مجموع ۴۷ نماد) | مسئولیت فنی و سازوکار اجرایی |
| :--- | :---: | :--- | :--- | :--- |
| `src/index.ts` | ۴ | `.` | بازصادرسازی ۴ زیربشکه `contracts`، `web3`، `sso` و `i18n` | نقطه ورود ریشه شامل تمام ۴۷ نماد کتابخانه. |
| `src/contracts/index.ts` | ۲ | `./contracts` | بازصادرسازی `abis.js` و `canonicalAuth.js` | بشکه تجمیعی ماژول قراردادها. |
| `src/contracts/abis.ts` | ۲٬۸۱۷ | `./contracts` | `ARBITRUM_ONE_CHAIN_ID` (`42161`)، `ARBITRUM_SEPOLIA_CHAIN_ID` (`421614`)، `PSCTokenAbi`، `CitizenLevelCoreAbi`، `LevelKeyNFTAbi`، `LevelRewardNFTAbi`، `BatchUserStorageAbi`، `UniswapV3LiquidityAbi`، `UserStorageAbi`، `WhitelistWithLevelsAdvancedAbi`، `MetarangContractAbis`، `MetarangContractName` (**۱۲** نماد) | تعریف ABIهای قراردادهای هوشمند آربیتروم با `as const` جهت استنتاج دقیق تایپ‌ها در `viem`. معادل **۸۵٫۶٪** کل کد TypeScript مخزن است. |
| `src/contracts/canonicalAuth.ts` | ۲۷ | `./contracts` | `CitizenIdentityRef`، `StandardStatus`، `VerifyAccessTokenRequest`، `VerifyAccessTokenResponse`، `isValidCitizenId()` (**۵** نماد) | آینه تایپ‌اسکریپتی فایل‌های `auth_bridge.proto` و `common.proto`. اعتبارسنجی شناسه شهروندی با الگوی `/^HM-\d{4,10}$/i`. |
| `src/web3/index.ts` | ۳ | `./web3` | بازصادرسازی `transports.js`، `wagmiConfig.js`، `accountAbstraction.js` | بشکه تجمیعی ماژول Web3. |
| `src/web3/transports.ts` | ۷۰ | `./web3` | `HyperscaleRpcOptions`، `DEFAULT_ARBITRUM_ONE_RPCS`، `DEFAULT_ARBITRUM_SEPOLIA_RPCS`، `createArbitrumFallbackTransport()`، `createMetarangPublicClient()`، `MetarangContractAddresses` (**۶** نماد) | ساخت انتقال‌دهنده `fallback()` چندنقطه‌ای `viem` روی `http()` با تجمیع `batch` مالتی‌کال، مهلت `10_000ms`، `retryCount: 2` و `rank: false` به همراه `PublicClient` با فاصله نظرسنجی `4_000ms`. |
| `src/web3/wagmiConfig.ts` | ۵۰ | `./web3` | `MetarangWagmiConfigOptions`، `createMetarangBrowserWagmiConfig()` (**۲** نماد) | پیکربندی سازگار با SSR برای `@wagmi/core` نسخه ۲ با `localStorage` در مرورگر و `noopStorage` در سرور، کشف خودکار کیف‌پول‌های `EIP-6963` و حفظ ۱۰۰٪ کلیدهای خصوصی در مرورگر شهروند. |
| `src/web3/accountAbstraction.ts` | ۴۸ | `./web3` | `SmartAccountConfig`، `ScopedSessionKeyGrant`، `ENTRYPOINT_V07_ADDRESS` (`0x0000000071727De22E5E9d8BAf0edAc6f37da032`)، `createDefaultSmartAccountConfig()`، `isSessionKeyActive()`، `UserOperationCall` (**۶** نماد) | زیرساخت آمادگی `ERC-4337 v0.7` و `EIP-7702` برای تراکنش‌های بدون کارمزد (Paymaster) و کلیدهای نشست محدود در دنیای سه‌بعدی. |
| `src/sso/index.ts` | ۱ | `./sso` | بازصادرسازی `timeTunnelClient.js` | بشکه تجمیعی ماژول احراز هویت. |
| `src/sso/timeTunnelClient.ts` | ۱۵۴ | `./sso` | `TIME_TUNNEL_DEFAULT_ISSUER` (`https://accounts.irpsc.com`)، `TimeTunnelOAuthConfig`، `PkceChallengePair`، `TimeTunnelTokenSet`، `generatePkceChallenge()`، `TimeTunnelSsoClient` (متدهای `buildAuthorizationUrl` و `exchangeAuthorizationCode`) (**۶** نماد) | کلاینت جامع OAuth 2.1 + PKCE (`S256`) منطبق با RFC 7636 با تکیه بر Web Crypto API بدون وابستگی به Node.js (قابل اجرا در مرورگر، Next.js Edge و Cloudflare Workers). |
| `src/i18n/index.ts` | ۱ | `./i18n` | بازصادرسازی `locales.js` | بشکه تجمیعی چندزبانگی. |
| `src/i18n/locales.ts` | ۱۱۵ | `./i18n` | `LocaleCode`، `LocaleDescriptor`، `SUPPORTED_LOCALES`، `DEFAULT_LOCALE` (`"fa"`)، `I18N_BUNDLE_SHA256`، `ABI_BUNDLE_SHA256`، `LOCALE_REGISTRY`، `isSupportedLocale()`، `isRtlLocale()`، `getLocaleMetadata()` (**۱۰** نماد) | رجیستری قفل‌شده (`Object.freeze`) برای ۷ زبان رسمی (`fa, en, ar, ru, zh, tr, ja`) با ۱٬۸۱۹ کلید در هر زبان و هش‌های SHA-256 یکپارچگی. |
| `scripts/sync-contracts.mjs` | ۷۷ | *(ابزار بیلد)* | تولیدکننده خودکار `npm run sync:contracts` | بررسی `11` قرارداد و `7` زبان از `shared-contracts` و بازتولید `src/i18n/locales.ts` با حفظ سازگاری اجرای مستقل در CI. |
| `tests/sdk.test.mjs` | ۱۰۵ | *(تست)* | ۵ آزمون واحد `node:test` روی خروجی `dist/` | آزمون مسیرهای موفق ABI، شناسه شهروندی، `viem`/`wagmi`، `ERC-4337`، PKCE/SSO و رجیستری ۷ زبان. |

---

### ۳. شبکه قراردادهای بین‌مخزنی و توپولوژی شعاع انفجار (Blast-Radius)

انطباق مستقیم فایل‌های کد با مخازن بالادستی (`shared-contracts`، `blockchain-abi`، `i18n-engine`، `sso-core`) و مصرف‌کنندگان قفل‌شده (`web-nextjs`، `app-reactjs`، `ai-mcp-server`) نتایج زیر را آشکار کرد:

- **تطابق ۱۰۰٪ چندزبانگی (`i18n-engine` و `shared-contracts`):** هش تجمیعی `I18N_BUNDLE_SHA256` (`dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9`)، زبان پیش‌فرض `fa`، جهت راست‌به‌چپ برای `fa` و `ar`، و هش SHA-256 هر ۷ زبان با `۱٬۸۱۹` کلید کاملاً منطبق هستند.
- **انحراف بحرانی ABI (`۱۱` قرارداد در برابر `۸` قرارداد):** مخزن `shared-contracts/abis/index.json` (تجمیع‌شده از ۱۱ فایل `blockchain-abi`) دقیقاً **۱۱** قرارداد هوشمند آربیتروم دارد (`bundle_sha256: cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`). اسکریپت `scripts/sync-contracts.mjs` مقدار `total_contracts === 11` را بررسی می‌کند، اما **فایل `src/contracts/abis.ts` را بازتولید نمی‌کند**؛ در نتیجه ۳ قرارداد `CitizenLevelsPele`، `LevelAssets1155` و `LevelRewardNFTLegacy` در `shared-sdk` غایب هستند.
- **انحراف جزئی قرارداد gRPC/Protobuf (`auth_bridge.proto`):** فایل `src/contracts/canonicalAuth.ts` پیام‌های `IntrospectCitizenSessionRequest`، `IntrospectCitizenSessionResponse` و `PaginationRequest` را پیاده‌سازی نکرده است.
- **ناقص بودن نقشه آدرس‌ها:** اینترفیس `MetarangContractAddresses` تنها ۴ قرارداد از ۸ (یا ۱۱) قرارداد را پوشش می‌دهد.
- **شعاع انفجار (`Atomic-Lock Peers`):** هر تغییر ناسازگار در خروجی‌های `shared-sdk` مستقیماً ۵ همتای قفل‌شده (`shared-contracts`، `sso-core`، `app-reactjs`، `web-nextjs`، `ai-mcp-server`) را متأثر می‌کند. (دیاگرام‌های `mermaid` معماری و توالی احراز هویت در بخش اول ارائه شده‌اند.)

---

### ۴. ممیزی امنیت، رمزنگاری، زنجیره تأمین و دروازه‌های چهارگانه `ci-actions@v2`

ممیزی امنیتی مبتنی بر کد، ۶ یافته عملیاتی را شناسایی کرده است:

1. **خطای بحرانی در ورک‌فلو (`SEC-SDK-01` — بحرانی):** در خط ۵۵ فایل `.github/workflows/metarang-core.yml` عبارت `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` با یک جفت آکولاد نوشته شده است (به‌جای `${{ secrets.GEMINI_API_KEY }}`). این نقص سبب ارسال رشته متنی ثابت به‌جای کلید محرمانه به دروازه `security-gate` می‌شود.
2. **نقض صف‌بندی متوالی هوش مصنوعی (`SEC-SDK-02` — بالا):** در خط ۳۷ همین ورک‌فلو، شغل `ai-spec-gate` تنها `needs: [governance]` دارد و وابستگی به `security-gate` را تعریف نکرده است که ناقض استاندارد **دروازه‌های چهارگانه بدون استثنای `ci-actions@v2`** است و ریسک خطای همزمانی `429` در API جمینای را ایجاد می‌کند. علاوه بر این، سطح دسترسی `permissions` در ریشه به شکل گسترده (`write`) اعمال شده است.
3. **ریسک بازنویسی پارامترهای OAuth 2.1 (`SEC-SDK-03` — بالا):** در `TimeTunnelSsoClient.buildAuthorizationUrl()` پارامترهای `extraParams` پس از تنظیم `code_challenge`، `code_challenge_method`، `redirect_uri` و `state` اعمال می‌شوند و امکان بازنویسی پارامترهای امنیتی PKCE وجود دارد.
4. **کمبود سخت‌سازی تبادل توکن (`SEC-SDK-04` — متوسط):** سازنده `TimeTunnelSsoClient` پروتکل `https://` را روی `issuerUrl` و `redirectUri` اجباری نمی‌کند؛ متد `exchangeAuthorizationCode()` فاقد `AbortSignal.timeout`، اعتبارسنجی غیرخالی بودن `access_token`، بررسی `state` با زمان ثابت، و متدهای تمدید (`refresh_token`) یا ابطال توکن است.
5. **نقص اعتبارسنجی در Account Abstraction (`SEC-SDK-05` — متوسط):** تابع `createDefaultSmartAccountConfig()` تنها پیشوند `https://` را روی `bundlerRpcUrl` بررسی می‌کند و `paymasterRpcUrl` را اعتبارسنجی نمی‌کند. تابع `isSessionKeyActive()` مقدار `maxGasSpendWei === 0n` و آدرس صفر یا `citizenId` نامعتبر را رد نمی‌کند.
6. **عادی‌سازی شناسه شهروندی (`SEC-SDK-06` — پایین):** تابع `isValidCitizenId()` حروف کوچک `hm-` را می‌پذیرد اما مقدار را به فرم استاندارد حروف بزرگ (`HM-...`) نرمال‌سازی نمی‌کند.

**نقاط قوت امنیتی و زنجیره تأمین:** تولید تصادفی PKCE (`32` بایت آنتروپی `codeVerifier` و `16` بایت `state`) کاملاً مبتنی بر `Web Crypto API` است؛ کلیدهای خصوصی کاربر هرگز از کیف‌پول مرورگر خارج نمی‌شوند؛ فایل `.github/CODEOWNERS` تمام فایل‌های حساس را به `@hosseinqadiri` قفل کرده؛ و در `package.json` پچ‌های امنیتی `overrides` (`ws`, `decode-uri-component`, `uuid`, `zod`) فعال هستند و هیچ استثنای غیرمجاز اسکنر (`nosemgrep` / `gitleaks:allow`) در کد وجود ندارد.

---

### ۵. ارزیابی کارایی فرا‌مقیاس (+۱ میلیون شهروند همزمان)، شکاف تست و بدهی فنی

- **گلوگاه هجوم درخواست به RPC عمومی (`Thundering Herd`):** در `src/web3/transports.ts` گزینه `rank: false` در `fallback()` باعث می‌شود ۱۰۰٪ ترافیک اولیه میلیون‌ها شهروند به نخستین نود عمومی (`https://arb1.arbitrum.io/rpc`) اصابت کند و پیش از انتقال به نودهای جایگزین با محدودیت نرخ (`429`) مواجه شود.
- **تشدید ترافیک Polling:** بازه `pollingInterval: 4_000ms` در مقیاس ۱ میلیون تب باز معادل `250,000` درخواست در ثانیه به RPC است و باید با معماری Push از طریق `websocket-gateway` ترکیب شود.
- **حجم باندل و Tree-Shaking:** فایل `abis.ts` (`۲٬۸۱۷` خط) بدون تعریف `"sideEffects": false` در `package.json` خطر افزایش حجم باندل کلاینت در `web-nextjs` و `app-reactjs` را ایجاد می‌کند.
- **وابستگی بلااستفاده `wagmi`:** پکیج `wagmi@^2.14.0` در `dependencies` ثبت شده اما هیچ‌جا در `src/` ایمپورت نشده است (تنها `@wagmi/core` استفاده شده) و موجب تحمیل وابستگی همتا به React روی کلاینت‌های غیرری‌اکتی مانند `ai-mcp-server` می‌شود.
- **شکاف پوشش تست:** فایل `tests/sdk.test.mjs` تنها ۵ آزمون مسیر موفق دارد و هیچ آزمون مسیر خطا (خطای HTTP در OAuth، عدم HTTPS در Bundler، انقضای کلید نشست، لوکال نامعتبر، یا شاخه پیش‌فرض Mainnet در Wagmi) و هیچ گیت پوشش کد (`>= 95%`) تعریف نشده است.
- **بدهی فنی مستندات و DNA:** فایل `README.md` شاخه `main` همچنان به «۳۹ مخزن» (به‌جای ۴۰ مخزن) اشاره داشت، زیرمسیر `./i18n` را معرفی نکرده بود، و مقدار `science_branch` در `metarang.dna.json` با کاتالوگ `audit-engine` همسان‌سازی نشده است.

---

### ۶. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SDK-01-CI-GATE-FIX` | `EP-02-SDK` | اصلاح خط ۵۵ ورک‌فلو (`${{ secrets.GEMINI_API_KEY }}`)، افزودن `needs: [governance, security-gate]` به `ai-spec-gate` و محدودسازی `permissions` به سطح هر Job. | برقراری ۱۰۰٪ انطباق با دروازه‌های `ci-actions@v2`. |
| **P0** | `MR-SDK-02-ABI-CODEGEN` | `EP-02-SDK` | ارتقای `scripts/sync-contracts.mjs` جهت تولید خودکار `src/contracts/abis.ts` برای تمام **۱۱** قرارداد `shared-contracts` (افزودن `CitizenLevelsPele`، `LevelAssets1155` و `LevelRewardNFTLegacy`) و تکمیل `MetarangContractAddresses`. | حذف کامل انحراف قراردادهای هوشمند در کل فرانت‌اند. |
| **P1** | `MR-SDK-03-SSO-HARDENING` | `EP-02-SDK` | مسدودسازی بازنویسی پارامترهای PKCE توسط `extraParams`، اعتبارسنجی کامل `new URL()` و HTTPS، افزودن `AbortSignal.timeout`، `verifyOAuthState()`، `refreshAccessToken()` و تایپ‌های `IntrospectCitizenSession`. | سخت‌سازی کامل احراز هویت تونل زمان و Account Abstraction. |
| **P1** | `MR-SDK-04-HYPERSCALE-BUNDLE` | `EP-02-SDK` | حذف وابستگی بلااستفاده `wagmi`، افزودن `"sideEffects": false`، فعال‌سازی رتبه‌بندی هوشمند RPC / دروازه لبه و جداسازی درختی ABIها. | کاهش حجم باندل و حذف گلوگاه RPC در مقیاس +۱ میلیون کاربر. |
| **P2** | `MR-SDK-05-COVERAGE-95` | `EP-02-SDK` | توسعه تست‌های منفی، شبیه‌سازی RPC و اجرای `node --test --experimental-test-coverage` با آستانه حداقل `95%` پوشش شاخه. | ارتقای امتیاز آمادگی بازرسی از `93%` به بالای `99%` و ثبت در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی**. |
| **P3** | `MR-SDK-06-AA-EXECUTION` | `EP-02-SDK` | پیاده‌سازی کامل سازنده `UserOperation` استاندارد `ERC-4337 v0.7` و کلاینت Paymaster `EIP-7702` برای ورود بدون گس شهروندان جدید. | تسهیل ورود انبوه شهروندان در `web-nextjs` و `app-reactjs`. |

</div>
