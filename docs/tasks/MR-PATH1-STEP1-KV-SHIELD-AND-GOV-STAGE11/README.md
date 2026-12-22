# Task Handoff: `MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11` (`audit-engine`)

- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#145`
- **Sub-Issue:** `WORLD-OF-METARANG/audit-engine#20`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
1. Added Grafana `k6` Stage Auth, SSO Redirect & Session Audit suite under `perf_k6/`:
   - `perf_k6/scripts/auth-sso-redirect-and-session.k6.js`: Probes same-origin deep-link `redirect_to`/`back_url`, untrusted cross-origin rejection, auth cookie root `Path=/`, case-insensitive Citizen-ID (`hm-2000001` vs `HM-2000001`), and emits `<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` with `thresholds_passed`, `unexpected_403`, `unexpected_5xx`, and `staging_sha`.
   - `perf_k6/configs/stage-auth-thresholds.json`: Strict `AUD-05` zero-tolerance thresholds (`unexpected_403: count==0`, `unexpected_5xx: count==0`, `p(95)<750ms`, 90% CPU/RAM circuit breaker).
2. Added 40-char SHA-pinned `.github/workflows/stage-k6-auth-audit.yml` integrating `perf_k6/adaptive_scheduler.py` circuit breaker and append-only PR evidence comment emission (`0` `PATCH` edits).
3. Added regression tests `tests/test_perf_k6_auth_spec.py`.

## فارسی — خلاصه تحویلی
1. افزودن مجموعه تست بار و احراز هویت Grafana `k6` (`perf_k6/scripts/auth-sso-redirect-and-session.k6.js` و `perf_k6/configs/stage-auth-thresholds.json`) با صدور شواهد `METARANG-STAGE-K6-EVIDENCE` برای قاعده `AUD-05`.
2. افزودن ورک‌فلو پین‌شده ۴۰ کاراکتری `.github/workflows/stage-k6-auth-audit.yml` با اتصال به مدارشکن `adaptive_scheduler.py` (سقف ۹۰٪ CPU/RAM) و ثبت دیدگاه پیوست‌شونده بدون `PATCH`.
3. افزودن تست‌های رگرسیون در `tests/test_perf_k6_auth_spec.py`.

## Verification Commands
```bash
python3 -B -m pytest -v tests/
```
