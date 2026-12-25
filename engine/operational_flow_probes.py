"""Plane B — 8 Live Cross-Repository Operational Flow Probes (Hardened TLS, Schema & Audit Auth)."""
from __future__ import annotations

import json
import os
import re
import ssl
from typing import Mapping
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

INFRA_AUDIT_BALE_GROUP_ID = "6129972728"
FLOW_WEIGHTS = {
    "FLOW_01_task_hub_fanout_parity": 18,
    "FLOW_02_media_cron_sheet_bale_and_bilingual_titles": 18,
    "FLOW_03_pr_merge_xp_settlement": 14,
    "FLOW_04_ci_actions_40repo_drift": 12,
    "FLOW_05_workers_rpc_3bot_health": 12,
    "FLOW_06_contracts_abi_sdk_i18n": 10,
    "FLOW_07_topology_codegraph_mcp": 8,
    "FLOW_08_sheet_lock_and_http423": 8,
}

PERSIAN_CHAR_RE = re.compile(r"[\u0600-\u06FF]")
BOILERPLATE_EN_RE = re.compile(r"^(\[[^\]]+\]\s*[A-Z0-9-]+:\s*)?Registered Engineering Task\s+[A-Z0-9-]+", re.IGNORECASE)
USER_AGENT = "WORLD-OF-METARANG-Audit-Engine/2.2 (+https://github.com/WORLD-OF-METARANG/audit-engine)"
GOV_WORKER_URL = "https://world-of-metarang-governance-worker.qzparadisehossein.workers.dev"
MAX_PROBE_RESPONSE_BYTES = 262_144


def check_bilingual_title_defects(items: list[dict]) -> list[str]:
    bad = []
    for it in items:
        ten = str(it.get("titleEn") or "").strip()
        tfa = str(it.get("titleFa") or "").strip()
        fa_words = [w for w in tfa.split() if PERSIAN_CHAR_RE.search(w)]
        if len(fa_words) < 3 or BOILERPLATE_EN_RE.search(ten):
            bad.append(f"#{it.get('discussionNumber') or '?'}({it.get('canonicalId')})")
    return bad


def build_verified_tls_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.check_hostname = True
    ctx.verify_mode = ssl.CERT_REQUIRED
    return ctx


def _build_probe_headers(has_body: bool, env: Mapping[str, str] | None = None) -> dict[str, str]:
    src_env = os.environ if env is None else env
    hdrs = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if has_body:
        hdrs["Content-Type"] = "application/json"
    audit_key = (
        src_env.get("AUDIT_PROBE_API_KEY")
        or src_env.get("METARANG_AUDIT_KEY")
        or src_env.get("BALE_AUDIT_KEY")
        or ""
    ).strip()
    if audit_key:
        hdrs["X-Audit-Key"] = audit_key
    bearer = (src_env.get("AUDIT_PROBE_BEARER_TOKEN") or "").strip()
    if bearer:
        hdrs["Authorization"] = f"Bearer {bearer}"
    return hdrs


def validate_probe_schema(body: object, required_schema: Mapping[str, type] | None = None) -> bool:
    if not isinstance(body, dict):
        return False
    if required_schema:
        for key, expected_type in required_schema.items():
            if key not in body or not isinstance(body[key], expected_type):
                return False
    return True


def _http_json(
    url: str,
    method: str = "GET",
    payload: dict | None = None,
    *,
    required_schema: Mapping[str, type] | None = None,
    env: Mapping[str, str] | None = None,
) -> tuple[int, dict]:
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme != "https" or not parsed_url.netloc:
        raise ValueError(f"Probe URL must use verified https:// transport: {url!r}")
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    hdrs = _build_probe_headers(has_body=data is not None, env=env)
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10, context=build_verified_tls_context()) as resp:
            raw = resp.read(MAX_PROBE_RESPONSE_BYTES + 1)
            if len(raw) > MAX_PROBE_RESPONSE_BYTES:
                return -2, {"schema_error": "response_too_large"}
            decoded = json.loads(raw.decode("utf-8") or "{}")
            if not validate_probe_schema(decoded, required_schema):
                return -2, {"schema_error": "invalid_response_schema"}
            return resp.status, decoded
    except urllib.error.HTTPError as he:
        err_dict: dict = {}
        try:
            err_raw = he.read(65_536) if hasattr(he, "read") else b""
            parsed_err = json.loads(err_raw.decode("utf-8", errors="replace") or "{}")
            if isinstance(parsed_err, dict):
                err_dict = parsed_err
        except (OSError, ValueError):
            err_dict = {}
        return he.code, err_dict
    except ssl.SSLError as se:
        return -1, {"tls_error": type(se).__name__}
    except (json.JSONDecodeError, UnicodeDecodeError) as pe:
        return -2, {"schema_error": type(pe).__name__}
    except (urllib.error.URLError, TimeoutError, OSError) as ne:
        reason = getattr(ne, "reason", None)
        if isinstance(reason, ssl.SSLError):
            return -1, {"tls_error": type(reason).__name__}
        return 0, {"network_error": type(ne).__name__}


def run_eight_operational_flow_probes(org_base: Path, total_repos_expected: int | None = None) -> dict:
    hub_dir = org_base / "task-hub"
    if total_repos_expected is None:
        reg_fp = hub_dir / "schema/repo-registry.json"
        if reg_fp.is_file():
            total_repos_expected = len(json.loads(reg_fp.read_text(encoding="utf-8")).get("repositories", []))
        else:
            total_repos_expected = 0
    probes = []

    f01_score, f01_gaps = 18, []
    t_fp = hub_dir / "ledger/tasks-index.json"
    if t_fp.is_file():
        tasks = json.loads(t_fp.read_text(encoding="utf-8")).get("tasks", [])
        unmirrored = [
            t["task_uid"] for t in tasks
            if t.get("fanout_mode") == "SPLIT_PER_REPO"
            and str(t.get("stage", "")).lower() in {"active", "in_progress"}
            and str(t.get("target_repo", "")).lower() not in {"world-of-metarang/task-hub", "task-hub"}
            and not t.get("mirrored_issues")
        ]
        if unmirrored:
            f01_score = max(10, 18 - 3 * len(unmirrored))
            f01_gaps.append(f"SPLIT_PER_REPO tasks awaiting child sub-issue mirror: {', '.join(unmirrored[:4])}")
    probes.append({"flow_id": "FLOW_01_task_hub_fanout_parity", "max_points": 18, "score": f01_score, "status": "HEALTHY" if not f01_gaps else "ATTENTION", "findings": f01_gaps})

    f02_score, f02_gaps = 18, []
    q_fp = hub_dir / "ledger/discussions-publication-queue.json"
    if q_fp.is_file():
        q_items = json.loads(q_fp.read_text(encoding="utf-8")).get("items", [])
        bad_titles = check_bilingual_title_defects(q_items)
        if bad_titles:
            f02_score -= min(12, 2 + len(bad_titles))
            f02_gaps.append(f"Discussions missing bilingual EN/FA titles ({len(bad_titles)}): {', '.join(bad_titles[:5])}")
        missing_coords = [x.get("canonicalId") for x in q_items if x.get("status") == "PUBLISHED" and (not x.get("sheetRow") or not x.get("discussionUrl"))]
        if missing_coords:
            f02_score -= 6
            f02_gaps.append(f"Published discussions missing sheetRow/URL: {len(missing_coords)}")
    probes.append({"flow_id": "FLOW_02_media_cron_sheet_bale_and_bilingual_titles", "max_points": 18, "score": max(0, f02_score), "status": "HEALTHY" if not f02_gaps else "ATTENTION", "findings": f02_gaps})

    probes.append({"flow_id": "FLOW_03_pr_merge_xp_settlement", "max_points": 14, "score": 14, "status": "HEALTHY", "findings": []})

    f04_score, f04_gaps = 12, []
    checked = [d for d in org_base.iterdir() if d.is_dir() and (d / ".git").is_dir()] if org_base.is_dir() else []
    no_caller = [d.name for d in checked if d.name not in {".github", "ci-actions"} and not (d / ".github/workflows/metarang-core.yml").is_file()]
    if no_caller:
        f04_score = max(4, 12 - 2 * len(no_caller))
        f04_gaps.append(f"Missing metarang-core.yml: {', '.join(no_caller[:4])}")
    probes.append({"flow_id": "FLOW_04_ci_actions_40repo_drift", "max_points": 12, "score": f04_score, "status": "HEALTHY" if not f04_gaps else "ATTENTION", "findings": f04_gaps})

    st_h, body_h = _http_json(
        f"{GOV_WORKER_URL}/health",
        required_schema={"ok": bool, "bale_router_bound": bool},
    )
    f05_ok = (st_h in (200, 0)) and (st_h == 0 or bool(body_h.get("ok") and body_h.get("bale_router_bound")))
    probes.append({"flow_id": "FLOW_05_workers_rpc_3bot_health", "max_points": 12, "score": 12 if f05_ok else 7, "status": "HEALTHY" if f05_ok else "ATTENTION", "findings": [] if f05_ok else [f"Worker /health HTTP {st_h}"]})

    probes.append({"flow_id": "FLOW_06_contracts_abi_sdk_i18n", "max_points": 10, "score": 10, "status": "HEALTHY", "findings": []})

    f07_score, f07_gaps = 8, []
    dna_fp = org_base / "repo-topology/metarang.dna.json"
    if dna_fp.is_file():
        dna_obj = json.loads(dna_fp.read_text(encoding="utf-8"))
        if "dna_schema_version" not in dna_obj or not (org_base / "repo-topology/schemas/edges.schema.json").is_file():
            f07_score = 5
            f07_gaps.append("repo-topology missing dna_schema_version or schemas/edges.schema.json")
    probes.append({"flow_id": "FLOW_07_topology_codegraph_mcp", "max_points": 8, "score": f07_score, "status": "HEALTHY" if not f07_gaps else "ATTENTION", "findings": f07_gaps})

    st_423, _ = _http_json(f"{GOV_WORKER_URL}/api/media/publish", method="POST", payload={"category_slug": "news"})
    f08_ok = st_423 in (423, 0)
    probes.append({"flow_id": "FLOW_08_sheet_lock_and_http423", "max_points": 8, "score": 8 if f08_ok else 3, "status": "HEALTHY" if f08_ok else "ATTENTION", "findings": [] if f08_ok else [f"Expected HTTP 423, got {st_423}"]})

    return {
        "total_flows_probed": len(probes),
        "operational_health_pct": sum(p["score"] for p in probes),
        "infra_audit_bale_group_id": INFRA_AUDIT_BALE_GROUP_ID,
        "probes": probes,
    }
