# WORLD-OF-METARANG — Forensic Master Playbook (`FORENSIC_MASTER_PLAYBOOK.md`)

> **Governance Authority:** `WORLD-OF-METARANG/audit-engine` (`REPO-040`)  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Schema Version:** `2.3.0`  
> **Maintainer:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Parent Hub Program:** `MR-README-00-INTEL-MESH` (`task-hub#100`) · `MR-README-01-WAVE1` (`task-hub#98`) · `MR-README-02-WAVE2` (`task-hub#101`) · `MR-README-03-WAVE3` (`task-hub#106`) · Epic `EP-README-SYNC-00` (`task-hub#97`)

This playbook codifies the permanent, repeatable operating procedure for deep AST-grounded forensic auditing, 5-Vault governance archiving, full-depth 7-language `README.md` authoring, 12-stage rollout execution (`stage0-pilot` through `stage8b-web3`), incremental `pr-delta` maintenance, and zero-failure `ci-actions@v2` ordering across all 40 `WORLD-OF-METARANG` repositories.

---

## 1. Mandatory Pre-Push CI Ordering & Strict `task-hub` Compliance Rules (Zero-Failure First Run)

> **HARD OPERATIONAL INVARIANT — NEVER REVERSE THIS ORDER:**
>
> **Resolve the exact Wave Hub Issue under `WORLD-OF-METARANG/task-hub#97` (`EP-README-SYNC-00`), create the repository sub-issue using the exact `task-hub` title standard, assign it to `hosseinqadiri`, and link it as a native GitHub Sub-Issue of that Wave Hub Issue BEFORE pushing a new branch or opening a Pull Request.**

### 1.1 Wave Hub Resolution Under Epic `#97` (`EP-README-SYNC-00`)
Before creating any repository sub-issue for a documentation or audit wave (`MR-README-01-WAVE1`, `MR-README-02-WAVE2`, `MR-README-03-WAVE3`), agents MUST:
1. Query `WORLD-OF-METARANG/task-hub` issues and inspect sub-issues of Epic `#97` (`EP-README-SYNC-00`) to resolve the exact Wave Hub Issue for the target wave (`MR-README-01-WAVE1` -> `task-hub#98`, `MR-README-02-WAVE2` -> `task-hub#101`, `MR-README-03-WAVE3` -> its dedicated Wave-3 hub issue when present, or create one under `#97` if absent).
2. Always link per-repository sub-issues to their specific **Wave Hub Issue** rather than bypassing the wave layer or linking directly to the root Epic `#97`.

### 1.2 Mandatory `task-hub` Issue Title, Assignee & Sub-Issue API Standard
1. **Exact Issue Title Format:** Every Hub Issue and repository sub-issue MUST follow:
   `[<TASK-UID>] <Persian Title> | رزومه بین الملل متن باز`
2. **Immediate Assignment:** Assign `hosseinqadiri` immediately upon creation (`PATCH /repos/WORLD-OF-METARANG/<repo>/issues/<num>`).
3. **Mandatory Pre-Creation Taxonomy Label Resolution (`MR-GOV-OPS-HARDEN-01`):** Before creating ANY `WORLD-OF-METARANG/task-hub` Hub Issue or target-repository sub-issue, agents MUST resolve and pass the full canonical taxonomy label set via `--label ...` (or `-f 'labels[]=...'` on `gh api`):
   - **Required `task-hub` labels:** `domain:<domain>`, `target:<repo_slug>` (auto-provisioning missing `target:<repo_slug>` with `#1D4ED8` if absent), `tier:<L1-starter|L2-standard|L3-advanced|L4-architect>`, `track:open-source`, `tech:aligned`, `stage:<in-progress|scheduled|blocked>`, plus `cross:dual-repo` / `cross:multi-repo` (and `epic:cross-repo` for Epics) when spanning multiple repositories.
   - **Required sub-issue labels:** Always pass `--label documentation` (for 7-lang/forensic docs) or `--label enhancement` / `--label bug` matching the target repository's taxonomy.
   - Zero unlabeled Hub or sub-issues may ever be created; the `task-hub` worker (`worker/src/taxonomy-labels.js`) and CI (`scripts/enforce_issue_taxonomy_labels.py`) serve as deterministic enforcement backstops.
4. **Pre-Push Sub-Issue Attachment:** Attach the newly created repository sub-issue via GitHub's native Sub-Issues API (`POST /repos/WORLD-OF-METARANG/task-hub/issues/<WAVE_HUB_NUM>/sub_issues`) **BEFORE** pushing any feature branch or opening a PR so `governance` and `ai-spec-gate` (`gemini-spec-hard-gate`) pass on the first run.

### 1.3 Mandatory `task-hub` XP Ledger PR Metadata & Bilingual 4-Section PR Template
Every Pull Request across target repositories and Governance Vaults MUST include:
1. **Conventional Commit Title** referencing `(<TASK-UID>)`, paired with **DCO sign-off** (`git commit -s`) on every commit.
2. **Bilingual Task Handoff Deliverable** at `docs/tasks/<TASK-UID>/README.md` (English + Persian architecture summary, exported contracts, and local verification commands).
3. **Strict 4-Section Bilingual PR Body** with the `task-hub` XP Ledger metadata block and checked `[x]` legal checkboxes:
   - `## شناسه و اتصال تسک | Task Metadata`: `Task-UID`, `Citizen-ID: HM-2000001`, `Parent Hub Issue` (exact Wave Hub URL), and `Closes WORLD-OF-METARANG/<repo>#<num>`.
   - `## شرح تغییرات | Summary of Changes` (English + Persian).
   - `## تست و اعتبارسنجی | Verification & Testing` (exact executed commands and results).
   - `## تعهدنامه حقوقی و لایسنس متن‌باز | DCO & Open-Source License Agreement` with `[x] **DCO Sign-Off:**` and `[x] **License Agreement:**`.

### 1.4 `task-hub`-Ready Work Packages in Section 6 of Every `FORENSIC_DOSSIER.md`
Section 6 (`Prioritized Engineering Evolution Roadmap`) of every `catalog/<science_branch>/<repo>/FORENSIC_DOSSIER.md` MUST format every roadmap item as an immediately actionable `task-hub`-ready work package specifying:
- **Proposed `Task-UID`** (e.g., `MR-I18N-01`, `MR-UI-01`) and **Priority** (`P0` / `P1` / `P2`)
- **Target Repo** (`WORLD-OF-METARANG/<repo>` plus any atomic-lock peer)
- **Concrete Acceptance Criteria** (testable, line-anchored deliverables)
- **Exact Verification Command** (deterministic CLI/CI check proving completion)

### Canonical Pre-Push Sequence
```bash
# Step A — Resolve Wave Hub Issue under Epic #97 (EP-README-SYNC-00) & verify canonical taxonomy labels
gh issue list -R WORLD-OF-METARANG/task-hub --state all --search "${TASK_UID} in:title"
gh api repos/WORLD-OF-METARANG/task-hub/issues/97/sub_issues --paginate

# Step A2 — (When opening a new task-hub Hub Issue) Always resolve & pass full taxonomy labels (--label ...)
# gh issue create -R WORLD-OF-METARANG/task-hub \
#   --title "[${TASK_UID}] <Persian Title> | رزومه بین الملل متن باز" \
#   --body "${HUB_BODY}" --assignee hosseinqadiri \
#   --label "domain:${DOMAIN}" --label "target:${TARGET_REPO}" --label "tier:${TIER}" \
#   --label "track:open-source" --label "tech:aligned" --label "stage:in-progress" \
#   --label "cross:multi-repo"

# Step B — Create the repository sub-issue WITH explicit taxonomy --label BEFORE pushing any branch
ISSUE_JSON=$(gh api -X POST "repos/WORLD-OF-METARANG/${REPO}/issues" \
  -f title="[${TASK_UID}] <Persian Title> | رزومه بین الملل متن باز" \
  -f body="${ISSUE_BODY}" \
  -f 'assignees[]=hosseinqadiri' \
  -f "labels[]=${SUB_LABEL:-documentation}")
ISSUE_NUM=$(jq -r '.number' <<< "$ISSUE_JSON")
ISSUE_ID=$(jq -r '.id' <<< "$ISSUE_JSON")

# Step C — Link as native GitHub Sub-Issue of the resolved Wave Hub Issue (e.g. #98, #100, #101)
gh api -X POST "repos/WORLD-OF-METARANG/task-hub/issues/${WAVE_HUB_NUM}/sub_issues" \
  -F "sub_issue_id=${ISSUE_ID}"

# Step D — Commit with DCO (-s), verify SAST/tests/LF locally, THEN push and open PR
git commit -s -m "docs(forensic-catalog): ... (${TASK_UID})"
git push -u origin "${BRANCH}"
```

### Pre-Push Security & SAST Checklist
- Enforce **LF (`\n`) line endings** on every modified file (`! grep -q $'\r'`).
- Never use `hashlib.sha1` or `hashlib.md5` in Python scripts — always use `hashlib.sha256` to pass Semgrep SAST (`python.lang.security.insecure-hash-algorithms`).
- Never write inline SAST or secret-scanner suppression directive keywords anywhere in code or documentation diffs (Semgrep PR diff monitors trigger code-owner warnings on literal suppression strings).
- Enforce the **Tiered Auto-Merge Policy** in Section 6 (keep Stage-5b and Vault PRs **OPEN** during this run pending `MR-XP-BALE-NOTIFY-01` Cloudflare deployment).

---

## 2. Five-Vault Governance Architecture

Every audited repository (`<repo>` under `<science_branch>`) produces synchronized, AST-grounded artifacts distributed across **5 Governance Vaults** plus the target repository itself:

| Vault # | Governance Repository | Target Branch & Issue Linkage | Artifact Path(s) | Responsibility |
| :---: | :--- | :--- | :--- | :--- |
| **Vault 1** | `WORLD-OF-METARANG/audit-engine` | `feat/forensic-catalog-stages` · `audit-engine#5` (`task-hub#100`) | `catalog/<science_branch>/<repo>/FORENSIC_DOSSIER.md`<br>`catalog/<science_branch>/<repo>/technical-analysis.json` (`schema_version: "2.3.0"`)<br>`docs/tasks/MR-README-00-INTEL-MESH/README.md` | Authoritative 6-section bilingual (English + Persian) forensic dossier (with `task-hub`-ready Section 6 work packages) & machine-readable AST/security/roadmap JSON (`baseline_commit_sha`, `ast_metrics`, `metadata`). |
| **Vault 2** | `WORLD-OF-METARANG/code-graph` | `feat/mr-readme-00-intel-mesh` · `code-graph#7` (`task-hub#100`) | Preserve `snapshots/org-40-symbols-index.json`<br>Add `snapshots/repos/<repo>.symbols.json` | Exact exported symbols, file/line locations, signatures, subpath entrypoints, runtime dependencies, contract drift, and blast-radius edges. |
| **Vault 3** | `WORLD-OF-METARANG/repo-topology` | `feat/mr-readme-00-intel-mesh` · `repo-topology#6` (`task-hub#100`) | `topology/agents-guides/<repo>.GEMINI.md`<br>`docs/tasks/MR-README-00-INTEL-MESH/README.md` | Canonical Gemini CLI & autonomous agent context guide grounded in verified AST/contract invariants. |
| **Vault 4** | `WORLD-OF-METARANG/executive-specs` | `feat/mr-readme-00-intel-mesh` · `executive-specs#3` (`task-hub#100`) | Preserve `architecture/MASTER_ARCHITECTURE_INDEX.md`<br>Add `architecture/dossiers/<science_branch>/<repo>-charter.md` | Executive architectural charter, SLA baseline scorecard, non-negotiables, and prioritized `task-hub` remediation directives. |
| **Vault 5** | `WORLD-OF-METARANG/metarang-media` | `feat/mr-readme-00-intel-mesh` · `metarang-media#108` (`task-hub#100`) | Preserve `llms.txt`<br>Add `geo-dossiers/<repo>.md` | GEO / AI-crawler knowledge dossier with `Schema.org SoftwareSourceCode` microdata and canonical 7-language brand glossary. |

---

## 3. Full-Depth 7-Language `README.md` Standard

Every target repository receives a synchronized, code-grounded 7-language documentation bundle:

1. **Canonical Header Block (`<!-- METARANG-7LANG-HEADER-START --> ... <!-- METARANG-7LANG-HEADER-END -->`):**
   - `https://schema.org/SoftwareSourceCode` microdata with `version="AUDIT-v2026.12.19-R3"` and exact `inLanguage` (`en-US`, `fa-IR`, `ar-SA`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`).
   - 3 live `audit-engine` SVG badges (`org-audit-version.svg`, `org-stability.svg`, `org-operational-flows.svg`).
   - 7-language switcher linking root `README.md` and `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`.
2. **Mandatory 8-Section Structure (Zero Summarization Across All 7 Languages):**
   1. Architectural Role & 4D Governance Taxonomy Table
   2. Cross-Repository Architecture & `mermaid` Flowchart + Sequence Diagrams
   3. Codebase Anatomy & Complete Exported Symbols Table
   4. Contracts / ABIs / SDK Bindings Verification Matrix & Usage Snippet
   5. Exact Install, Sync, Build & Test Commands
   6. Environment & Runtime Configuration Matrix
   7. Zero-Override 4-Gate `ci-actions@v2` Governance
   8. `task-hub` Issue-First Workflow & XP Attribution (+ Governance Vault links)
3. **Directionality & Localization Fidelity:**
   - **RTL (`dir="rtl"`):** `docs/i18n/README.fa.md` (`fa-IR`) and `docs/i18n/README.ar.md` (`ar-SA`).
   - **LTR (`dir="ltr"`):** `README.md` (`en-US`), `docs/i18n/README.ru.md` (`ru-RU`), `docs/i18n/README.zh.md` (`zh-CN`), `docs/i18n/README.tr.md` (`tr-TR`), `docs/i18n/README.ja.md` (`ja-JP`).
   - Every localized file MUST translate the **entire** English `README.md` at full technical depth — zero omitted sections, tables, `mermaid` diagrams, or CLI commands — while using the canonical glossary from `audit-engine/mcp/polyrepo-stdio-server.mjs`.
   - Ensure `GEMINI.md` and bilingual `docs/tasks/<TASK-UID>/README.md` are present and up to date, and run the repository's native test suite before committing.

---

## 4. Twelve-Stage 40-Repository Rollout Schedule (`stage0-pilot` → `stage8b-web3`)

Strict workspace scope fence: each stage operates **ONLY** on its target repositories plus the 5 Governance Vaults (with optional read-only contract cross-checks against `shared-contracts`, `blockchain-abi`, and `i18n-engine`).

| Stage # | Stage ID | Science Branch | Repo Count | Target Repositories (`REPO-ID:slug`) | Status |
| :---: | :--- | :--- | :---: | :--- | :---: |
| **1** | `stage0-pilot` | `frontend-engineering` (Pilot) | 1 | `REPO-007:shared-sdk` | **Complete (6 PRs OPEN)** |
| **2** | `stage2-arch` | `architecture-topology` | 5 | `REPO-001:task-hub`, `REPO-004:repo-topology`, `REPO-005:core-algorithms` (`REPO-015`), `REPO-006:shared-contracts`, `REPO-008:executive-specs` (`REPO-035`) | **Complete (10 PRs OPEN)** |
| **3** | `stage1-devops` | `devops-cybersecurity` | 5 | `REPO-002:.github`, `REPO-003:ci-actions`, `REPO-010:github-bale-router`, `REPO-025:security-http3-api`, `REPO-040:audit-engine` | **Complete (10 PRs OPEN)** |
| **4** | `stage3-ai-mcp` | `ai-agents-mcp` (`ai-mcp-graph`) | 4 | `REPO-009:code-graph`, `REPO-011:metarang-media`, `REPO-038:ai-mcp-server`, `REPO-039:ai-npc-engine` | **Complete (9 PRs OPEN)** |
| **5** | `stage4-ui-i18n` | `ui-ux-design-systems` | 2 | `REPO-024:i18n-engine`, `REPO-018:ui-ux` | **Complete (7 PRs OPEN)** |
| **6** | `stage5a-frontend-core` | `frontend-engineering` (Part A) | 3 | `REPO-012:web-nextjs`, `REPO-013:app-reactjs`, `REPO-014:sso-web` | **Complete (8 PRs OPEN)** |
| **7** | `stage5b-portals` (`stage5b-frontend-domain`) | `frontend-engineering` (Part B) | 3 | `REPO-015:shop-3d-web`, `REPO-016:faqhub-web`, `REPO-021:admin-panel` | **Complete (8 PRs OPEN — Hold pending MR-XP-BALE-NOTIFY-01)** |
| **8** | `stage6-backend` | `backend-distributed` | 4 | `REPO-019:core-microservices`, `REPO-020:sso-core`, `REPO-022:shop-3d-api`, `REPO-023:faqhub-api` | **Complete (Wave 3 `task-hub#106`, 27/40)** |
| **9** | `stage7a-spatial` | `3d-spatial-unity` (Unity 3D & Assets) | 3 | `REPO-028:world-3d-client`, `REPO-029:world-3d-server`, `REPO-030:assets-3d-models` | **Complete (Wave 3 `task-hub#106`, 30/40)** |
| **10** | `stage7b-gis` | `3d-spatial-unity` (Spatial/GIS) | 3 | `REPO-017:map-web`, `REPO-026:map-api`, `REPO-027:geo-maps` | **Complete (Wave 3 `task-hub#106`, 33/40)** |
| **11** | `stage8a-web3` | `blockchain-cryptography` (Part A) | 4 | `REPO-031:token-psc`, `REPO-032:token-psd`, `REPO-035:defi-uniswap-liquidity`, `REPO-036:blockchain-abi` | **Complete (Wave 3 `task-hub#106` & Wave 1 `blockchain-abi#15`, 37/40)** |
| **12** | `stage8b-web3` | `blockchain-cryptography` (Part B) | 3 | `REPO-033:contracts-citizen-levels`, `REPO-034:contracts-sovereign-assets`, `REPO-037:dao-governance` | **Complete (Wave 3 `task-hub#106`, 40/40 COMPLETE)** |

**Total Coverage:** `1 + 5 + 5 + 4 + 2 + 3 + 3 + 4 + 3 + 3 + 4 + 3 = 40` audited repositories (`100%` of `WORLD-OF-METARANG`).

---

## 5. Incremental `pr-delta` Maintenance Mode

Once a repository completes its baseline forensic stage, subsequent engineering PRs use **`pr-delta` mode** instead of re-auditing unchanged files:

1. **Compute Exact Diff:** Run `git diff --stat <baseline_commit_sha>..HEAD` on the target repository (`<baseline_commit_sha>` read from `audit-engine/catalog/<science_branch>/<repo>/technical-analysis.json`).
2. **Delta AST & Contract Check:** Re-parse only added, modified, or deleted source files, `.proto` / `.abi.json` / `locales.json` contracts, workflows, and tests.
3. **Update Affected Vault Artifacts Atomically:**
   - Bump `baseline_commit_sha`, `ast_metrics`, `cross_repo_contract_verification`, and resolved/new findings in `audit-engine/catalog/<science_branch>/<repo>/technical-analysis.json` and append/revise impacted sections of `FORENSIC_DOSSIER.md`.
   - Refresh changed symbol entries in `code-graph/snapshots/repos/<repo>.symbols.json`.
   - Update `repo-topology/topology/agents-guides/<repo>.GEMINI.md` and target `<repo>/GEMINI.md` if guardrails, commands, or atomic-lock peers changed.
   - Update `executive-specs` charter scorecard and `metarang-media/geo-dossiers/<repo>.md` if public APIs or readiness scores changed.
   - Sync modified sections across root `README.md` and all 6 `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` files so zero translation drift accumulates.
4. **Verify & Keep Governance Green:** Follow Section 1 (Pre-Push CI Ordering Rule), run native unit tests + JSON/LF checks, verify `gh pr checks` passes 100%, and apply the Tiered Auto-Merge Policy in Section 6.

---

## 6. Tiered Auto-Merge Policy & Operational Hold Rules

To maximize velocity across 40 repositories while enforcing strict blast-radius safety on Tier-0/Tier-1 production runtimes, `WORLD-OF-METARANG` enforces a two-tier merge policy:

### 6.1 Low-Sensitivity PRs (Eligible for Auto-Merge Post-Deployment)
- **Scope:** Documentation-only PRs — specifically full-depth 7-language `README.md` bundles (`README.md` + `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md`), canonical `GEMINI.md` agent guides, `docs/tasks/<TASK-UID>/README.md` handoffs, and incremental Governance Vault catalog updates across `audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, and `metarang-media`.
- **Mandatory Preconditions:**
  1. Authored by `hosseinqadiri` (Citizen-ID `HM-2000001`) with DCO sign-off (`git commit -s`).
  2. Linked to an active, verified `WORLD-OF-METARANG/task-hub` sub-issue (`Closes WORLD-OF-METARANG/<repo>#<num>`).
  3. All required `ci-actions@v2` checks passing (`0 fail`, `0 pending`).
  4. Zero production runtime code, CI workflow, or schema mutations.
- **Activation Gate:** Eligible for auto-merge **only after `MR-XP-BALE-NOTIFY-01` is deployed live on Cloudflare** so merged PRs emit the verified 11-field Bale XP notification cards.

### 6.2 High-Sensitivity PRs (Explicit Architect Confirmation Required)
- **Scope:** Production runtime code, Cloudflare Workers (`github-bale-router`, `task-hub`, `code-graph`, `ai-mcp-server`), backend microservices (`core-microservices`, `sso-core`, `shop-3d-api`, `faqhub-api`, `map-api`), smart contracts / DeFi / tokenomics, CI workflow gates (`ci-actions`, `.github/workflows/*`), database/contract schemas (`shared-contracts`, `blockchain-abi`), or any PR with failing baseline checks.
- **Mandatory Gate:** Requires explicit Principal Enterprise Architect confirmation before both code mutation and PR merge. Open high-sensitivity PRs (such as `github-bale-router#16` and `task-hub#103`) remain untouched until explicit merge and Cloudflare deploy sign-off.

### 6.3 Temporary Operational Hold (Stage `stage5b-portals`)
- During Stage `stage5b-portals` (`admin-panel`, `shop-3d-web`, `faqhub-web`), **keep all 3 Stage-5b target PRs and all 5 Governance Vault PRs (`audit-engine#10`, `code-graph#8`, `repo-topology#7`, `executive-specs#4`, `metarang-media#109`) OPEN** solely so `MR-XP-BALE-NOTIFY-01` can be deployed to Cloudflare first and emit the new 11-field Bale XP cards when documentation PRs are merged.

---

## 7. Ratified 6-Part Engineering Accountability, Finder Bounty & Surgical Purge Protocol (`GOV-PROTO-2026-001`)

Whenever a forensic audit uncovers a `CRITICAL`, `HIGH`, or `MEDIUM` security or architectural incident requiring history excision (`[MR-PURGE-*]`) or contributor resume accountability tracking, auditors MUST follow **`WORLD-OF-METARANG/executive-specs/governance/ACCOUNTABILITY_AND_SURGICAL_PURGE_PROTOCOL.md` (`GOV-PROTO-2026-001`)** (ratified by `Hossein Qadiri / @hosseinqadiri / HM-2000001`):

1. **Pre-Purge Attribution & Redaction First:** Capture exact byte sizes, SHA-256 digests, introducing commit SHAs, GitHub logins, PR numbers, approving reviewers/mergers (`33%` `Preview Miss` shared liability), and baseline SHA-256 digests of preserved adjacent files — with **zero** raw PII, emails, password hashes, or secrets copied from exposed blobs.
2. **Dual-Ledger Archival:** Record the structured incident in `audit-engine/incidents/incident-ledger.json` (schema `1.0.0`), author the bilingual forensic deletion report at `audit-engine/incidents/<YYYY>/<INC-ID>-<repo>.md`, and stage the resume-binding entry in `task-hub/ledger/accountability-log.json` (`resume_sync_status: "STAGED_FOR_PROFILE_ENGINE"`).
3. **Surgical Blob Excision Only:** After explicit `Purge-Authorized-By` executive sign-off and merging a `.gitignore` + automated regression-guard PR, excise **only** the targeted sensitive blob paths with `git filter-repo --invert-paths`, preserve the commit history graph and legitimate files, immediately restore exact branch protection rules, and log pre-purge vs. post-purge HEAD SHAs. First binding enforcement case: **`INC-2026-001`** (`incidents/2026/INC-2026-001-sso-core.md`).


