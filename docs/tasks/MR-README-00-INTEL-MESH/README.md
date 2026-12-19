# MR-README-00-INTEL-MESH — Staged Forensic Catalog Vault (`stage0-pilot` + `stage1-devops`)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Linked Sub-Issue:** `WORLD-OF-METARANG/audit-engine#5`
- **Audit Release:** `AUDIT-v2026.12.19-R3` · **Schema Version:** `2.3.0`

### Already-Merged Baseline on `origin/main` (`93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`)
All core 40-repository bootstrap deliverables for `audit-engine#5` are **already merged and active on `origin/main`**:
- `engine/evidence_pack_builder.py` (`load_40_repo_catalog()`)
- `tests/test_evidence_pack.py` (validates 40/40 repositories across all 8 science branches)
- `catalog/index-40-repos.json` (complete 40-repository ground-truth catalog)
- `catalog/<science_branch>/BRANCH_DOSSIERS.md` (all 8 scientific branch dossiers)
- `mcp/polyrepo-stdio-server.mjs` (local JSON-RPC 2.0 STDIO MCP server)

### Incremental Staged Deliverables Archived in PR #10 (`FORENSIC_MASTER_PLAYBOOK.md` 12-Stage Rollout)
Per `FORENSIC_MASTER_PLAYBOOK.md` Section 4 (12-stage incremental rollout with strict workspace scope fences), PR #10 archives the deep 6-section bilingual `FORENSIC_DOSSIER.md` + `schema_version: "2.3.0"` `technical-analysis.json` bundles for:
1. **`stage0-pilot` (`frontend-engineering`, 1 repo):** `shared-sdk` (`REPO-007`, baseline `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`).
2. **`stage1-devops` (`devops-cybersecurity`, 5 repos):**
   - `audit-engine` (`REPO-040`, baseline `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`)
   - `ci-actions` (`REPO-003` / alias `REPO-038`, baseline `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`)
   - `github-bale-router` (`REPO-010` / alias `REPO-039`, baseline `2cd784babb29c0be93b1f4ed50aaa70128201673`)
   - `security-http3-api` (`REPO-025` / alias `REPO-019`, baseline `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29`)
   - `.github` (`REPO-002` / alias `REPO-037`, baseline `e39489b1d27219dcc76edb7fe9e910e31d2a0701`)

Synchronized across all 5 Governance Vaults (`audit-engine#10`, `code-graph#8`, `repo-topology#7`, `executive-specs#4`, `metarang-media#109`). Remaining stages (`stage2` through `stage8b-web3`) proceed incrementally in subsequent staged commits per the playbook.

### Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 engine/ten_layer_auditor.py --validate-only
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه معماری و تحویل تسک (فارسی)

- **شناسه تسک (`Task-UID`):** `MR-README-00-INTEL-MESH`
- **ایشوی والد:** `WORLD-OF-METARANG/task-hub#100`
- **زیر‌ایشوی مرتبط:** `WORLD-OF-METARANG/audit-engine#5` (بسته‌شده پس از ادغام زیرساخت ۴۰ مخزنی در `origin/main`)

### وضعیت فایل‌های پایه در `origin/main` (`93f32ecd9cf7`)
تمام اقلام زیرساختی پایه (`engine/evidence_pack_builder.py`، `tests/test_evidence_pack.py`، `catalog/index-40-repos.json` و هر ۸ فایل `BRANCH_DOSSIERS.md`) پیش‌تر در شاخه `main` ادغام و با تست‌های واحد تایید شده‌اند. این پول‌ریکوئست مطابق **دفترچه راهنمای ۱۲ مرحله‌ای `FORENSIC_MASTER_PLAYBOOK.md`**، پرونده‌های کالبدشکافی عمیق دوزبانه و فایل‌های ماشین‌خوان نسخه `2.3.0` را به صورت مرحله‌ای برای **مرحله صفر (`shared-sdk`)** و **مرحله اول (`stage1-devops`: ۵ مخزن `audit-engine`، `ci-actions`، `github-bale-router`، `security-http3-api` و `.github`)** بایگانی کرده است.

</div>
