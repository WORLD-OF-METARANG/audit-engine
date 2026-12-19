# MR-README-00-INTEL-MESH — Stage 0 Pilot Forensic Catalog Vault (`shared-sdk` / `REPO-007`)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Linked Sub-Issue:** `WORLD-OF-METARANG/audit-engine#5`
- **Target Pilot Repository:** `WORLD-OF-METARANG/shared-sdk` (`REPO-007`, Baseline SHA `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`)
- **Audit Release:** `AUDIT-v2026.12.19-R3`

### Deliverables Archived in `audit-engine`
1. `catalog/frontend-engineering/shared-sdk/FORENSIC_DOSSIER.md` — Complete 6-section Bilingual Forensic Dossier (Part I English + Part II Persian) grounded in 100% real AST/source inspection of all 12 TypeScript files (`3,292` TS LOC), `scripts/sync-contracts.mjs`, `tests/sdk.test.mjs`, `.github/workflows/metarang-core.yml`, and upstream contract verification against `shared-contracts`, `blockchain-abi`, and `i18n-engine`.
2. `catalog/frontend-engineering/shared-sdk/technical-analysis.json` — Machine-readable `schema_version: "2.3.0"` forensic artifact capturing `baseline_commit_sha`, `ast_metrics` (47 exported symbols), `metadata`, cross-repo contract drift (`11` upstream ABIs vs `8` exported ABIs), 6 security/CI findings, hyperscale bottlenecks, and the `task-hub` evolution roadmap.

### Local Verification Commands
```bash
python3 -m unittest discover -s tests
python3 -m json.tool catalog/frontend-engineering/shared-sdk/technical-analysis.json > /dev/null
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه معماری و تحویل تسک (فارسی)

- **شناسه تسک (`Task-UID`):** `MR-README-00-INTEL-MESH`
- **ایشوی والد:** `WORLD-OF-METARANG/task-hub#100`
- **زیر‌ایشوی مرتبط:** `WORLD-OF-METARANG/audit-engine#5`
- **مخزن پایلوت مرحله صفر (`stage0-pilot`):** `WORLD-OF-METARANG/shared-sdk` (`REPO-007` در کامیت پایه `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`)

### خروجی‌های بایگانی‌شده در `audit-engine`
1. پرونده دوزبانه کالبدشکافی فنی `catalog/frontend-engineering/shared-sdk/FORENSIC_DOSSIER.md` شامل ۶ بخش کامل به زبان انگلیسی و فارسی، دیاگرام‌های `mermaid` توپولوژی و احراز هویت تونل زمان، ممیزی امنیت/ورک‌فلو و نقشه راه مهندسی.
2. فایل ماشین‌خوان `catalog/frontend-engineering/shared-sdk/technical-analysis.json` با اسکیمای `2.3.0` شامل متریک‌های دقیق AST (`۱۲` فایل منبع، `۳٬۲۹۲` خط TS، `۴۷` نماد صادرشده)، انحراف ۳ قرارداد ABI و یافته‌های کارایی فرامقیاس.

</div>
