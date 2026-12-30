# WORLD-OF-METARANG / `threejs` (`REPO-042`) — Bilingual Genesis Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage-genesis-ms-org-3d-showcase` (`MR-INFRA-ORG-MILESTONE-AND-THREEJS-BOOTSTRAP-01`)
> **Baseline Commit SHA:** `ebdb14dfc04a4ad488b2ec03d867ddf4ae7eeaf4` (`origin/main`)
> **Auditor:** `hosseinqadiri` (Citizen-ID `HM-2000001`)

## PART I — ENGLISH
> **Status:** `STAGED` · **Science:** `SCI-04` (`3d-spatial-unity`) · **Milestone:** `MS-ORG-3D-SHOWCASE-V1` · **Bootstrap Task:** `MR-INFRA-ORG-MILESTONE-AND-THREEJS-BOOTSTRAP-01`

## 1. Baseline (Genesis Commit)
| Control | State |
|---|---|
| License | `AGPL-3.0-only` |
| CI caller | `.github/workflows/metarang-core.yml` → `ci-actions@v2` (workflow-root `permissions: {}`) |
| Branch protection | `MetaRang Main Governance Ruleset` on `~DEFAULT_BRANCH`, 0 human bypass actors |
| Dependabot automated security fixes | Disabled |
| Line endings | `LF` enforced via `.gitattributes` |
| Runtime dependencies | 0 (Three.js loaded via pinned ES module import map) |
| Modularity | every source file `<= 125 LOC` (`AE-MOD-01`) |

## 2. Open Findings
| ID | Severity | Finding | Owner Task |
|---|---|---|---|
| `TJS-01` | LOW | CDN import map should gain Subresource Integrity once the Pages bundle is vendored | `MR-FEAT-3D-RESEARCH-OBSERVATORY-UI-AND-LOOP-01` |
| `TJS-02` | LOW | Animated WebP loop renderer not yet implemented (`renders/` placeholder) | `MR-FEAT-3D-RESEARCH-OBSERVATORY-UI-AND-LOOP-01` |

## 3. Verification
```bash
npm ci
npm test
```

## بخش دوم — فارسی
<div dir="rtl">

- مخزن `threejs` (`REPO-042`) چهل‌ودومین مخزن حاکمیتی سازمان در شاخه علمی `SCI-04` (محاسبات فضایی و هندسه سه‌بعدی) است.
- مجوز `AGPL-3.0-only`، فراخوان `ci-actions@v2` با `permissions: {}`، رول‌ست اصلی حاکمیت روی شاخه پیش‌فرض بدون بای‌پس انسانی، و غیرفعال‌سازی اصلاحات خودکار Dependabot اعمال شده است.
- همه فایل‌های منبع کمتر از ۱۲۵ خط (`AE-MOD-01`) و مجموعه آزمون `node --test` سبز است.
- یافته‌های باز `TJS-01` و `TJS-02` به تسک `MR-FEAT-3D-RESEARCH-OBSERVATORY-UI-AND-LOOP-01` واگذار شده‌اند.

</div>
