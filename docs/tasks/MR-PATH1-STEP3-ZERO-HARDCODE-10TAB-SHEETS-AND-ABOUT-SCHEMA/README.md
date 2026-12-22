# Task Handoff — `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`

- **Task-UID:** `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#152`
- **Sub-Issue:** `WORLD-OF-METARANG/audit-engine#22`

## English Summary
- Added `engine/modular_anti_hardcode_auditor.py` implementing Living Constitution `v2.3.0` (`GOV-MODULAR-07`) checks:
  - `AE-MOD-01`: `.gs` module ceiling (`<= 140 LOC`) and newly added operational script ceiling (`<= 300 LOC`).
  - `AE-HC-02`: Anti-hardcode detector vetoing hardcoded org repo counts (`39`/`40`/`41`), static repo-slug arrays, and hardcoded sheet column maps outside `schema/`.
  - `AE-ISO-03`: Single-responsibility blast-radius isolation check on `.gs` modules.
  - `AE-SIM-04`: Mandatory Node `vm` `SpreadsheetApp` simulator pass verification on `.gs` / `master-sheet-contract.json` changes.
- Added unit tests in `tests/test_modular_anti_hardcode_auditor.py`.

## خلاصه فارسی
<div dir="rtl">

ماژول `engine/modular_anti_hardcode_auditor.py` همراه با تست‌های واحد در `tests/test_modular_anti_hardcode_auditor.py` جهت اعمال قواعد چهارگانه قانون اساسی `v2.3.0` (`AE-MOD-01`، `AE-HC-02`، `AE-ISO-03` و `AE-SIM-04`) در `audit-engine` پیاده‌سازی شد.

</div>

## Local Verification
```bash
pytest -v tests/
```
