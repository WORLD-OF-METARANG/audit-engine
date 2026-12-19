"""Dynamic SVG Badge Generator for Plane A (40 Repos) & Plane B (8 Operational Flows)."""
from pathlib import Path


def render_flat_svg_badge(label: str, value: str, color: str) -> str:
    lw = max(58, len(label) * 7 + 16)
    vw = max(54, len(value) * 7 + 16)
    tw = lw + vw
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="20" role="img" aria-label="{label}: {value}">
  <clipPath id="r"><rect width="{tw}" height="20" rx="3" fill="#fff"/></clipPath>
  <g clip-path="url(#r)">
    <rect width="{lw}" height="20" fill="#24292f"/>
    <rect x="{lw}" width="{vw}" height="20" fill="{color}"/>
  </g>
  <g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11">
    <text x="{lw // 2}" y="14">{label}</text>
    <text x="{lw + vw // 2}" y="14" font-weight="bold">{value}</text>
  </g>
</svg>
"""


def generate_all_badges(report: dict, badges_dir: Path) -> int:
    badges_dir.mkdir(parents=True, exist_ok=True)
    avg = report["organization_avg_stability_pct"]
    op_pct = report.get("operational_flows", {}).get("operational_health_pct", 100)
    (badges_dir / "org-audit-version.svg").write_text(render_flat_svg_badge("Audit Version", report["audit_version"], "#0969da"), encoding="utf-8", newline="\n")
    (badges_dir / "org-stability.svg").write_text(render_flat_svg_badge("40-Repo Readiness", f"{avg}%", "#2ea44f" if avg >= 85 else "#d29922"), encoding="utf-8", newline="\n")
    (badges_dir / "org-operational-flows.svg").write_text(render_flat_svg_badge("8 Operational Flows", f"{op_pct}%", "#2ea44f" if op_pct >= 90 else "#d29922"), encoding="utf-8", newline="\n")
    (badges_dir / "org-defects.svg").write_text(render_flat_svg_badge("Active Defects", str(report["total_defects_detected"]), "#2ea44f" if report["total_defects_detected"] == 0 else "#cf222e"), encoding="utf-8", newline="\n")
    count = 4
    for r in report.get("repositories", []):
        sc = r["stability_score_pct"]
        slug_safe = r["repo_slug"].replace(".", "dot-")
        (badges_dir / f"{slug_safe}.svg").write_text(render_flat_svg_badge(r["repo_slug"], f"{sc}% | {report['audit_version']}", "#2ea44f" if sc >= 85 else "#d29922"), encoding="utf-8", newline="\n")
        count += 1
    return count
