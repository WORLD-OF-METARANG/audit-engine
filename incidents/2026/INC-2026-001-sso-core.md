# Forensic Incident & Surgical Purge Report — `INC-2026-001` (`WORLD-OF-METARANG/sso-core`)

> **Incident ID:** `INC-2026-001` · **Severity:** `CRITICAL` (`-800 XP` base)  
> **Task-UID:** `MR-SSO-SEC-01` · **Hub Issue:** `WORLD-OF-METARANG/task-hub#108` · **Repo Issue:** `WORLD-OF-METARANG/sso-core#55`  
> **Governance Protocol:** `GOV-PROTO-2026-001` (`executive-specs/governance/ACCOUNTABILITY_AND_SURGICAL_PURGE_PROTOCOL.md`)  
> **Purge Authorization:** `Purge-Authorized-By: Hossein Qadiri | @hosseinqadiri | Citizen-ID: HM-2000001`  
> **Resume Sync Status:** `STAGED_FOR_PROFILE_ENGINE` (`task-hub/ledger/accountability-log.json`)  
> **Redaction Policy:** Strictly redacted — ZERO raw email addresses, password hashes, PII rows, or OAuth client secrets from the purged SQL dumps are logged or stored in this archive.

---

## 1. Executive Summary (English)

During forensic audit baseline `AUDIT-v2026.12.19-R3`, `WORLD-OF-METARANG/sso-core` (public repository) was found to contain **three full MySQL `--all-databases` backup dumps** (`15,303,795` bytes combined) committed to `origin/main` in November 2026. Under ratified protocol `GOV-PROTO-2026-001`, this record permanently archives the pre-purge git commit attribution, PR review/merge liability check, SHA-256 fingerprints of the 3 excised blobs, baseline SHA-256 integrity manifest of all 9 preserved legitimate DDL schema/migration `.sql` files, and educational engineering remediation analysis prior to surgical history excision via `git filter-repo`.

---

## 2. Pre-Purge Git Attribution & Reviewer / Merger Liability (`Preview Miss`)

### 2.1 Introducing Commits & Pull Requests

| Target Dump File | Size (Bytes) | SHA-256 Digest | Introducing Commit SHA | Git Author & Email | GitHub Login (ID) | Timestamp | PR # | PR Merger | Formal Reviews |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| `ssogo-backup.sql` | `5,001,398` | `eb5847c14c004f30e6eba9e5a47ef090024ec5ab45c131870d25a2650b90c235` | `9e562ea0b743c6a64e0ee1e5895888afc9a748b1` | `mraura-dev` (`mrauradev@gmail.com`) | `@mraura-dev` (`333263825`) | `2026-11-05T17:26:11+03:30` | `#27` (`fix: oauth-return`) | `@mraura-dev` (Self-Merged) | `0` |
| `ssogo-backup.sql.gz` | `1,338,307` | `3384fae5b916f79f405d7d41102669edb6870076ec7f2362d2f71ec6074691e2` | `9e562ea0b743c6a64e0ee1e5895888afc9a748b1` | `mraura-dev` (`mrauradev@gmail.com`) | `@mraura-dev` (`333263825`) | `2026-11-05T17:26:11+03:30` | `#27` (`fix: oauth-return`) | `@mraura-dev` (Self-Merged) | `0` |
| `mysql_backup_2026-11-06_10-21-27.sql` | `8,964,090` | `de92041698c9186a45cbc2bba9756641fb292a7cc41312ffdc28baa14e1e68de` | `2e104bb1f34db13479b7d00139e491dd034d26f4` | `mraura-dev` (`mrauradev@gmail.com`) | `@mraura-dev` (`333263825`) | `2026-11-13T18:15:33+03:30` | `#29` (`fix: user code assignment`) | `@hosseinqadiri` (`HM-2000001`) | `0` |

### 2.2 Redacted Aggregate Exposure Metrics (Zero Raw Secrets/PII Logged)

| Dump File | Lines | Databases | `CREATE TABLE` Count | `INSERT INTO` Tables | Approx. Total Rows | Sensitive Table Classes Observed (Aggregates Only) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `mysql_backup_2026-11-06_10-21-27.sql` | `1,573` | `2` | `46` | `24` | `~171,418` | `mysql.user` (~6), `users` (~745), `personal_infos` (~744), `oauth_clients` (~18), `oauth_access_tokens` (~2,150), `oauth_refresh_tokens` (~11,297) |
| `ssogo-backup.sql` | `2,401` | `2` | `56` | `31` | `~151,116` | `mysql.user` (~6), `users` (~712), `personal_infos` (~712), `oauth_clients` (~17), `sessions` (~3), `mail_outbox` (~6), `wallets` (~4) |
| `ssogo-backup.sql.gz` | `2,401` (unpacked) | `2` | `56` | `31` | `~151,116` | Compressed mirror of `ssogo-backup.sql` |

### 2.3 Resume-Binding Accountability Calculation (`GOV-PROTO-2026-001`)

- **Responsible Contributor:** `@mraura-dev` (`git: mraura-dev <mrauradev@gmail.com>`, GitHub User ID `333263825`, `citizen_id: "PENDING_CITIZEN_BINDING"`)
  - Severity: `CRITICAL` · Occurrence `#1` (`1.0x`) · Base Penalty: **`-800 XP`**
  - `Self-Remediated` Eligibility: `75%` forgiveness (`-200 XP` net + `Self-Remediated` badge) if author delivers fix + regression test; current status: remediated via executive emergency purge (`self_remediated: false`).
  - `resume_sync_status`: `STAGED_FOR_PROFILE_ENGINE`
- **Reviewer / Merger Shared Liability (`Preview Miss`, `33%`):**
  - PR `#27`: Self-merged by `@mraura-dev` with `0` external reviewers (`preview_miss_reviewer: null`).
  - PR `#29`: Merged by `@hosseinqadiri` (`HM-2000001`) with `0` formal PR reviews -> **`Preview Miss` recorded at `33%` (`-264 XP`)** under zero-exception executive parity.
- **Finder Bounty Credit:** `@hosseinqadiri` (`HM-2000001`, `AUDIT-v2026.12.19-R3` discovery) — `CRITICAL` `2.5x` tier (`+2,000 XP`, `Verified Security/Architecture Researcher`).

---

## 3. Baseline Integrity Manifest — 9 Preserved Legitimate Schema / Migration `.sql` Files

All 9 intentional DDL schema/migration files MUST retain byte-for-byte identical SHA-256 digests before and after the hardening PR and surgical history purge:

| # | Preserved Schema / Migration Path | Baseline Pre-Purge SHA-256 Digest |
| :---: | :--- | :--- |
| 1 | `internal/infrastructure/mysql/features.sql` | `32a9f61bc1fdfc672678e6135d5a883d95cc2ff789a72fd6560e3b61272c9f78` |
| 2 | `internal/infrastructure/mysql/legacy_sessions.sql` | `87e7f938ea6f4163d979ef9b0d79c4d15f618dbd8748562042ef6c5388bc6c26c` |
| 3 | `internal/infrastructure/mysql/migrations/001_features.sql` | `cbcfd7448b2f92ff1ac700976f3560e877fe98127149282569e488f326a3d8d7` |
| 4 | `internal/infrastructure/mysql/migrations/001_schema.sql` | `ed0c410099857696d685af747962f966114b89c0ccb9dfb2bc707ef3230822ef` |
| 5 | `internal/infrastructure/mysql/oauth.sql` | `430c3340d1da214744b0345d821592df0d726f7350d15c4dc3169b9ef69b3fd3` |
| 6 | `internal/infrastructure/mysql/operations.sql` | `8bef349c5e8b6a4b895c0469206be8f372763ea051f557212c22ee90f934b55c` |
| 7 | `internal/infrastructure/mysql/schema.sql` | `acaf5c2e2bb2b195152e311508bf3b3389d22f5d691abf5e5a412cf160dcc427` |
| 8 | `internal/infrastructure/sqlite/features.sql` | `781ff9c83cc22767bedb6c90f9ea1e9769a2fbcb207f6dd104a0fb198061a240` |
| 9 | `internal/infrastructure/sqlite/schema.sql` | `1a74e6c1f7ab2d94e86f083806cc8317fba52987e9f38407cdacf54939a67846` |

---

## 4. Surgical History Rewrite Checkpoints (`git filter-repo`)

- **Pre-PR Original `origin/main` HEAD SHA:** `480d7e955265fd3e793bde48ddfc09fde9a6720a`
- **Pre-Purge Post-PR-#56 `origin/main` HEAD SHA:** `05574197d7aa9266315c8a1e44d858127581fa1c` (`WORLD-OF-METARANG/sso-core#56` squash-merged with `0` CI failures)
- **Post-Purge Cleaned `origin/main` HEAD SHA:** `0b94492e769cc2e1ae3839707b14a549df552d22` (`74/74` commits preserved, `0` dump objects in `main` history, `9/9` schema `.sql` SHA-256 digests verified identical, `go test ./...` `PASS`, `main` branch protection restored & verified)

---

## 5. Educational Root-Cause & Remediation Analysis (Anti-Pattern vs. Secure Pattern)

| Dimension | Observed Anti-Pattern (Root Cause) | Required Secure Engineering Pattern |
| :--- | :--- | :--- |
| **Database Backups** | Exporting full `--all-databases` dumps into the working tree root and committing via blanket `git add .` | Store backups exclusively in encrypted out-of-band object storage / KMS vaults outside Git repositories; never stage untracked artifacts blindly. |
| **`.gitignore` Discipline** | No `.sql` / archive dump exclusion patterns in `.gitignore` | Deny `*.sql`, `*.sql.gz`, `*.sql.bz2`, `*.sql.xz`, `*.dump`, `*.bak`, `backups/` by default and explicitly allowlist schema directories (`!internal/infrastructure/mysql/*.sql`, `!internal/infrastructure/mysql/migrations/*.sql`, `!internal/infrastructure/sqlite/*.sql`). |
| **Automated CI Regression Guard** | Relying solely on manual human diff inspection for multi-megabyte files | Enforce `internal/infrastructure/security_dump_guard_test.go` in `go test ./...` so CI deterministically fails on any dump archive or `INSERT INTO` credential markers outside approved DDL paths. |
| **Branch Protection & Review** | Self-merging PR `#27` and merging PR `#29` with `0` formal approving reviews | Enforce `required_pull_request_reviews` (`required_approving_review_count: 1`, `dismiss_stale_reviews: true`, `require_code_owner_reviews: true`) and all 4 `ci-actions@v2` status checks. |
| **Post-Exposure Containment** | Treating `git rm` on HEAD as sufficient after a public leak | Execute surgical `git filter-repo` history excision AND rotate every exposed OAuth `client_secret`, JWT RSA signing key, MySQL credential, active session/refresh token, and force password resets for impacted legacy accounts. |

---

<div dir="rtl" lang="fa-IR">

## ۶. گزارش رسمی کالبدشکافی و پاک‌سازی جراحی (فارسی — `INC-2026-001`)

- **شناسه رخداد:** `INC-2026-001` · **شدت:** `CRITICAL` (جریمه پایه `-800 XP`)
- **مجوز اجرایی پاک‌سازی:** `Purge-Authorized-By: Hossein Qadiri | @hosseinqadiri | Citizen-ID: HM-2000001`
- **مخزن هدف:** `WORLD-OF-METARANG/sso-core` (عمومی `PUBLIC`) · متصل به `task-hub#108` و `sso-core#55`
- **خلاصه انتساب گیت پیش از پاک‌سازی:**
  1. فایل‌های `ssogo-backup.sql` (`5,001,398` بایت) و `ssogo-backup.sql.gz` (`1,338,307` بایت) در کامیت `9e562ea0b743c6a64e0ee1e5895888afc9a748b1` توسط `@mraura-dev` در تاریخ `2026-11-05` از طریق PR `#27` (خودادغام‌شده با ۰ بازبینی) وارد `main` شدند.
  2. فایل `mysql_backup_2026-11-06_10-21-27.sql` (`8,964,090` بایت) در کامیت `2e104bb1f34db13479b7d00139e491dd034d26f4` توسط `@mraura-dev` در تاریخ `2026-11-13` از طریق PR `#29` (ادغام‌شده توسط `@hosseinqadiri` بدون بازبینی رسمی) وارد `main` شد.
- **ثبت مسئولیت رزومه‌ای مطابق `GOV-PROTO-2026-001`:**
  - جریمه پایه نویسنده (`@mraura-dev`، `citizen_id: PENDING_CITIZEN_BINDING`): **`-800 XP`** (در وضعیت `STAGED_FOR_PROFILE_ENGINE` جهت اتصال خودکار پس از راه‌اندازی موتور رزومه).
  - مسئولیت مشترک ادغام‌کننده (`Preview Miss` با وزن `33%` بر روی PR `#29`): **`-264 XP`** ثبت‌شده برای `@hosseinqadiri` (`HM-2000001`) بدون هیچ استثنای مدیریتی.
  - حفظ کامل گراف تاریخچه گیت و تطابق ۱۰۰ درصدی اثر انگشت `SHA-256` هر ۹ فایل معتبر اسکیما و مایگریشن در مسیرهای `internal/infrastructure/{mysql,sqlite}/`.
  - **اصل محرمانگی مطلق:** هیچ ایمیل، هش گذرواژه، ردیف PII یا سکرت OAuth خام از فایل‌های دامپ در این سند ذخیره نشده است.

</div>
