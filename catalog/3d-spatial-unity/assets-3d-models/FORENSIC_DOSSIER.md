# WORLD-OF-METARANG / `assets-3d-models` (`REPO-030`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage7a-spatial` (`MR-README-00-INTEL-MESH` / `MR-README-03-WAVE3`)  
> **Baseline Commit SHA:** `d777125652905c296981bf145a59dcf4d2b540c7` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/assets-3d-models` (`REPO-030`, `Model3d-Metaverse-Rang (MR-3D-EXEC-V5.0)`, `Dual (CC BY-NC-SA 4.0 + 3DMeta-Shop Commercial)`) — Official `MR-3D-EXEC-V5.0` GitOps 3D Asset Factory & Automated Contract Validator for MetaRang & Ariana Island across 5 ownership tiers (`01-investors-assets` through `05-forked-developments`) and 12 specialized asset categories (`building`, `avatar`, `vehicle` with 10 Unity 6 subtypes, `wearable`, `urban-prop`, `interior-decor`, `foliage-nature`, `tech-gadget`, `art-sculpture`, `modular-kit`, `animation-pack`, `environment-vfx`). Implements binary GLB/glTF polygon/dimension/skeleton inspection, CIELAB `Delta-E` render palette verification, Git LFS enforcement (`<=100MB`), offline Tkinter tester GUI, catalog builder, and HMAC-SHA256 signed webhook dispatch (`X-MetaRang-Signature-256` + `X-MetaRang-Idempotency-Key`) into `WORLD-OF-METARANG/shop-3d-api`.

| Dimension | Verified Ground-Truth Value |
| :--- | :--- |
| **Repository ID & Slug** | `REPO-030` · `WORLD-OF-METARANG/assets-3d-models` |
| **Science Branch** | `3d-spatial-unity` |
| **Execution Plane** | `Spatial-Unity-GIS` (`python-glb-validator-gitops-lfs`) |
| **Criticality Tier** | `Tier-2-Core-Domain` |
| **Audit Readiness** | **`91%`** (`AUDIT-v2026.12.19-R3`) |
| **Baseline Commit SHA** | `d777125652905c296981bf145a59dcf4d2b540c7` |
| **Footprint** | `41` tracked files · `9` non-test modules · `1,432` non-test LOC · `0` test files (`0` executable suites) · `35` indexed exported symbols |
| **Atomic-Lock Peers** | `world-3d-client, shop-3d-api, shop-3d-web, ci-actions` |
| **Bale Working Group** | `repo:assets-3d-models` (`team_chat_id: 4478637823`) |

### 2. Layer-1 & Layer-2 Codebase Anatomy & Symbol Surface

Key entrypoints verified on `origin/main`:
- `scripts/analyze_3d_model.py`
- `scripts/deploy_webhook.py`
- `scripts/generate_catalog.py`
- `scripts/validators/avatar.py`
- `scripts/validators/building.py`
- `scripts/validators/vehicle.py`
- `scripts/validators/generic.py`
- `tools/metarang_3d_tester_gui.py`
- `schemas/category-registry.json`
- `schemas/derivative-config.schema.json`
- `catalog/catalog.json`

Representative indexed symbols (full `35`-symbol snapshot archived in `code-graph/snapshots/repos/assets-3d-models.symbols.json`):

| Symbol | Kind | Source Location |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `load_category_registry` | `function` | `scripts/analyze_3d_model.py:47` |
| `normalize_text` | `function` | `scripts/analyze_3d_model.py:59` |
| `parse_numeric_spec` | `function` | `scripts/analyze_3d_model.py:68` |
| `parse_single_int` | `function` | `scripts/analyze_3d_model.py:84` |
| `parse_hex_list` | `function` | `scripts/analyze_3d_model.py:93` |
| `parse_texture_specs` | `function` | `scripts/analyze_3d_model.py:101` |
| `fetch_github_issue` | `function` | `scripts/analyze_3d_model.py:120` |
| `detect_asset_type_from_labels` | `function` | `scripts/analyze_3d_model.py:137` |
| `parse_issue_body` | `function` | `scripts/analyze_3d_model.py:155` |
| `load_gltf_json` | `function` | `scripts/analyze_3d_model.py:200` |
| `inspect_gltf` | `function` | `scripts/analyze_3d_model.py:215` |
| `hex_to_rgb` | `function` | `scripts/analyze_3d_model.py:289` |
| `rgb_to_lab` | `function` | `scripts/analyze_3d_model.py:294` |
| `delta_e` | `function` | `scripts/analyze_3d_model.py:311` |
| `extract_colors_from_renders` | `function` | `scripts/analyze_3d_model.py:317` |
| `inspect_textures` | `function` | `scripts/analyze_3d_model.py:340` |
| `resolve_citizen_identity` | `function` | `scripts/analyze_3d_model.py:359` |
| `check_with_tolerance` | `function` | `scripts/analyze_3d_model.py:376` |
| `analyze_model_directory` | `function` | `scripts/analyze_3d_model.py:380` |
| `render_markdown_report` | `function` | `scripts/analyze_3d_model.py:605` |
| `main` | `function` | `scripts/analyze_3d_model.py:634` |
| `send_webhook` | `function` | `scripts/deploy_webhook.py:23` |
| `main` | `function` | `scripts/deploy_webhook.py:61` |
| `load_json_safe` | `function` | `scripts/generate_catalog.py:28` |
| `scan_repository` | `function` | `scripts/generate_catalog.py:37` |
| `build_catalog_markdown` | `function` | `scripts/generate_catalog.py:102` |
| `main` | `function` | `scripts/generate_catalog.py:150` |
| `_normalize_bone` | `function` | `scripts/validators/avatar.py:6` |
| `validate` | `function` | `scripts/validators/avatar.py:12` |

### 3. Layer-3 Cross-Repository Protocol & Contract Verification

- **`shop_3d_api_webhook_contract`:** `scripts/deploy_webhook.py` dispatches `event: "model.published"` with `X-MetaRang-Signature-256: sha256=<hmac>`, `X-MetaRang-Idempotency-Key: <commit_sha>`, `X-MetaRang-Schema-Version: 5.0.0`, and `product-detail.json` using 3x exponential backoff into `WORLD-OF-METARANG/shop-3d-api`.
- **`world_3d_client_asset_contract`:** Vehicle node naming (`Wheel_FL/FR/RL/RR`, `SteeringWheel`, `Seat_Driver`, `Rotor_Main`, `Hull`, `Deck_Main`) and Ready Player Me humanoid bones (`validators/avatar.py`, `validators/vehicle.py`, `schemas/category-registry.json`) directly mirror Unity 6 prefabs in `world-3d-client`.
- **`ci_actions_3d_gate_contract`:** `ci-actions@v2` `domain-pr-gates / gate-3d-v5-analysis` invokes `scripts/analyze_3d_model.py` on 3D asset Pull Requests; `catalog/catalog.json` currently records `0` published entries on `main`.

### 4. Layer-4 Security, Privacy, Transport & Zero-Override CI Forensics

| Finding ID | Severity | File / Line Anchor | Forensic Evidence & Impact |
| :--- | :---: | :--- | :--- |
| `SEC-A3D-01` | **HIGH** | `schemas/category-registry.json:175-270; scripts/validators/` | **Schema-to-implementation plugin drift for 9 of 12 asset categories** — `schemas/category-registry.json` declares dedicated validator module paths (`scripts/validators/wearable.py`, `urban_prop.py`, `interior_decor.py`, `foliage_nature.py`, `tech_gadget.py`, `art_sculpture.py`, `modular_kit.py`, `animation_pack.py`, `environment_vfx.py`) that do not exist on disk; runtime silently routes them to `scripts/validators/generic.py`. |
| `SEC-A3D-02` | **HIGH** | `scripts/analyze_3d_model.py:340-356` | **KTX2 / Basis Universal texture validation blindness** — `inspect_textures()` whitelists `.ktx2`, `.exr`, and `.hdr` in `valid_exts`, but line 349 only decodes dimensions via Pillow for `.png/.jpg/.jpeg/.webp`. Consequently, `.ktx2` textures bypass resolution caps (`max_dim` stays `0` -> `N/A`) and 7-tier Basis Universal/UASTC/ETC1S header verification. |
| `SEC-A3D-03` | **HIGH** | `scripts/deploy_webhook.py:37,65,68; scripts/apply-branch-protection.sh:4-5` | **Unvalidated webhook URL scheme (`urllib.request.urlopen`) & legacy `iranpsc/Model3d-Metaverse-Rang` references** — `send_webhook()` passes `THREEDMETA_WEBHOOK_URL` directly to `urllib.request.urlopen()` without enforcing `https://` scheme or host allowlist (SSRF / `file://` scheme risk in misconfigured environments); `apply-branch-protection.sh:4-5` and `deploy_webhook.py:65` still default to legacy `iranpsc/Model3d-Metaverse-Rang`. |
| `SEC-A3D-04` | **MEDIUM** | `requirements.txt:1; .github/workflows/metarang-core.yml:16-36; scripts/generate_catalog.py` | **Zero automated pytest tests, unpinned `pillow>=10.0.0`, and CI `ai-spec-gate` missing `security-gate`** — Zero unit tests cover GLB binary parsing, Delta-E color tolerances, validator plugins, or webhook HMAC signatures; `generate_catalog.py` lacks `--help`/`argparse` guards (executing write side effects immediately on `--help`); `.github/workflows/metarang-core.yml` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`. |

### 5. Testing & Runtime Verification Baseline

- **Observed Test Status:** 0 automated pytest/unittest tests (`0` test files); all 9 Python scripts (`1,432` LOC) pass `python3 -m py_compile` with `0` syntax errors, and `analyze_3d_model.py --help` / `deploy_webhook.py --help` exit `0`.
- **Primary Stack:** Python 3.12 (Pillow >=10.0.0, Tkinter GUI, PyInstaller), glTF 2.0 / GLB Binary Parser, CIELAB Delta-E Color Auditor, 12-Category JSON Schema Plugin Registry, HMAC-SHA256 Webhook Dispatcher to shop-3d-api, Git LFS (<=100MB)

### 6. Prioritized Engineering Evolution Roadmap (`task-hub`-Ready Work Packages)

| Proposed `Task-UID` | Priority | Target Repo & Atomic Peer | Concrete Acceptance Criteria | Exact Verification Command |
| :--- | :---: | :--- | :--- | :--- |
| `MR-A3D-01-KTX2-VALIDATOR` | **P0** | `WORLD-OF-METARANG/assets-3d-models (atomic peer: world-3d-client)` | Implement pure-Python KTX2 binary header parser (`\xABKTX 20\xBB\r\n\x1A\n`, `pixelWidth`, `pixelHeight`, `supercompressionScheme`, `vkFormat`) in `scripts/analyze_3d_model.py:340-356` to enforce 7-tier KTX2/Basis Universal resolution budgets, and reconcile `schemas/category-registry.json` `validator_module` paths with `scripts/validators/generic.py`. | `python3 -m pytest -v tests/test_ktx2_and_validators.py` |
| `MR-A3D-02-WEBHOOK-TESTS-CI` | **P1** | `WORLD-OF-METARANG/assets-3d-models (atomic peer: shop-3d-api, ci-actions)` | Enforce strict `https://` URL validation in `scripts/deploy_webhook.py`, migrate legacy `iranpsc/Model3d-Metaverse-Rang` defaults to `WORLD-OF-METARANG/assets-3d-models`, add `argparse` to `generate_catalog.py`, pin `requirements.txt`, add unit tests for all 4 validator modules + webhook HMAC signing, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). | `python3 -m unittest discover -s tests -v && ! grep -q 'iranpsc/Model3d-Metaverse-Rang' scripts/apply-branch-protection.sh scripts/deploy_webhook.py` |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و ممیزی معماری (فارسی)

### ۱. هویت اجرایی و طبقه‌بندی چهاربعدی
مخزن **`WORLD-OF-METARANG/assets-3d-models`** (`REPO-030`) در شاخه علمی **`3d-spatial-unity`**، لایه اجرایی **`Spatial-Unity-GIS`** و سطح حیاتی **`Tier-2-Core-Domain`** با امتیاز آمادگی **`91%`** روی کامیت پایه `d777125652905c296981bf145a59dcf4d2b540c7` ممیزی شد. کارخانه رسمی گیت‌آپس مدل‌های سه‌بعدی و موتور اعتبارسنجی خودکار (`MR-3D-EXEC-V5.0`) برای متاورس رنگ و جزیره آریانا در ۵ لایه مالکیت و ۱۲ دسته‌بندی تخصصی (`building`، `avatar`، `vehicle` با ۱۰ زیرنوع Unity 6، `wearable`، `urban-prop`، `interior-decor`، `foliage-nature`، `tech-gadget`، `art-sculpture`، `modular-kit`، `animation-pack` و `environment-vfx`). شامل ممیزی باینری GLB/glTF (پالیگان، ابعاد، اسکلت RPM)، انطباق رنگ CIELAB `Delta-E`، ردیابی Git LFS (تا ۱۰۰ مگابایت)، ابزار گرافیکی آفلاین Tkinter، سازنده کاتالوگ و ارسال وب‌هوک امضاشده با HMAC-SHA256 (`X-MetaRang-Signature-256`) به `WORLD-OF-METARANG/shop-3d-api`.

- **ابعاد کد منبع:** `41` فایل ردیابی‌شده، `9` ماژول غیرتست (`1,432` خط کد)، `0` فایل تست/خودآزمون و `35` نماد استخراج‌شده در `code-graph`.
- **همسایگان قفل اتمی:** `world-3d-client, shop-3d-api, shop-3d-web, ci-actions` · **گروه بله:** `4478637823`.

### ۲. یافته‌های کلیدی امنیتی، پروتکلی و بدهی فنی
- **`SEC-A3D-01` (HIGH) — `schemas/category-registry.json:175-270; scripts/validators/`:** Schema-to-implementation plugin drift for 9 of 12 asset categories.
- **`SEC-A3D-02` (HIGH) — `scripts/analyze_3d_model.py:340-356`:** KTX2 / Basis Universal texture validation blindness.
- **`SEC-A3D-03` (HIGH) — `scripts/deploy_webhook.py:37,65,68; scripts/apply-branch-protection.sh:4-5`:** Unvalidated webhook URL scheme (`urllib.request.urlopen`) & legacy `iranpsc/Model3d-Metaverse-Rang` references.
- **`SEC-A3D-04` (MEDIUM) — `requirements.txt:1; .github/workflows/metarang-core.yml:16-36; scripts/generate_catalog.py`:** Zero automated pytest tests, unpinned `pillow>=10.0.0`, and CI `ai-spec-gate` missing `security-gate`.

### ۳. بسته‌های کاری آماده ثبت در `task-hub`
- **`MR-A3D-01-KTX2-VALIDATOR` (P0):** Implement pure-Python KTX2 binary header parser (`\xABKTX 20\xBB\r\n\x1A\n`, `pixelWidth`, `pixelHeight`, `supercompressionScheme`, `vkFormat`) in `scripts/analyze_3d_model.py:340-356` to enforce 7-tier KTX2/Basis Universal resolution budgets, and reconcile `schemas/category-registry.json` `validator_module` paths with `scripts/validators/generic.py`. — دستور راستی‌آزمایی: `python3 -m pytest -v tests/test_ktx2_and_validators.py`
- **`MR-A3D-02-WEBHOOK-TESTS-CI` (P1):** Enforce strict `https://` URL validation in `scripts/deploy_webhook.py`, migrate legacy `iranpsc/Model3d-Metaverse-Rang` defaults to `WORLD-OF-METARANG/assets-3d-models`, add `argparse` to `generate_catalog.py`, pin `requirements.txt`, add unit tests for all 4 validator modules + webhook HMAC signing, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). — دستور راستی‌آزمایی: `python3 -m unittest discover -s tests -v && ! grep -q 'iranpsc/Model3d-Metaverse-Rang' scripts/apply-branch-protection.sh scripts/deploy_webhook.py`

</div>
