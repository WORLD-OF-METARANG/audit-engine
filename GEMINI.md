# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/audit-engine` · `REPO-040`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Baseline Commit:** `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/devops-cybersecurity/audit-engine/FORENSIC_DOSSIER.md`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/audit-engine` (`REPO-040` / operational alias `REPO-040`) · License `AGPL-3.0-only`
- **Science Branch:** `devops-cybersecurity`
- **Execution Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`)
- **Criticality Tier:** `Tier-0-Constitutional` (`87%` Audit Readiness Score)
- **Signals & Alert Channel:** `400` Structural + `8` Operational Flows = `408` combined signals · Bale Group `6129972728`.
- **Source Footprint:** `47` tracked files, `1,371` source/workflow LOC (`1,417` total code LOC), `2` test file(s) (`3` test cases), **`71` indexed symbols**.
- **Atomic-Lock Peers:** `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub`.


- **Forensic Master Playbook:** [`FORENSIC_MASTER_PLAYBOOK.md`](./FORENSIC_MASTER_PLAYBOOK.md) — canonical procedure for the 5-Vault architecture (`audit-engine`, `code-graph`, `repo-topology`, `executive-specs`, `metarang-media`), full-depth 7-language `README.md` parity, 12-stage 41-repository rollout (`stage0-pilot` through `stage8b-web3`), incremental `pr-delta` updates, and the mandatory pre-push CI ordering rule (**create, assign `hosseinqadiri`, and link the repository sub-issue to `task-hub` BEFORE pushing a new branch**).

## 2. Ground-Truth Module Boundaries & Active Security Alerts
- **`.github/workflows/cloud-gemini-7lang-readme-sync.yml` (`75` LOC, `workflow`):** `Cloud Gemini CLI + MCP Staged Deep Forensic & 7-Lang Pipeline`
- **`.github/workflows/cyclic-audit-loop.yml` (`26` LOC, `workflow`):** `Cyclic Two-Plane Polyrepo & Operational Flow Audit Loop`
- **`.github/workflows/metarang-core.yml` (`60` LOC, `workflow`):** `MetaRang Unified Governance & CI`
- **`engine/__init__.py` (`0` LOC, `python`):** declarative
- **`engine/badge_generator.py` (`43` LOC, `python`):** `render_flat_svg_badge`, `generate_all_badges`
- **`engine/cloud_gemini_7lang_worker.py` (`548` LOC, `python`):** `AUDIT_ROOT`, `SAFE_SLUG_RE`, `GEMINI_API_BASE`, `MODEL_CASCADE`, `AUDIT_VERSION_R3`, `HEADER_START`, `HEADER_END`, `SKIP_DIRS`
- **`engine/evidence_pack_builder.py` (`13` LOC, `python`):** `ROOT`, `CATALOG_FP`, `load_40_repo_catalog`
- **`engine/operational_flow_probes.py` (`119` LOC, `python`):** `INFRA_AUDIT_BALE_GROUP_ID`, `FLOW_WEIGHTS`, `PERSIAN_CHAR_RE`, `BOILERPLATE_EN_RE`, `USER_AGENT`, `GOV_WORKER_URL`, `check_bilingual_title_defects`, `_http_json`
- **`engine/readme_7lang_synchronizer.py` (`43` LOC, `python`):** `FALLBACK_LOCALES`, `load_dynamic_locales`, `build_audit_header_block`
- **`engine/self_healing_orchestrator.py` (`58` LOC, `python`):** `INFRA_AUDIT_BALE_GROUP_ID`, `MAX_ATTEMPTS_PER_24H`, `SELF_HEAL_COMMIT_PREFIX`, `compute_fault_fingerprint`, `evaluate_repair_eligibility`, `evaluate_blast_radius_gate`
- **`engine/ten_layer_auditor.py` (`240` LOC, `python`):** `ROOT`, `ORG_BASE`, `INFRA_AUDIT_BALE_GROUP_ID`, `USES_RE`, `SHA40_RE`, `SECRET_RE`, `TEN_LAYER_WEIGHTS`, `load_40_registry`
- **`mcp/polyrepo-stdio-server.mjs` (`140` LOC, `javascript`):** `ORG_BASE`, `CACHE_FP`, `AUDIT_CATALOG_FP`, `LOCAL_CATALOG_FP`, `LOCALES_FP`, `loadCatalog`, `CANONICAL_GLOSSARY`, `TOOLS`
- **`perf_k6/__init__.py` (`0` LOC, `python`):** declarative
- **`perf_k6/adaptive_scheduler.py` (`6` LOC, `python`):** `evaluate_telemetry_circuit_breaker`

### Active Forensic Alerts (`AUDIT-v2026.12.19-R3`)
- **`SEC-AE-01` (HIGH)** — `.github/workflows/cloud-gemini-7lang-readme-sync.yml:33-47,74`: Unpinned global `npm install -g @google/gemini-cli`, mismatched checkout/setup-python 40-char SHAs vs `ci-actions@v2` canonical SHAs, non-standard `PREFERRED_GEMINI_MODEL='gemini-3.8-flash'`, and unconditional `--force` branch push.
- **`SEC-AE-02` (MEDIUM)** — `engine/__pycache__/*.pyc & tests/__pycache__/*.pyc`: 9 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` due to missing `.gitignore`.
- **`SEC-AE-03` (MEDIUM)** — `engine/operational_flow_probes.py:37-49`: Unauthenticated HTTP probes in `_http_json()` swallow broad `Exception` without TLS certificate/response-schema hardening or authenticated audit header injection.
- **`SEC-AE-04` (MEDIUM)** — `engine/cloud_gemini_7lang_worker.py:384-396`: Invokes `gh auth setup-git` and external `gemini` CLI via `subprocess.run` with cross-repo installation token in shared environment without explicit output/path confinement beyond `SAFE_SLUG_RE`.
- **`SEC-AE-05` (LOW)** — `engine/badge_generator.py:29`: Hardcodes `95%` for `badges/audit-engine.svg` instead of reading `audit-engine`'s computed stability score (`87%`) from `audits/latest-audit-report.json`.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/audit-engine#<issue>`.
- **Mandatory Local Verification Command:**
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
  python3 engine/ten_layer_auditor.py --validate-only
  ```
- **Zero-Override Invariants:** Enforce LF line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, SHA-256 digests (`hashlib.sha256`), and zero inline SAST or secret-scanner bypass annotations.

## 4. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/audit-engine.symbols.json` and call `get_repo_evidence_pack("audit-engine")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `dev_get_repo_topology_impact` on `ai-mcp-server` (`/mcp/dev`) before changing any contract, workflow, or policy boundary.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.3.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos audit-engine --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["audit-engine"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.3.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** None · **Downstream `LOCKSTEP` Consumers:** `multiverse-foundation`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-AI-03`, `ALG-AI-04`, `ALG-AI-05` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
