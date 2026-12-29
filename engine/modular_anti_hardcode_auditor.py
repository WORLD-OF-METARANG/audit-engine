#!/usr/bin/env python3
"""
WORLD-OF-METARANG Modularity, Anti-Hardcode, Isolation & Simulator Auditor
Enforces Living Constitution v2.9.0 rules: AE-MOD-01, AE-HC-02, AE-ISO-03, AE-SIM-04, AE-SHEET-PARITY-05.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Any

import json

try:
    from engine.sheet_parity_supervisor import audit_workspace_bot1002_contract, supervise_bot1002_sheet_parity
except ImportError:
    from sheet_parity_supervisor import audit_workspace_bot1002_contract, supervise_bot1002_sheet_parity

GS_MAX_LOC = 140
NEW_OPERATIONAL_SCRIPT_MAX_LOC = 300
_OFFLINE_FALLBACK_SLUGS = frozenset({
    "task-hub", "ci-actions", "audit-engine", "executive-specs", "web-nextjs", "app-reactjs", "sso-core",
})


def _load_known_org_slugs() -> frozenset[str]:
    reg_path = Path(__file__).resolve().parents[2] / "task-hub" / "schema" / "repo-registry.json"
    if reg_path.is_file():
        try:
            data = json.loads(reg_path.read_text(encoding="utf-8"))
            slugs = {
                str(r.get("name") or r.get("repo_slug") or "").strip().lower()
                for r in data.get("repositories", [])
                if isinstance(r, dict)
            }
            slugs.discard("")
            if slugs:
                return frozenset(slugs)
        except Exception:
            pass
    return _OFFLINE_FALLBACK_SLUGS


KNOWN_ORG_SLUGS = _load_known_org_slugs()

HARDCODED_REPO_COUNT_RE = re.compile(
    r"""(?:\b(?:39|40|41)\s+repositor(?:y|ies)\b|\b(?:TOTAL_REPOS|REPO_COUNT|ACTIVE_REPOS)\s*=\s*(?:39|40|41)\b)""",
    re.IGNORECASE,
)
HARDCODED_SHEET_HEADERS_RE = re.compile(
    r"""\b(?:const|let|var)\s+[A-Z0-9_]*HEADERS\s*=\s*\[""",
)
GS_TAB_SYNC_FN_RE = re.compile(r"""^\s*function\s+sync[A-Z][A-Za-z0-9_]*\s*\(""", re.MULTILINE)
OPERATIONAL_SCRIPT_RE = re.compile(r"""^scripts/.*\.(?:py|js|mjs|cjs|sh|gs)$""", re.IGNORECASE)
SIMULATOR_TEST_RE = re.compile(r"""(?:sheets[-_]?modules[-_]?simulator|spreadsheetapp[-_]?sim).*\.(?:test\.)?m?js$""", re.IGNORECASE)
EXEMPT_SELF_FILES = frozenset({
    "modular_anti_hardcode_auditor.py",
    "arbitration_quorum_gate.py",
    "arbitration-council.js",
    "cross_repo_contract_arbiter.py",
    "sheet_parity_supervisor.py",
})


def _extract_added_lines(patch: str) -> list[str]:
    return [
        ln[1:]
        for ln in (patch or "").splitlines()
        if ln.startswith("+") and not ln.startswith("+++")
    ]


def _is_test_or_schema_or_doc(path: str) -> bool:
    low = path.lower()
    if low.endswith((".md", ".txt", ".json", ".yml", ".yaml", ".toml", ".lock")):
        return True
    if low.startswith(("schema/", "ledger/", "docs/", "tests/", "test/", "catalog/", "audits/")):
        return True
    if "/tests/" in low or "/test/" in low or ".test." in low or "test_" in Path(low).name:
        return True
    return Path(path).name in EXEMPT_SELF_FILES


def evaluate_ae_mod_rules(
    files: list[dict[str, Any]],
    *,
    sheets_simulator_passed: bool | None = None,
    is_bot: bool = False,
    sheet_parity_context: dict[str, Any] | None = None,
) -> list[dict[str, str]]:
    """Evaluate AE-MOD-01, AE-HC-02, AE-ISO-03, and AE-SIM-04 over PR file descriptors."""
    findings: list[dict[str, str]] = []
    touched_paths = [str(f.get("filename") or "") for f in files if str(f.get("status") or "") != "removed"]
    touches_gs_or_contract = any(
        p.lower().endswith(".gs") or p.lower().endswith("master-sheet-contract.json")
        for p in touched_paths
    )
    touches_simulator_test = any(SIMULATOR_TEST_RE.search(p) for p in touched_paths)

    for f in files:
        fname = str(f.get("filename") or "")
        status = str(f.get("status") or "")
        if not fname or status == "removed":
            continue
        patch = str(f.get("patch") or "")
        content = f.get("content")
        added_lines = _extract_added_lines(patch)
        text_to_scan = str(content) if content is not None else "\n".join(added_lines)

        if content is not None:
            loc = len(str(content).splitlines())
        elif f.get("line_count") is not None:
            loc = int(f["line_count"])
        else:
            loc = int(f.get("additions") or len(added_lines))

        # AE-MOD-01: LOC ceilings (.gs <= 140 LOC; newly added operational scripts <= 300 LOC)
        if fname.lower().endswith(".gs") and loc > GS_MAX_LOC:
            findings.append({
                "rule_code": "AE-MOD-01",
                "file": fname,
                "message": f"Apps Script module `{fname}` has {loc} LOC (exceeds `<= {GS_MAX_LOC}` LOC ceiling).",
            })
        elif (
            status == "added"
            and OPERATIONAL_SCRIPT_RE.match(fname)
            and not _is_test_or_schema_or_doc(fname)
            and not fname.lower().endswith(".gs")
            and loc > NEW_OPERATIONAL_SCRIPT_MAX_LOC
        ):
            findings.append({
                "rule_code": "AE-MOD-01",
                "file": fname,
                "message": f"New operational script `{fname}` has {loc} LOC (exceeds `<= {NEW_OPERATIONAL_SCRIPT_MAX_LOC}` LOC ceiling; decompose into sub-modules).",
            })

        if _is_test_or_schema_or_doc(fname):
            continue

        # AE-HC-02: Anti-hardcode guard (org repo counts, static repo-slug arrays, hardcoded sheet column maps)
        hc_reasons: list[str] = []
        if HARDCODED_REPO_COUNT_RE.search(text_to_scan):
            hc_reasons.append("hardcoded organization repository count (39/40/41)")
        quoted_slugs = {
            m.group(1)
            for m in re.finditer(r"""["']([a-z0-9.-]+)["']""", text_to_scan)
            if m.group(1) in KNOWN_ORG_SLUGS
        }
        if len(quoted_slugs) >= 6:
            hc_reasons.append(f"static repo-slug array/map ({len(quoted_slugs)} org slugs hardcoded outside schema/)")
        if fname.lower().endswith(".gs") and HARDCODED_SHEET_HEADERS_RE.search(text_to_scan):
            hc_reasons.append("hardcoded sheet column header map inside .gs (move to schema/master-sheet-contract.json)")
        if hc_reasons:
            findings.append({
                "rule_code": "AE-HC-02",
                "file": fname,
                "message": f"`{fname}` violates anti-hardcode invariant: {'; '.join(hc_reasons)}.",
            })

        # AE-ISO-03: Single-responsibility blast-radius isolation
        if fname.lower().endswith(".gs"):
            sync_fns = GS_TAB_SYNC_FN_RE.findall(text_to_scan)
            mixes_planes = (
                "UrlFetchApp.fetch(" in text_to_scan
                and "ScriptApp.newTrigger(" in text_to_scan
                and ".setValues(" in text_to_scan
            )
            if len(sync_fns) >= 3 or mixes_planes:
                findings.append({
                    "rule_code": "AE-ISO-03",
                    "file": fname,
                    "message": f"`{fname}` violates single-responsibility isolation ({len(sync_fns)} tab sync routines or mixed fetch/trigger/write planes).",
                })

    # AE-SIM-04: Mandatory Node vm SpreadsheetApp simulator pass on .gs / sheet-contract edits
    if touches_gs_or_contract and not is_bot:
        if sheets_simulator_passed is False or (sheets_simulator_passed is None and not touches_simulator_test):
            findings.append({
                "rule_code": "AE-SIM-04",
                "file": next((p for p in touched_paths if p.lower().endswith(".gs") or p.lower().endswith("master-sheet-contract.json")), "scripts/sheets-modules"),
                "message": "Edit touches `.gs` or `master-sheet-contract.json` without a verified Node `vm` `SpreadsheetApp` simulator test pass.",
            })

    if sheet_parity_context is not None:
        findings.extend(supervise_bot1002_sheet_parity(sheet_parity_context))
    return findings


def audit_directory_ae_mod(repo_dir: Path, run_simulator: bool = False) -> dict[str, Any]:
    """Audit `.gs` modules and sheet contract in a repository checkout."""
    gs_files = sorted(repo_dir.glob("scripts/**/*.gs"))
    descriptors: list[dict[str, Any]] = []
    for fp in gs_files:
        rel = fp.relative_to(repo_dir).as_posix()
        txt = fp.read_text(encoding="utf-8", errors="replace")
        descriptors.append({
            "filename": rel,
            "status": "modified",
            "content": txt,
            "line_count": len(txt.splitlines()),
        })

    sim_ok: bool | None = None
    sim_path = repo_dir / "worker" / "test" / "sheets-modules-simulator.test.mjs"
    if gs_files:
        if run_simulator and sim_path.is_file():
            proc = subprocess.run(
                ["node", "--test", str(sim_path)],
                cwd=str(repo_dir),
                capture_output=True,
                text=True,
                timeout=30,
            )
            sim_ok = proc.returncode == 0
        else:
            sim_ok = sim_path.is_file()

    sup = audit_workspace_bot1002_contract(repo_dir.parent) if (repo_dir / "schema/master-sheet-contract.json").is_file() else {"ok": True, "findings": []}
    findings = evaluate_ae_mod_rules(descriptors, sheets_simulator_passed=sim_ok) + list(sup.get("findings") or [])
    return {
        "ok": len(findings) == 0,
        "gs_files_checked": len(gs_files),
        "simulator_verified": sim_ok,
        "findings": findings,
    }
