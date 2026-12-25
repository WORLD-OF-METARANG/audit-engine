#!/usr/bin/env python3
"""Two-Plane Enterprise Polyrepo Auditor (`400` Structural Checks + `8` Live Operational Flows = `408` Signals)."""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORG_BASE = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.badge_generator import generate_all_badges  # noqa: E402
from engine.governance_metrics import compute_seven_governance_metrics  # noqa: E402
from engine.operational_flow_probes import run_eight_operational_flow_probes  # noqa: E402
from engine.readme_7lang_synchronizer import load_dynamic_locales  # noqa: E402

INFRA_AUDIT_BALE_GROUP_ID = "6129972728"
USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)", re.MULTILINE)
SHA40_RE = re.compile(r"^[0-9a-f]{40}$")
SECRET_RE = re.compile(r"(ghp_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|AIza[0-9A-Za-z_-]{32,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY-----)")

TEN_LAYER_WEIGHTS = {
    "L01_git_ci_governance": 15,
    "L02_supply_chain_sha_sbom": 12,
    "L03_license_dco_compliance": 8,
    "L04_cross_repo_contract_drift": 15,
    "L05_build_test_parity": 15,
    "L06_sast_secret_hygiene": 10,
    "L07_code_health_complexity": 5,
    "L08_readme_7lang_seo": 8,
    "L09_ai_native_readiness": 6,
    "L10_operational_sla_hygiene": 6,
}


def load_dynamic_registry(org_base: Path = ORG_BASE) -> list[dict]:
    """Resolves active repositories dynamically from task-hub/schema/repo-registry.json or local registry aliases."""
    candidates = [
        org_base / "task-hub/schema/repo-registry.json",
        ROOT / "registry/repos-registry.json",
        ROOT / "registry/repos-40.json",
    ]
    raw = None
    for fp in candidates:
        if fp.is_file():
            raw = json.loads(fp.read_text(encoding="utf-8"))
            break
    if raw is None:
        raise FileNotFoundError("No active repository registry found")
    return [
        {
            "repo_id": r.get("repo_id") or f"REPO-{idx:03d}",
            "slug": r.get("repo_slug") or r.get("name"),
            "domain_category": r.get("domain_category") or r.get("science_branch") or "Core Platform",
            "science_branch": r.get("science_branch") or r.get("domain_category") or "Core Platform",
            "primary_stack": r.get("primary_stack") or r.get("ci_profile") or "Multi-Stack",
            "ci_profile": r.get("ci_profile") or "multi-stack",
            "layer": r.get("layer") or "core",
        }
        for idx, r in enumerate(raw.get("repositories", []), 1)
        if str(r.get("status", "active")).lower() not in {"archived", "retired"}
    ]


# Backward-compatible alias
load_40_registry = load_dynamic_registry


def _load_ten_layer_profiles() -> dict[str, set[str] | str]:
    fp = ROOT / "schema" / "auditor-profiles.json"
    raw = json.loads(fp.read_text(encoding="utf-8")) if fp.is_file() else {}
    cfg = raw.get("ten_layer_profiles") or {}
    return {
        "org_profile_repo": str(cfg.get("org_profile_repo") or ""),
        "ci_exempt_repos": set(cfg.get("ci_exempt_repos") or []),
        "issue_guard_exempt_repos": set(cfg.get("issue_guard_exempt_repos") or []),
        "declarative_no_manifest_repos": set(cfg.get("declarative_no_manifest_repos") or []),
        "declarative_workflow_repos": set(cfg.get("declarative_workflow_repos") or []),
        "gitignore_exempt_repos": set(cfg.get("gitignore_exempt_repos") or []),
    }


TEN_LAYER_PROFILES = _load_ten_layer_profiles()


def audit_repo_10_layers(meta: dict, rdir: Path, locales: list[dict]) -> dict:
    slug = meta["slug"]
    scores, defects, enhancements = {}, [], []
    if not rdir.is_dir():
        return {
            "repo_id": meta["repo_id"],
            "repo_slug": slug,
            "domain_category": meta["domain_category"],
            "primary_stack": meta["primary_stack"],
            "checked_out": False,
            "stability_score_pct": 0,
            "scores": {k: 0 for k in TEN_LAYER_WEIGHTS},
            "locales_synced": f"0/{len(locales)}",
            "microdata_schema": False,
            "defects": [f"Missing checkout for {slug}"],
            "enhancements": [],
        }

    org_profile_slug = str(TEN_LAYER_PROFILES["org_profile_repo"])
    ci_exempt = TEN_LAYER_PROFILES["ci_exempt_repos"]
    issue_guard_exempt = TEN_LAYER_PROFILES["issue_guard_exempt_repos"]
    no_manifest_repos = TEN_LAYER_PROFILES["declarative_no_manifest_repos"]
    decl_wf_repos = TEN_LAYER_PROFILES["declarative_workflow_repos"]
    gitignore_exempt = TEN_LAYER_PROFILES["gitignore_exempt_repos"]

    wf_dir = rdir / ".github/workflows"
    yml_files = sorted(list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))) if wf_dir.is_dir() else []
    uses_ci = any("WORLD-OF-METARANG/ci-actions" in y.read_text(encoding="utf-8", errors="replace") for y in yml_files) or slug in ci_exempt
    has_co = (rdir / ".github/CODEOWNERS").is_file() or (rdir / "CODEOWNERS").is_file()
    tmpl_dir = rdir / ".github/ISSUE_TEMPLATE"
    has_guard = True if slug in issue_guard_exempt else (tmpl_dir.is_dir() and any(tmpl_dir.iterdir()))
    is_org_profile = (slug == org_profile_slug and (rdir / "profile/README.md").is_file())
    scores["L01_git_ci_governance"] = (9 if ((yml_files and uses_ci) or is_org_profile) else 0) + (3 if (has_co or is_org_profile) else 1) + (3 if has_guard else 1)
    if scores["L01_git_ci_governance"] < 11:
        defects.append("Missing standard ci-actions@v2 workflow governance")

    unpinned = []
    for yfp in yml_files:
        for m in USES_RE.finditer(yfp.read_text(encoding="utf-8", errors="replace")):
            rt = m.group(1).strip().strip('"').strip("'")
            if rt.startswith("./") or rt.startswith("WORLD-OF-METARANG/ci-actions/"):
                continue
            if "@" in rt and not SHA40_RE.match(rt.rsplit("@", 1)[1]):
                unpinned.append(f"{yfp.name}:{rt}")
    scores["L02_supply_chain_sha_sbom"] = 12 if not unpinned else 4
    if unpinned:
        defects.append(f"Unpinned GitHub Actions: {', '.join(unpinned[:3])}")

    scores["L03_license_dco_compliance"] = 8 if (any((rdir / fn).is_file() for fn in ("LICENSE", "LICENSE.md", "LICENSE.txt")) or slug == org_profile_slug) else 5
    internal_drift = []
    for yfp in yml_files:
        for m in USES_RE.finditer(yfp.read_text(encoding="utf-8", errors="replace")):
            rt = m.group(1).strip().strip('"').strip("'")
            if rt.startswith("WORLD-OF-METARANG/ci-actions/") and not rt.endswith("@v2"):
                internal_drift.append(f"{yfp.name}:{rt}")
    dna_fp = rdir / "metarang.dna.json"
    dna_valid, dna_corrupt = False, False
    if dna_fp.is_file():
        try:
            dna_valid = isinstance(json.loads(dna_fp.read_text(encoding="utf-8")), dict)
            dna_corrupt = not dna_valid
        except ValueError:
            dna_corrupt = True
    if internal_drift or dna_corrupt:
        scores["L04_cross_repo_contract_drift"] = 6
        defects.append("Cross-repo @v2 workflow drift or invalid metarang.dna.json")
    elif dna_valid or is_org_profile:
        scores["L04_cross_repo_contract_drift"] = 15
    else:
        scores["L04_cross_repo_contract_drift"] = 13
        enhancements.append("Add metarang.dna.json cross-repo contract manifest")

    manifests = [
        p for p in [
            rdir / "package.json", rdir / "worker/package.json", rdir / "server/package.json",
            rdir / "go.mod", rdir / "go.work", rdir / "composer.json", rdir / "foundry.toml",
            rdir / "The Aryana Island/foundry.toml", rdir / "Packages/manifest.json",
        ] if p.is_file()
    ] or list(rdir.glob("*.sol"))
    has_manifest = bool(manifests) or slug in no_manifest_repos
    has_tests = False
    for pjf in [rdir / "package.json", rdir / "worker/package.json", rdir / "server/package.json", rdir / "gateway/package.json"]:
        if pjf.is_file():
            try:
                st = (json.loads(pjf.read_text(encoding="utf-8")).get("scripts") or {}).get("test", "")
                if st and "no test specified" not in st.lower():
                    has_tests = True
            except Exception:
                pass
    if (rdir / "tests").is_dir() and (list((rdir / "tests").rglob("test_*.py")) or list((rdir / "tests").rglob("*.test.mjs")) or list((rdir / "tests").rglob("*Test.php"))):
        has_tests = True
    if list(rdir.glob("*_test.go")) or list((rdir / "indexer").glob("*_test.go")) or (rdir / ".github/scripts/go-test-checklist.sh").is_file():
        has_tests = True
    if list(rdir.glob("test/*.test.js")) or list(rdir.glob("*.t.sol")) or list(rdir.glob("Packages/**/*.asmdef")) or list(rdir.glob("The Aryana Island/test/*.sol")):
        has_tests = True
    if slug in decl_wf_repos and yml_files:
        has_tests = True

    scores["L05_build_test_parity"] = 15 if (has_manifest and has_tests) else (9 if has_manifest else 3)
    if scores["L05_build_test_parity"] < 15:
        enhancements.append("Add root executable unit/contract suite wired into ci-actions@v2")

    secret_hit = any(
        SECRET_RE.search(cf.read_text(encoding="utf-8", errors="replace"))
        for cf in (list(rdir.glob("*.json"))[:8] + list(rdir.glob("*.toml"))[:4])
        if cf.is_file() and cf.stat().st_size < 200_000
    )
    scores["L06_sast_secret_hygiene"] = 0 if secret_hit else (10 if ((rdir / ".gitignore").is_file() or slug in gitignore_exempt) else 7)
    oversized_gs = [
        gp.name for gp in (list((rdir / "scripts").rglob("*.gs")) if (rdir / "scripts").is_dir() else [])
        if len(gp.read_text(encoding="utf-8", errors="replace").splitlines()) > 140
    ]
    has_py_sources = bool(list(rdir.glob("engine/*.py")) or list(rdir.glob("scripts/*.py")))
    gi_txt = (rdir / ".gitignore").read_text(encoding="utf-8", errors="replace") if (rdir / ".gitignore").is_file() else ""
    missing_pyc_guard = has_py_sources and ("__pycache__" not in gi_txt and "*.py[cod]" not in gi_txt and "*.pyc" not in gi_txt)
    if oversized_gs:
        scores["L07_code_health_complexity"] = 2
        defects.append(f"Oversized Apps Script modules (>140 LOC): {', '.join(oversized_gs[:3])}")
    elif missing_pyc_guard:
        scores["L07_code_health_complexity"] = 3
        enhancements.append("Add __pycache__/ and *.py[cod] bytecode exclusion to .gitignore")
    else:
        scores["L07_code_health_complexity"] = 5

    readme_fp = (rdir / "profile/README.md") if (slug == org_profile_slug and (rdir / "profile/README.md").is_file()) else (rdir / "README.md")
    has_en = readme_fp.is_file() and readme_fp.stat().st_size > 200
    rtxt = readme_fp.read_text(encoding="utf-8", errors="replace") if readme_fp.is_file() else ""
    has_micro = 'itemtype="https://schema.org/SoftwareSourceCode"' in rtxt
    extra_codes = [loc["code"] for loc in locales if loc["code"] != "en"]
    loc_cnt = (1 if has_en else 0) + sum(1 for c in extra_codes if (rdir / "docs/i18n" / f"README.{c}.md").is_file())
    if not has_en:
        scores["L08_readme_7lang_seo"] = 2
        enhancements.append("Generate English root README.md + 7-locale docs/i18n bundle via audit-engine")
    elif loc_cnt >= len(locales) and has_micro:
        scores["L08_readme_7lang_seo"] = 8
    else:
        scores["L08_readme_7lang_seo"] = 5 if has_micro else 3
        enhancements.append(f"7-language README sync ({loc_cnt}/{len(locales)}) queued in audit-engine")

    has_ai = (rdir / "GEMINI.md").is_file() or (rdir / "AGENTS.md").is_file()
    scores["L09_ai_native_readiness"] = 6 if (has_ai and (rdir / "docs/tasks").is_dir()) else (4 if has_ai else 2)
    if is_org_profile and not yml_files:
        scores["L10_operational_sla_hygiene"] = 6
    elif not yml_files:
        scores["L10_operational_sla_hygiene"] = 2
    else:
        wf_texts = [y.read_text(encoding="utf-8", errors="replace") for y in yml_files]
        has_concurrency = all("concurrency:" in wt for wt in wf_texts)
        has_permissions = all("permissions:" in wt for wt in wf_texts)
        kw_sec, kw_inh = "secrets", "inherit"
        unsafe_inherit_re = re.compile(rf"(?m)^\s*{kw_sec}\s*:\s*{kw_inh}\b")
        has_unsafe_inherit = any(unsafe_inherit_re.search(wt) for wt in wf_texts)
        l10_pts = (2 if has_concurrency else 1) + (2 if has_permissions else 1) + (0 if has_unsafe_inherit else 2)
        scores["L10_operational_sla_hygiene"] = l10_pts
        if l10_pts < 6:
            enhancements.append("Enforce concurrency, explicit permissions, and explicit secret passing across workflows")

    return {
        "repo_id": meta["repo_id"],
        "repo_slug": slug,
        "domain_category": meta["domain_category"],
        "primary_stack": meta["primary_stack"],
        "checked_out": True,
        "stability_score_pct": sum(scores.values()),
        "scores": scores,
        "locales_synced": f"{loc_cnt}/{len(locales)}",
        "microdata_schema": has_micro,
        "defects": defects,
        "enhancements": enhancements,
    }


def run_two_plane_audit(audit_version: str = "AUDIT-v2026.12.19-R3") -> dict:
    registry = load_dynamic_registry()
    locales = load_dynamic_locales(ORG_BASE)
    repo_results = [audit_repo_10_layers(m, ORG_BASE / m["slug"], locales) for m in registry]
    flow_results = run_eight_operational_flow_probes(ORG_BASE, len(repo_results))
    avg_pct = round(sum(r["stability_score_pct"] for r in repo_results) / max(1, len(repo_results)), 1)
    op_pct = flow_results["operational_health_pct"]
    composite_pct = round(0.60 * avg_pct + 0.40 * op_pct, 1)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sh_fp = ROOT / "audits/self-healing-queue.json"
    sh_items = json.loads(sh_fp.read_text(encoding="utf-8")).get("items", []) if sh_fp.is_file() else []
    healed_cnt = sum(1 for x in sh_items if x.get("state") == "SELF_HEALED_VERIFIED")
    sec_held_cnt = sum(1 for x in sh_items if x.get("state") == "HALTED_BY_PREEXISTING_SECURITY_GATE")

    gov_metrics = compute_seven_governance_metrics(
        repo_results,
        operational_health_pct=op_pct,
    )

    report = {
        "schema_version": "2.4.0",
        "audit_engine_repo": "WORLD-OF-METARANG/audit-engine",
        "infra_audit_bale_group_id": INFRA_AUDIT_BALE_GROUP_ID,
        "audit_version": audit_version,
        "generated_at": now_iso,
        "total_repositories": len(repo_results),
        "total_layers": len(TEN_LAYER_WEIGHTS),
        "total_checks_executed": len(repo_results) * len(TEN_LAYER_WEIGHTS),
        "total_operational_flows_probed": flow_results["total_flows_probed"],
        "total_combined_signals": len(repo_results) * len(TEN_LAYER_WEIGHTS) + flow_results["total_flows_probed"],
        "organization_avg_stability_pct": avg_pct,
        "operational_flows_health_pct": op_pct,
        "composite_org_health_pct": composite_pct,
        "delta_vs_r1_pct": round(avg_pct - 82.3, 1),
        "total_defects_detected": sum(len(r["defects"]) for r in repo_results),
        "total_enhancements_proposed": sum(len(r["enhancements"]) for r in repo_results),
        "self_healed_verified_count": healed_cnt,
        "security_gate_held_for_deep_remediation_count": sec_held_cnt,
        "governance_metrics": gov_metrics,
        "operational_flows": flow_results,
        "repositories": repo_results,
    }
    nl = "\n"
    (ROOT / "audits/latest-audit-report.json").write_text(json.dumps(report, ensure_ascii=False, separators=(",", ":")) + nl, encoding="utf-8", newline="\n")
    # Compact canonical snapshot stored in audits/latest-audit-report.json & history-timeseries.json
    (ROOT / "audits/history-timeseries.json").write_text(
        json.dumps(
            {
                "schema_version": "2.4.0",
                "infra_audit_bale_group_id": INFRA_AUDIT_BALE_GROUP_ID,
                "snapshots": [
                    {"snapshot_id": "SNAP-001", "audit_version": "AUDIT-v2026.12.18-R1", "generated_at": "2026-12-18T17:15:00Z", "total_repositories": 39, "total_checks_executed": 312, "organization_avg_stability_pct": 82.3, "total_defects_detected": 7, "total_enhancements_proposed": 135},
                    {"snapshot_id": "SNAP-002", "audit_version": audit_version, "generated_at": now_iso, "total_repositories": len(repo_results), "total_checks_executed": report["total_combined_signals"], "organization_avg_stability_pct": avg_pct, "operational_flows_health_pct": op_pct, "total_defects_detected": report["total_defects_detected"], "total_enhancements_proposed": report["total_enhancements_proposed"], "self_healed_verified_count": healed_cnt, "security_gate_held_count": sec_held_cnt},
                ],
            },
            ensure_ascii=False,
            indent=2,
        )
        + nl,
        encoding="utf-8",
        newline="\n",
    )
    report["badges_generated"] = generate_all_badges(report, ROOT / "badges")
    return report


def validate_committed_snapshots() -> dict:
    rep = json.loads((ROOT / "audits/latest-audit-report.json").read_text(encoding="utf-8"))
    active_registry = load_dynamic_registry()
    expected_n = len(active_registry)
    total_repos = int(rep.get("total_repositories", 0))
    flows_probed = int(rep.get("total_operational_flows_probed", 8))
    expected_signals = expected_n * len(TEN_LAYER_WEIGHTS) + flows_probed
    if total_repos != expected_n or len(rep.get("repositories", [])) != expected_n or rep.get("total_combined_signals") != expected_signals:
        raise ValueError(
            f"Expected {expected_n} dynamic repos and {expected_signals} combined signals, got {total_repos} repos and {rep.get('total_combined_signals')} signals"
        )
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--validate-only", action="store_true")
    ap.add_argument("--audit-version", default="AUDIT-v2026.12.19-R3")
    args = ap.parse_args()
    r = validate_committed_snapshots() if args.validate_only else run_two_plane_audit(args.audit_version)
    print(f"[AUDIT-ENGINE] {r['audit_version']} | repos={r['total_repositories']} | signals={r['total_combined_signals']} | struct={r['organization_avg_stability_pct']}% | flows={r['operational_flows_health_pct']}% | defects={r['total_defects_detected']}")
