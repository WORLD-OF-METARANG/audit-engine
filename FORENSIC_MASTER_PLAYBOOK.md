# WORLD-OF-METARANG — Forensic Master Playbook (`FORENSIC_MASTER_PLAYBOOK.md`)

> **Governance Authority:** `WORLD-OF-METARANG/audit-engine` (`REPO-040`)  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Schema Version:** `2.3.0`  
> **Maintainer:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Parent Hub Program:** `MR-README-00-INTEL-MESH` (`task-hub#100`) · `MR-README-01-WAVE1` (`task-hub#98`)

This playbook codifies the permanent, repeatable operating procedure for deep AST-grounded forensic auditing, 5-Vault governance archiving, full-depth 7-language `README.md` authoring, 12-stage rollout execution (`stage0-pilot` through `stage8b-web3`), incremental `pr-delta` maintenance, and zero-failure `ci-actions@v2` ordering across all 40 `WORLD-OF-METARANG` repositories.

---

## 1. Mandatory Pre-Push CI Ordering Rule (Zero-Failure First Run)

> **HARD OPERATIONAL INVARIANT — NEVER REVERSE THIS ORDER:**
>
> **Create the repository sub-issue, assign it to `hosseinqadiri`, and link it as a GitHub Sub-Issue of the parent `WORLD-OF-METARANG/task-hub` Issue BEFORE pushing a new branch or opening a Pull Request.**

### Why This Ordering Is Mandatory
1. Every repository invokes `WORLD-OF-METARANG/ci-actions@v2` (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`) immediately upon PR open / branch synchronize.
2. `governance` and `ai-spec-gate` (`gemini-spec-hard-gate`) read the linked repository sub-issue, verify its assignee/parent hub linkage (`task-hub#100` / `task-hub#98`), and validate acceptance criteria on the very first run.
3. Creating or linking the sub-issue *after* pushing causes avoidable governance metadata drift and re-runs.

### Canonical Pre-Push Sequence
```bash
# Step A — Create the repository sub-issue BEFORE pushing any branch
ISSUE_JSON=$(gh api -X POST "repos/WORLD-OF-METARANG/${REPO}/issues" \
  -f title="[${TASK_UID}] ... | رزومه بین الملل متن باز" \
  -f body="${ISSUE_BODY}")
ISSUE_NUM=$(jq -r '.number' <<< "$ISSUE_JSON")
ISSUE_ID=$(jq -r '.id' <<< "$ISSUE_JSON")

# Step B — Assign hosseinqadiri immediately
gh api -X PATCH "repos/WORLD-OF-METARANG/${REPO}/issues/${ISSUE_NUM}" \
  -f 'assignees[]=hosseinqadiri'

# Step C — Link as native GitHub Sub-Issue of parent task-hub issue (e.g. #100 or #98)
gh api -X POST "repos/WORLD-OF-METARANG/task-hub/issues/${HUB_ISSUE_NUM}/sub_issues" \
  -F "sub_issue_id=${ISSUE_ID}"

# Step D — Commit with DCO (-s), verify SAST/tests/LF locally, THEN push and open PR
git commit -s -m "docs(forensic-catalog): ... (${TASK_UID})"
git push -u origin "${BRANCH}"
```

### Pre-Push Security & SAST Checklist
- Enforce **LF (`\n`) line endings** on every modified file (`! grep -q $'\r'`).
- Never use `hashlib.sha1` or `hashlib.md5` in Python scripts — always use `hashlib.sha256` to pass Semgrep SAST (`python.lang.security.insecure-hash-algorithms`).
- Never write inline SAST or secret-scanner suppression directive keywords anywhere in code or documentation diffs (Semgrep PR diff monitors trigger code-owner warnings on literal suppression strings).
- Never merge PRs automatically during audit/documentation waves — keep all PRs **OPEN** for architect review.

---

## 2. Five-Vault Governance Architecture

Every audited repository (`<repo>` under `<science_branch>`) produces synchronized, AST-grounded artifacts distributed across **5 Governance Vaults** plus the target repository itself:

| Vault # | Governance Repository | Target Branch & Issue Linkage | Artifact Path(s) | Responsibility |
| :---: | :--- | :--- | :--- | :--- |
| **Vault 1** | `WORLD-OF-METARANG/audit-engine` | `feat/forensic-catalog-stages` · `audit-engine#5` (`task-hub#100`) | `catalog/<science_branch>/<repo>/FORENSIC_DOSSIER.md`<br>`catalog/<science_branch>/<repo>/technical-analysis.json` (`schema_version: "2.3.0"`)<br>`docs/tasks/MR-README-00-INTEL-MESH/README.md` | Authoritative 6-section bilingual (English + Persian) forensic dossier & machine-readable AST/security/roadmap JSON (`baseline_commit_sha`, `ast_metrics`, `metadata`). |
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
| **4** | `stage3-ai-mcp` | `ai-agents-mcp` | 4 | `REPO-009:code-graph`, `REPO-011:metarang-media`, `REPO-038:ai-mcp-server`, `REPO-039:ai-npc-engine` | Queued |
| **5** | `stage4-design-i18n` | `ui-ux-design-systems` | 2 | `REPO-018:ui-ux`, `REPO-024:i18n-engine` | Queued |
| **6** | `stage5a-frontend-core` | `frontend-engineering` (Part A) | 3 | `REPO-012:web-nextjs`, `REPO-013:app-reactjs`, `REPO-014:sso-web` | Queued |
| **7** | `stage5b-frontend-domain` | `frontend-engineering` (Part B) | 3 | `REPO-015:shop-3d-web`, `REPO-016:faqhub-web`, `REPO-021:admin-panel` | Queued |
| **8** | `stage6-backend` | `backend-distributed` | 4 | `REPO-019:core-microservices`, `REPO-020:sso-core`, `REPO-022:shop-3d-api`, `REPO-023:faqhub-api` | Queued |
| **9** | `stage7a-spatial-gis` | `3d-spatial-unity` (Part A) | 3 | `REPO-017:map-web`, `REPO-026:map-api`, `REPO-027:geo-maps` | Queued |
| **10** | `stage7b-spatial-3d` | `3d-spatial-unity` (Part B) | 3 | `REPO-028:world-3d-client`, `REPO-029:world-3d-server`, `REPO-030:assets-3d-models` | Queued |
| **11** | `stage8a-web3` | `blockchain-cryptography` (Part A) | 4 | `REPO-031:token-psc`, `REPO-032:token-psd`, `REPO-035:defi-uniswap-liquidity`, `REPO-036:blockchain-abi` | Queued |
| **12** | `stage8b-web3` | `blockchain-cryptography` (Part B) | 3 | `REPO-033:contracts-citizen-levels`, `REPO-034:contracts-sovereign-assets`, `REPO-037:dao-governance` | Queued |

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
4. **Verify & Keep Governance Green:** Follow Section 1 (Pre-Push CI Ordering Rule), run native unit tests + JSON/LF checks, verify `gh pr checks` passes 100%, and keep PRs open for architect sign-off.
