"""Ratified 10-Control-Plane Governance Participation Weights & 7 Engineering Metrics Engine.

Implements dynamic N-repository computation (`40 -> 500+`) for:
  - GPI  : Governance Participation Index (%) — weighted across the 10 Control-Plane repos
  - CDR  : Commonality & Deduplication Ratio (%) — shared ci-actions / contracts / i18n adoption
  - AOR  : Architectural Overlap Score (%) — clean plane separation & non-overlapping ownership
  - TTFG : Time-To-First-Green (minutes) — mean verification duration across CI stacks
  - BRI  : Blast-Radius Impact (0-100 score) — weighted Tier-0/Tier-1 dependency centrality
  - CCR  : Cascade Convergence Rate (%) — cross-repo standard convergence across N active repos
  - DCR  : Device Compatibility Reach (%) — Tier 1-4 IoT / Edge / Web / Spatial XR coverage
"""
from __future__ import annotations

from typing import Any

CONTROL_PLANE_WEIGHTS: dict[str, float] = {
    "task-hub": 22.0,
    "ci-actions": 14.0,
    "audit-engine": 12.0,
    "executive-specs": 10.0,
    "repo-topology": 10.0,
    "github-bale-router": 10.0,
    "code-graph": 7.0,
    "ai-mcp-server": 6.0,
    "metarang-media": 5.0,
    ".github": 4.0,
}

# Expected CI verification duration (minutes) by execution plane / stack profile
STACK_TTFG_MINUTES: dict[str, float] = {
    "declarative-schema-or-ci": 1.6,
    "cloudflare-workers": 2.4,
    "node": 4.2,
    "python": 3.1,
    "go": 4.8,
    "php-laravel": 5.4,
    "solidity-foundry": 4.5,
    "unity-3d": 6.2,
    "multi-stack": 3.5,
}

# 4-Tier MetaRang MFL / IoT / Edge / Web / Spatial XR device compatibility matrix
DEVICE_TIER_MAP: dict[str, dict[str, Any]] = {
    "tier1_iot_mcu": {
        "label": "Tier 1 — Ultra-Constrained IoT / MCU / Low-Bandwidth Telemetry",
        "enabling_repos": {"security-http3-api", "shared-contracts", "core-algorithms", "map-api", "geo-maps", "github-bale-router", "multiverse-foundation"},
        "weight": 0.20,
    },
    "tier2_edge_workers": {
        "label": "Tier 2 — Edge Workers & Serverless Compute (Cloudflare / MCP)",
        "enabling_repos": {"task-hub", "github-bale-router", "ai-mcp-server", "code-graph", "dao-governance", "ci-actions", "audit-engine", "multiverse-foundation"},
        "weight": 0.25,
    },
    "tier3_web_mobile_portal": {
        "label": "Tier 3 — Standard Web / Mobile / Desktop Portals (Next.js / React / 7-Lang)",
        "enabling_repos": {"web-nextjs", "app-reactjs", "sso-web", "shop-3d-web", "faqhub-web", "admin-panel", "map-web", "i18n-engine", "shared-sdk", "ui-ux", "multiverse-foundation"},
        "weight": 0.30,
    },
    "tier4_spatial_3d_xr": {
        "label": "Tier 4 — Spatial 3D / Unity 6 / WebGL / XR Clients",
        "enabling_repos": {"world-3d-client", "world-3d-server", "assets-3d-models", "geo-maps", "shop-3d-web", "shop-3d-api", "multiverse-foundation"},
        "weight": 0.25,
    },
}


def _infer_stack_bucket(repo: dict[str, Any]) -> str:
    txt = f"{repo.get('ci_profile', '')} {repo.get('primary_stack', '')} {repo.get('layer', '')}".lower()
    if "unity" in txt or "c#" in txt or "3d" in txt and "shop" not in txt:
        return "unity-3d"
    if "solidity" in txt or "foundry" in txt or "hardhat" in txt or "web3" in txt:
        return "solidity-foundry"
    if "laravel" in txt or "php" in txt:
        return "php-laravel"
    if "golang" in txt or "go " in txt or txt.startswith("go"):
        return "go"
    if "python" in txt or "fastapi" in txt:
        return "python"
    if "worker" in txt or "cloudflare" in txt:
        return "cloudflare-workers"
    if "next" in txt or "react" in txt or "node" in txt or "typescript" in txt or "javascript" in txt:
        return "node"
    if "declarative" in txt or "markdown" in txt or "json" in txt or "actions" in txt or "yaml" in txt:
        return "declarative-schema-or-ci"
    return "multi-stack"


def compute_seven_governance_metrics(
    repositories: list[dict[str, Any]],
    operational_health_pct: float = 100.0,
    readme_merged_count: int | None = None,
    readme_staged_count: int | None = None,
) -> dict[str, Any]:
    """Computes all 7 ratified governance metrics dynamically for any N >= 1 repositories."""
    n = max(1, len(repositories))
    by_slug: dict[str, dict[str, Any]] = {}
    for r in repositories:
        slug = str(r.get("repo_slug") or r.get("name") or "").strip()
        if slug:
            by_slug[slug] = r

    # 1. GPI — Governance Participation Index (%)
    total_cp_weight = sum(CONTROL_PLANE_WEIGHTS.values())
    cp_breakdown = []
    gpi_weighted_sum = 0.0
    for cp_slug, weight in CONTROL_PLANE_WEIGHTS.items():
        rec = by_slug.get(cp_slug)
        if rec is not None:
            readiness = float(rec.get("stability_score_pct", 90.0))
        else:
            readiness = 0.0
        contribution = round((weight / total_cp_weight) * readiness, 3)
        gpi_weighted_sum += (weight / total_cp_weight) * readiness
        cp_breakdown.append({
            "repo_slug": cp_slug,
            "weight_pct": weight,
            "readiness_pct": round(readiness, 1),
            "weighted_contribution": contribution,
            "present": rec is not None,
        })
    gpi_pct = round(gpi_weighted_sum, 2)

    # 2. CDR — Commonality & Deduplication Ratio (%)
    shared_adopted = 0
    for r in repositories:
        scores = r.get("scores") or {}
        if scores:
            uses_shared_ci = float(scores.get("L01_git_ci_governance", 0)) >= 11
            uses_shared_contract = float(scores.get("L04_cross_repo_contract_drift", 0)) >= 12
            if uses_shared_ci and uses_shared_contract:
                shared_adopted += 1
        else:
            # Registry-only mode: count repos enrolled in standard governance & dossier tracks
            if r.get("dossier_status") == "STAGED_IN_5_VAULTS" or r.get("ci_profile"):
                shared_adopted += 1
    cdr_pct = round((shared_adopted / n) * 100.0, 2)

    # 3. AOR — Architectural Overlap Score (%)
    # Measures low-overlap clean domain separation across distinct science branches / execution planes
    seen_identities: set[tuple[str, str]] = set()
    clean_boundary_count = 0
    for r in repositories:
        slug = str(r.get("repo_slug") or r.get("name") or "").strip().lower()
        branch = str(r.get("science_branch") or r.get("domain_category") or "unassigned").strip().lower()
        key = (slug, branch)
        if key not in seen_identities and branch != "unassigned":
            seen_identities.add(key)
            clean_boundary_count += 1
    # Overlap penalty if duplicate domain roles exist in same plane without shared abstraction
    branch_counts: dict[str, int] = {}
    for r in repositories:
        br = str(r.get("science_branch") or r.get("domain_category") or "unassigned").strip().lower()
        branch_counts[br] = branch_counts.get(br, 0) + 1
    distinct_branches = len([b for b in branch_counts if b != "unassigned"])
    balance_factor = min(1.0, (distinct_branches / 7.0)) if n >= 7 else 1.0
    aor_pct = round((clean_boundary_count / n) * 100.0 * (0.92 + 0.08 * balance_factor), 2)

    # 4. TTFG — Time-To-First-Green (minutes)
    ttfg_samples = [STACK_TTFG_MINUTES.get(_infer_stack_bucket(r), 3.5) for r in repositories]
    ttfg_minutes = round(sum(ttfg_samples) / len(ttfg_samples), 2)

    # 5. BRI — Blast-Radius Impact (0-100 normalized score)
    # Control-plane repos carry Tier-0/Tier-1 weighted centrality; domain repos carry lower fan-out
    cp_present_count = sum(1 for s in CONTROL_PLANE_WEIGHTS if s in by_slug)
    tier0_ratio = cp_present_count / n
    avg_defect_rate = sum(len(r.get("defects") or []) for r in repositories) / n
    bri_score = round(min(100.0, max(5.0, (tier0_ratio * 100.0 * 1.45) + (avg_defect_rate * 12.0))), 2)

    # 6. CCR — Cascade Convergence Rate (%)
    if readme_merged_count is None:
        merged_c = sum(
            1 for r in repositories
            if str(r.get("readme_pr_status") or "").upper() == "MERGED"
            or str(r.get("locales_synced") or "").startswith("7/7")
        )
    else:
        merged_c = int(readme_merged_count)
    if readme_staged_count is None:
        staged_c = sum(1 for r in repositories if str(r.get("readme_pr_status") or "").upper() == "OPEN_PR")
    else:
        staged_c = int(readme_staged_count)
    # Convergence combines: 40% live operational flow health + 35% shared CI/contract parity + 25% 7-lang cascade progress (1.0 merged, 0.5 staged)
    readme_cascade_pct = min(100.0, ((merged_c + 0.5 * staged_c) / n) * 100.0)
    ccr_pct = round(0.40 * float(operational_health_pct) + 0.35 * cdr_pct + 0.25 * readme_cascade_pct, 2)

    # 7. DCR — Device Compatibility Reach (% across Tier 1-4 IoT/Edge/Web/XR)
    dcr_tiers = {}
    dcr_weighted = 0.0
    for tid, meta in DEVICE_TIER_MAP.items():
        enabling = meta["enabling_repos"]
        matched = [by_slug[s] for s in enabling if s in by_slug]
        if matched:
            tier_readiness = sum(float(m.get("stability_score_pct", 88.0)) for m in matched) / len(matched)
            coverage_ratio = len(matched) / max(1, len(enabling))
            tier_reach = round(min(100.0, tier_readiness * (0.5 + 0.5 * coverage_ratio)), 2)
        else:
            tier_reach = 0.0
        dcr_weighted += meta["weight"] * tier_reach
        dcr_tiers[tid] = {
            "label": meta["label"],
            "matched_repos": len(matched),
            "target_repos": len(enabling),
            "reach_pct": tier_reach,
        }
    dcr_pct = round(dcr_weighted, 2)

    return {
        "schema_version": "1.0.0",
        "dynamic_n_repositories": n,
        "control_plane_weights_pct": dict(CONTROL_PLANE_WEIGHTS),
        "control_plane_weights_sum_pct": round(total_cp_weight, 2),
        "metrics": {
            "GPI": {
                "name": "Governance Participation Index",
                "unit": "%",
                "value": gpi_pct,
                "formula": "sum(w_cp * readiness_cp) / 100 across 10 Control-Plane repos",
            },
            "CDR": {
                "name": "Commonality & Deduplication Ratio",
                "unit": "%",
                "value": cdr_pct,
                "formula": "repos_using_shared_ci_and_contracts / N * 100",
            },
            "AOR": {
                "name": "Architectural Overlap Score",
                "unit": "%",
                "value": aor_pct,
                "formula": "clean_single_plane_boundary_ratio * branch_balance_factor * 100",
            },
            "TTFG": {
                "name": "Time-To-First-Green",
                "unit": "minutes",
                "value": ttfg_minutes,
                "formula": "mean(expected_ci_first_green_minutes_by_stack) across N repos",
            },
            "BRI": {
                "name": "Blast-Radius Impact",
                "unit": "score_0_100",
                "value": bri_score,
                "formula": "normalized Tier-0/Tier-1 control-plane centrality + defect amplification",
            },
            "CCR": {
                "name": "Cascade Convergence Rate",
                "unit": "%",
                "value": ccr_pct,
                "formula": "0.40*OpFlows + 0.35*CDR + 0.25*Readme7LangCascade",
            },
            "DCR": {
                "name": "Device Compatibility Reach (Tier 1-4 IoT/Edge/Web/XR)",
                "unit": "%",
                "value": dcr_pct,
                "formula": "weighted Tier1(20%)+Tier2(25%)+Tier3(30%)+Tier4(25%) reach",
            },
        },
        "control_plane_breakdown": cp_breakdown,
        "device_tier_breakdown": dcr_tiers,
    }
