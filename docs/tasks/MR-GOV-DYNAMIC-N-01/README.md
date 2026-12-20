# Task Handoff — `MR-GOV-DYNAMIC-N-01` (`WORLD-OF-METARANG/audit-engine`)

> **Task-UID:** `MR-GOV-DYNAMIC-N-01` · **Master Hub Issue:** [`WORLD-OF-METARANG/task-hub#114`](https://github.com/WORLD-OF-METARANG/task-hub/issues/114)  
> **Specialist:** `@hosseinqadiri` (`Citizen-ID: HM-2000001`)

## English Summary — Dynamic `N`-Repository Architecture (`40 → 500+`) & 7 Ratified Governance Metrics
- **Dynamic Registry & Catalog Resolution:** Replaced hardcoded `40`-repository and `408`-signal locks in `engine/ten_layer_auditor.py`, `engine/evidence_pack_builder.py`, `engine/operational_flow_probes.py`, `engine/badge_generator.py`, `mcp/polyrepo-stdio-server.mjs`, and unit tests with dynamic resolution (`len(active_repositories)`). Preserved backward-compatible file aliases (`registry/repos-40.json` + canonical `registry/repos-registry.json`, `catalog/index-40-repos.json` + canonical `catalog/index-repos.json`).
- **10-Control-Plane Weights & 7 Governance Metrics (`engine/governance_metrics.py`):** Codified the 10-Control-Plane weights (`task-hub: 22%`, `ci-actions: 14%`, `audit-engine: 12%`, `executive-specs: 10%`, `repo-topology: 10%`, `github-bale-router: 10%`, `code-graph: 7%`, `ai-mcp-server: 6%`, `metarang-media: 5%`, `.github: 4%`) and deterministic computation of `GPI`, `CDR`, `AOR`, `TTFG`, `BRI`, `CCR`, and `DCR` across Tier 1–4 IoT/Edge/Web/XR.

## خلاصه فنی (فارسی) — معماری پویا `N` مخزن و ۷ متریک حاکمیتی
- **حذف قفل‌های ایستا ۴۰ مخزنی:** تمامی بررسی‌های ثابت `40` و `408` در `audit-engine` به مقیاس پویا از `40` تا `500+` مخزن ارتقا یافتند، در حالی که مسیرهای سازگار با نسخه‌های قبل (`index-40-repos.json` و `repos-40.json`) حفظ شده‌اند.
- **۷ شاخص مصوب حاکمیت مهندسی:** وزن‌های ده‌گانه کنترل‌پلین (جمع ۱۰۰٪) و محاسبه قطعی ۷ متریک `GPI`، `CDR`، `AOR`، `TTFG`، `BRI`، `CCR` و `DCR` پیاده‌سازی و با تست واحد (`N=40` و شبیه‌سازی `N=500`) راستی‌آزمایی شدند.

## Verification
```bash
PYTHONPATH=. python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B engine/ten_layer_auditor.py --validate-only
```
