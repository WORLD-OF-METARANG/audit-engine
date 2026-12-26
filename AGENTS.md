# AI Agent Engineering Guide — `WORLD-OF-METARANG/audit-engine` (`REPO-040`)

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/audit-engine` (`REPO-040`), AI agents MUST run live preflight discovery:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos audit-engine`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["audit-engine"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

This repository is the Two-Plane Enterprise Polyrepo Auditor, Forensic Dossier Vault (`catalog/`), `AE-MOD` Modularity & Anti-Hardcode Verifier, and Grafana k6 Stage Auth Auditor (`AUD-05`) for the **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture; active repositories resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` with zero hardcoded repository counts per `AE-HC-02`). Machine-readable specifications reside in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Science Branch:** `core` / `devsecops-automation` (`devops-cybersecurity`)
- **Criticality Tier:** `Tier-0-Constitutional` (`GNU AGPL-3.0-only`)
- **Deployment Plane:** `AI-Governance-Specs` (`declarative-schema-or-ci`, zero-manifest Python 3.12 stdlib)

## 2. Pre-Merge Atomic Refactor & Algorithm Guards
- **Atomic Lock Peers:** `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub`
- **AST-Locked Core Algorithms (`CG-ALGO-01`):** Preserve `engine/ten_layer_auditor.py` (`ALG-AI-03`), `engine/governance_metrics.py` (`ALG-AI-04`), and `engine/dossier_url_index.py` (`ALG-AI-05`), and regenerate `catalog/dossier-url-index.json` atomically whenever `catalog/*/*/FORENSIC_DOSSIER.md` changes.
- **Zero-Override Hygiene:** Enforce strict `LF` (`\n`) line endings, workflow-root `permissions: {}`, 40-char Commit SHA pinning, zero tracked `.pyc` files, DCO sign-off (`git commit -s`), and valid `Task-UID` & `Citizen-ID`.

## 3. Mandatory Verification Commands
- `PYTHONDONTWRITEBYTECODE=1 python3 -m engine.ten_layer_auditor --validate-only`
- `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
