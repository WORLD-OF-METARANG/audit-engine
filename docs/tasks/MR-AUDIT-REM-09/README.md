# Task Handoff — `MR-AUDIT-REM-09` (`WORLD-OF-METARANG/audit-engine` · `REPO-040`)

- **Task-UID:** `MR-AUDIT-REM-09`
- **Parent Remediation Issue:** Closes WORLD-OF-METARANG/task-hub#131
- **Specialist Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Constitution Baseline:** `v2.9.0` (`AE-MOD-01`, `AE-HC-02`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`)

## 1. Two-Stage Technical Architecture (English)

### Stage 1 — `SEC-AE-01..05` Security Hardening (Merged via PR `#33`)
- Hardened `.github/workflows/cloud-gemini-7lang-readme-sync.yml` (`permissions: {}`, 40-char Action SHAs, `--force-with-lease`, pure stateless REST worker) and `cyclic-audit-loop.yml` (`SEC-AE-01`).
- Added `.gitignore` (`__pycache__/`, `*.py[cod]`) eliminating committed bytecode (`SEC-AE-02`).
- Hardened `engine/operational_flow_probes.py` with verified `https://` TLS context, response schema checks, and `X-Audit-Key` / Bearer audit headers (`SEC-AE-03`).
- Added `engine/llm_output_guard.py` strict output path confinement (`SEC-AE-04`) and dynamic `resolve_repo_stability_pct()` badge scoring (`SEC-AE-05`).

### Stage 2 — `DEBT-AE-01` Registry Parity, Forensic Catalog Reconciliation & All-Workflow Default-Deny
- **Workflow Default-Deny & Key-Pool Alignment:** Enforced workflow-root `permissions: {}` in `.github/workflows/metarang-core.yml` (wiring `GEMINI_API_KEY_POOL` strictly to `ai-spec-gate`) and `.github/workflows/stage-k6-auth-audit.yml` (scoping explicit job-level `permissions:`).
- **`DEBT-AE-01` Registry Normalization:** Normalized `"name": "audit-engine"` on entry `[39]` and reconciled `security-http3-api` `detected_stack` & disk-verified `raw_tech_summary` URL in `registry/repos-40.json` and `registry/repos-registry.json` (`ci_profile` aligned with `task-hub/schema/repo-registry.json`).
- **Forensic Catalog Reconciliation & Dossier Index Sync:** Marked `SEC-GH-01..04` (`.github` PRs `#18`, `#19`), `SEC-CI-01..05` (`ci-actions` PR `#62`), and `SEC-AE-01..05` (`audit-engine` PR `#33`) + `DEBT-AE-01` as `"REMEDIATED"` across `technical-analysis.json` and `FORENSIC_DOSSIER.md` with zero row deletions, and rebuilt `catalog/dossier-url-index.json` via `build_dossier_url_index()`.
- **Constitutional Metadata (`2.1.0`):** Added `.gitattributes`, `metarang.dna.json` (`2.1.0`), `AGENTS.md`, updated `GEMINI.md` (`v2.9.0`, `AE-HC-02`), and added `tests/test_gov10_catalog_registry_and_workflows.py` while keeping `audit-engine` zero-manifest and leaving AST-locked `ALG-AI-03..05` untouched.

## ۲. معماری فنی دو مرحله‌ای (فارسی)

- **مرحله اول (PR `#33`):** رفع کامل یافته‌های `SEC-AE-01..05` و بستن ۵ ساب‌ایشوی متصل (`#13..#17`) شامل ایمن‌سازی ورک‌فلوها، حذف بایت‌کدهای `.pyc`، اعتبارسنجی TLS و اسکیمای کاوشگرها، محدودسازی مسیر خروجی LLM و محاسبه پویا برای نشان SVG.
- **مرحله دوم (تکمیل `MR-AUDIT-REM-09`):** اعمال `permissions: {}` در ریشه تمام ورک‌فلوها و اتصال `GEMINI_API_KEY_POOL` به `ai-spec-gate`، رفع `DEBT-AE-01` در `repos-40.json` و `repos-registry.json`، ثبت وضعیت `REMEDIATED` برای یافته‌های `SEC-GH-01..04`، `SEC-CI-01..05` و `SEC-AE-01..05` بدون حذف هیچ رکوردی، بازتولید اتمی `catalog/dossier-url-index.json` و افزودن `metarang.dna.json` نسخه `2.1.0` و `AGENTS.md` با حفظ صفر مانیفست پایتون و قفل‌های `ALG-AI-03..05`.

## 3. Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m engine.ten_layer_auditor --validate-only
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
```
