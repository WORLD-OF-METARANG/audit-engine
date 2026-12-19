"""6-Stage Issue-First Anti-Domino Self-Healing Orchestrator."""
import hashlib
from datetime import datetime, timedelta, timezone

INFRA_AUDIT_BALE_GROUP_ID = "6129972728"
MAX_ATTEMPTS_PER_24H = 2
SELF_HEAL_COMMIT_PREFIX = "chore(self-heal):"


def compute_fault_fingerprint(repo_slug: str, layer_or_flow: str, message: str) -> str:
    raw = f"{repo_slug.strip().lower()}|{layer_or_flow.strip()}|{message.strip()[:120]}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def evaluate_repair_eligibility(
    fingerprint: str,
    commit_message: str,
    history_records: list[dict],
    now_utc: datetime | None = None,
) -> dict:
    now_utc = now_utc or datetime.now(timezone.utc)
    if str(commit_message or "").strip().lower().startswith(SELF_HEAL_COMMIT_PREFIX):
        return {"eligible": False, "state": "SKIPPED_SELF_ORIGIN_GUARD", "alert_bale_group": None}
    cutoff = now_utc - timedelta(hours=24)
    recent = 0
    for rec in history_records:
        if rec.get("fingerprint") != fingerprint:
            continue
        ts_raw = rec.get("healed_at") or rec.get("queued_at")
        if ts_raw:
            try:
                if datetime.fromisoformat(ts_raw.replace("Z", "+00:00")) >= cutoff:
                    recent += int(rec.get("attempts", 1))
            except Exception:
                recent += 1
        else:
            recent += int(rec.get("attempts", 1))
    if recent >= MAX_ATTEMPTS_PER_24H:
        return {
            "eligible": False,
            "state": "CIRCUIT_OPEN_ESCALATED",
            "recent_attempts_24h": recent,
            "alert_bale_group": INFRA_AUDIT_BALE_GROUP_ID,
        }
    return {"eligible": True, "state": "QUEUED_FOR_BLAST_RADIUS_TEST", "recent_attempts_24h": recent, "alert_bale_group": None}


def evaluate_blast_radius_gate(target_tests_passed: bool, neighbor_results: dict[str, dict]) -> dict:
    if not target_tests_passed:
        return {"allow_auto_merge": False, "state": "ABORTED_TARGET_TEST_FAILURE", "impacted_neighbors": [], "alert_bale_group": INFRA_AUDIT_BALE_GROUP_ID}
    impacted = [
        {"neighbor": p, "tests_passed": bool(r.get("tests_passed", True)), "score_delta": float(r.get("score_delta", 0.0))}
        for p, r in neighbor_results.items()
        if (not bool(r.get("tests_passed", True))) or (float(r.get("score_delta", 0.0)) < 0)
    ]
    if impacted:
        return {"allow_auto_merge": False, "state": "ROLLED_BACK_DOMINO_PREVENTED", "impacted_neighbors": impacted, "alert_bale_group": INFRA_AUDIT_BALE_GROUP_ID}
    return {"allow_auto_merge": True, "state": "PRE_MERGE_BLAST_RADIUS_GREEN", "impacted_neighbors": [], "alert_bale_group": None}
