# MR-README-00-INTEL-MESH — Staged Forensic Catalog Vault (`20/40` Repositories · Stages 0–5a + `MR-XP-BALE-NOTIFY-01`)

## English Architecture & Handoff Summary

- **Task-UID:** `MR-README-00-INTEL-MESH`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#100`
- **Linked Sub-Issue:** `WORLD-OF-METARANG/audit-engine#5`
- **Audit Release:** `AUDIT-v2026.12.19-R3` · **Schema Version:** `2.3.0`

### Incremental Staged Deliverables Archived in PR #10 (`20/40` Repositories)
1. **`stage0-pilot` (`frontend-engineering`, 1 repo):** `shared-sdk` (`REPO-007`).
2. **`stage1-devops` (`devops-cybersecurity`, 5 repos):** `audit-engine`, `ci-actions`, `github-bale-router`, `security-http3-api`, `.github`.
3. **`stage2-arch` (`architecture-topology`, 5 repos):** `task-hub`, `repo-topology`, `core-algorithms`, `shared-contracts`, `executive-specs`.
4. **`stage3-ai-mcp` (`ai-agents-mcp`, 4 repos):** `code-graph`, `metarang-media`, `ai-mcp-server`, `ai-npc-engine`.
5. **`stage4-ui-i18n` (`ui-ux-design-systems`, 2 repos):** `i18n-engine` (`REPO-024`), `ui-ux` (`REPO-018`).
6. **`stage5a-portals` (`frontend-engineering`, 3 repos):**
   - `web-nextjs` (`REPO-012`, baseline `2131b66eb100...`)
   - `app-reactjs` (`REPO-013`, baseline `87e3b0572173...`)
   - `sso-web` (`REPO-014`, baseline `24f44ac2864a...`)
7. **Forensic Addendum (`MR-XP-BALE-NOTIFY-01`):** Line-level root-cause trace and signed HMAC-SHA256 `POST /api/xp-award` 6-field notification specification appended to both `catalog/architecture-topology/task-hub/{FORENSIC_DOSSIER.md,technical-analysis.json}` and `catalog/devops-cybersecurity/github-bale-router/{FORENSIC_DOSSIER.md,technical-analysis.json}`.

### Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
find catalog -name 'FORENSIC_DOSSIER.md' | wc -l
```

---

<div dir="rtl" lang="fa-IR">

## خلاصه معماری و تحویل تسک (فارسی)

- **شناسه تسک (`Task-UID`):** `MR-README-00-INTEL-MESH`
- **ایشوی والد:** `WORLD-OF-METARANG/task-hub#100`
- **زیر‌ایشوی مرتبط:** `WORLD-OF-METARANG/audit-engine#5`

### اقلام تحویلی مرحله‌ای در PR #10 (`۲۰ از ۴۰` مخزن)
پرونده‌های کالبدشکافی دوزبانه (`FORENSIC_DOSSIER.md`) و تحلیل ماشین‌خوان نسخه `2.3.0` (`technical-analysis.json`) برای مراحل صفر تا ۵الف (`stage5a-portals`: مخازن `web-nextjs`، `app-reactjs` و `sso-web`) به همراه ضمیمه کالبدشکافی و مشخصات فنی فراخوانی امضاشده HMAC در **`MR-XP-BALE-NOTIFY-01`** در پرونده‌های `task-hub` و `github-bale-router` بایگانی و با تست‌های واحد تایید شدند.

</div>
