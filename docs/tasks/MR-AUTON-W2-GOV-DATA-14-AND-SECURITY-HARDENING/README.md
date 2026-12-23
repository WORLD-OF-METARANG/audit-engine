# Task Handoff — `MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING`

- **Repository:** `WORLD-OF-METARANG/audit-engine`
- **Parent Hub Issue:** `WORLD-OF-METARANG/task-hub#183`
- **Sub-Issue:** `WORLD-OF-METARANG/audit-engine#30`
- **Citizen-ID:** `HM-2000001`

## English Summary
Eliminates the `CRITICAL` `A05-03` Gemini CLI RCE/exfiltration vector in `engine/cloud_gemini_7lang_worker.py` and `.github/workflows/cloud-gemini-7lang-readme-sync.yml`:
- Removes `@google/gemini-cli`, `--skip-trust`, `folderTrust: false`, and `os.environ` handoff.
- Introduces modular helpers (`<= 140 LOC` each per `AE-MOD-01`): `engine/gemini_rest_client.py`, `engine/llm_prompt_isolation.py`, `engine/llm_output_guard.py`, `engine/repo_index_resolver.py`, `engine/repo_workspace.py`.
- Enforces `x-goog-api-key` header-only auth, `GEMINI_API_KEY_POOL` rotation across `gemini-2.5-flash` -> `gemini-2.5-flash-lite`, `system_instruction` separation, `<untrusted_repo_content>` XML isolation, fail-closed secret output scanning, dynamic `repo-registry.json` resolution, and least-privilege workflow step env scoping.

## خلاصه فارسی
حذف آسیب‌پذیری بحرانی `A05-03` (اجرای ناامن `@google/gemini-cli --skip-trust` و نشت متغیرهای محیطی) و جایگزینی آن با کلاینت Stateless HTTPS REST با هدر `x-goog-api-key`، چرخش کلید و مدل (`gemini-2.5-flash` -> `gemini-2.5-flash-lite`)، ایزوله‌سازی پرامپت با `system_instruction` و تگ `<untrusted_repo_content>`، اسکن خروجی برای جلوگیری از نشت کلیدها، و خواندن پویا از `repo-registry.json`.
