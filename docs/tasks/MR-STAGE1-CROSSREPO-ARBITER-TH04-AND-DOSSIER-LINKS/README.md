# MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS — Canonical 41-Repo Forensic Dossier URL Index

- **Master Hub Issue:** https://github.com/WORLD-OF-METARANG/task-hub/issues/139
- **Sub-Issue:** https://github.com/WORLD-OF-METARANG/audit-engine/issues/18
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## فارسی — خلاصه تحویل
- فایل ماشینی `catalog/dossier-url-index.json` توسط `engine/dossier_url_index.py` برای تمامی **۴۱ مخزن فعال** سازمان تولید و راستی‌آزمایی شد.
- هر ورودی شامل مسیر دقیق `catalog/<category>/<repo_slug>/FORENSIC_DOSSIER.md`، فایل `technical-analysis.json`، لینک کامل کلیک‌پذیر `https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/...` و چک‌سام `SHA-256` است.
- تست رگرسیون `tests/test_dossier_url_index.py` وجود فیزیکی تمام ۴۱ پرونده و تطابق لینک پرونده `repo-topology` (`SEC-RT-02`) را به صورت مسدودکننده (Blocking) در CI تضمین می‌کند.

## English — Deliverable Summary
- Added `engine/dossier_url_index.py` and generated canonical `catalog/dossier-url-index.json` mapping all **41/41** active repositories to verified `FORENSIC_DOSSIER.md` and `technical-analysis.json` paths + clickable GitHub blob URLs on `main`.
- Added blocking regression test `tests/test_dossier_url_index.py` verifying 41/41 parity against `catalog/index-repos.json`, exact URL format (`https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/catalog/.../FORENSIC_DOSSIER.md`), and `SEC-RT-02` (`repo-topology`) dossier resolution.

## Verification Commands
```bash
python3 engine/dossier_url_index.py
python3 -m unittest discover -s tests -v
python3 -m pytest -v tests/
```
