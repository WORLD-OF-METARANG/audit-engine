"""Compact Single-Line SVG Badge Generator for Plane A (Dynamic N Repos) & Plane B (8 Operational Flows)."""
from pathlib import Path


def render_flat_svg_badge(label: str, value: str, color: str) -> str:
    lw = max(58, len(label) * 7 + 16)
    vw = max(54, len(value) * 7 + 16)
    tw = lw + vw
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="20" role="img" aria-label="{label}: {value}">'
        f'<rect width="{lw}" height="20" rx="3" fill="#24292f"/>'
        f'<rect x="{lw}" width="{vw}" height="20" rx="3" fill="{color}"/>'
        f'<g fill="#fff" text-anchor="middle" font-family="Verdana,sans-serif" font-size="11">'
        f'<text x="{lw // 2}" y="14">{label}</text>'
        f'<text x="{lw + vw // 2}" y="14" font-weight="bold">{value}</text>'
        f'</g></svg>\n'
    )


def resolve_repo_stability_pct(report: dict, target_slug: str) -> int | float:
    for rec in report.get("repositories", []):
        if isinstance(rec, dict) and (rec.get("repo_slug") == target_slug or rec.get("name") == target_slug):
            if "stability_score_pct" in rec:
                return rec["stability_score_pct"]
    return report["organization_avg_stability_pct"]


def generate_all_badges(report: dict, badges_dir: Path, include_per_repo: bool = False) -> int:
    badges_dir.mkdir(parents=True, exist_ok=True)
    avg = report["organization_avg_stability_pct"]
    op_pct = report.get("operational_flows", {}).get("operational_health_pct", 100)
    total_repos = int(report.get("total_repositories") or len(report.get("repositories", [])) or 0)
    ae_pct = resolve_repo_stability_pct(report, "audit-engine")
    ae_col = "#2ea44f" if float(ae_pct) >= 85 else "#d29922"
    core = [
        ("org-audit-version.svg", "Audit Version", report["audit_version"], "#0969da"),
        ("org-stability.svg", f"{total_repos}-Repo Readiness", f"{avg}%", "#2ea44f" if avg >= 85 else "#d29922"),
        ("org-operational-flows.svg", "8 Operational Flows", f"{op_pct}%", "#2ea44f" if op_pct >= 90 else "#d29922"),
        ("org-defects.svg", "Active Defects", str(report["total_defects_detected"]), "#2ea44f" if report["total_defects_detected"] == 0 else "#cf222e"),
        ("audit-engine.svg", "audit-engine", f"{ae_pct}% | {report['audit_version']}", ae_col),
    ]
    for fn, lbl, val, col in core:
        (badges_dir / fn).write_text(render_flat_svg_badge(lbl, val, col), encoding="utf-8", newline="\n")
    count = len(core)
    if include_per_repo:
        for r in report.get("repositories", []):
            sc = r["stability_score_pct"]
            slug_safe = r["repo_slug"].replace(".", "dot-")
            (badges_dir / f"{slug_safe}.svg").write_text(
                render_flat_svg_badge(r["repo_slug"], f"{sc}% | {report['audit_version']}", "#2ea44f" if sc >= 85 else "#d29922"),
                encoding="utf-8", newline="\n"
            )
            count += 1
    return count
