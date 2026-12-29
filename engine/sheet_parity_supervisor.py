"""AE-SHEET-PARITY-05 Supervisor for world-of-metarang-bot-1002[bot] Across 17 Master Sheet Tabs (<= 124 LOC)."""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Callable

RULE_CODE = "AE-SHEET-PARITY-05"
SUPERVISED_BOT_LOGIN = "world-of-metarang-bot-1002[bot]"
SUPERVISED_BOT_APP_ID = 6447771
EXPECTED_CANONICAL_TABS = 17
REQUIRED_TAB17_NAME = "Execution_Failures_Ledger"
SHEET_ERROR_TOKENS: tuple[str, ...] = ("#REF!", "#NAME?", "#VALUE!", "#ERROR!", "#N/A", "#DIV/0!", "#NUM!")
TRANSIENT_RETRY_SECONDS = 3.0


def _finding(file_ref: str, message: str) -> dict[str, str]:
    return {"rule_code": RULE_CODE, "file": file_ref, "message": message}


def verify_pre_merge_sheet_readiness(ctx: dict[str, Any]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    actor = str(ctx.get("bot_login") or SUPERVISED_BOT_LOGIN)
    app_id = int(ctx.get("app_id") or SUPERVISED_BOT_APP_ID)
    if actor != SUPERVISED_BOT_LOGIN or app_id != SUPERVISED_BOT_APP_ID:
        findings.append(_finding("schema/bots/BOT-1002.json", f"Invalid BOT-1002 identity `{actor}` (app_id={app_id})."))
    tab_names = [str(x) for x in (ctx.get("tab_names") or [])]
    tab_count = int(ctx.get("contract_tab_count") or len(tab_names) or EXPECTED_CANONICAL_TABS)
    if tab_count < EXPECTED_CANONICAL_TABS or (tab_names and REQUIRED_TAB17_NAME not in tab_names):
        findings.append(_finding("schema/master-sheet-contract.json", f"Contract has {tab_count} tabs; requires {EXPECTED_CANONICAL_TABS} including `{REQUIRED_TAB17_NAME}`."))
    if ctx.get("task_uid_registered") is False or ctx.get("task_xp_scored") is False:
        findings.append(_finding("ledger/tasks-index.json", "Task-UID must be registered and XP-scored in Issues_Queue or Master_Task_Backlog."))
    if ctx.get("wave_dao_approved") is False:
        findings.append(_finding("ledger/dao_prompt_votes.json", "Active wave lacks approved DAO quorum."))
    prior_debt = int(ctx.get("prior_open_sync_debt") or 0)
    prior_verdict = str(ctx.get("prior_verdict") or f"VERIFIED_FRESH ({EXPECTED_CANONICAL_TABS}/{EXPECTED_CANONICAL_TABS})")
    if prior_debt > 0 or not prior_verdict.startswith("VERIFIED_FRESH"):
        findings.append(_finding("ledger/sheets/bot1002-inspections.json", f"Prior BOT-1002 sync debt open (`{prior_verdict}`, debt={prior_debt})."))
    return findings


def _scan_tab_snapshots(tab_snapshots: list[dict[str, Any]]) -> tuple[int, int, list[str], bool]:
    max_delta, ok_tabs, has_tab17, errors = 0, 0, False, []
    for snap in tab_snapshots:
        title = str(snap.get("sheet_name") or snap.get("tab_id") or "UnknownTab")
        if title == REQUIRED_TAB17_NAME or snap.get("tab_id") == "execution_failures_ledger":
            has_tab17 = True
        delta = abs(int(snap.get("delta") or 0))
        max_delta = max(max_delta, delta)
        for cell in snap.get("row2_cells") or []:
            if any(tok in str(cell) for tok in SHEET_ERROR_TOKENS):
                errors.append(f"{title}!Row2:{cell}")
        errors.extend(f"{title}:{fe}" for fe in (snap.get("formula_errors") or []))
        if bool(snap.get("row2_monitor_ok", True)) and delta == 0:
            ok_tabs += 1
    return ok_tabs, max_delta, errors, has_tab17


def verify_post_event_row2_monitors(
    tab_snapshots: list[dict[str, Any]], *, unlogged_execution_failures: int = 0,
    retry_probe: Callable[[], list[dict[str, Any]]] | None = None, sleep_fn: Callable[[float], None] = time.sleep,
) -> dict[str, Any]:
    ok_tabs, max_delta, errors, has_tab17 = _scan_tab_snapshots(tab_snapshots)
    retried = False
    if max_delta == 1 and not errors and retry_probe is not None:
        sleep_fn(TRANSIENT_RETRY_SECONDS)
        tab_snapshots = retry_probe()
        ok_tabs, max_delta, errors, has_tab17 = _scan_tab_snapshots(tab_snapshots)
        retried = True
    findings: list[dict[str, str]] = []
    if len(tab_snapshots) != EXPECTED_CANONICAL_TABS or not has_tab17:
        findings.append(_finding("ledger/sheets/manifest.json", f"Expected {EXPECTED_CANONICAL_TABS} tab monitors including `{REQUIRED_TAB17_NAME}`, got {len(tab_snapshots)}."))
    if errors:
        findings.append(_finding("ledger/sheets/bot1002-inspections.json", f"Formula errors detected: {', '.join(errors[:5])}."))
    if max_delta > 0 or ok_tabs < len(tab_snapshots):
        findings.append(_finding("ledger/sheets/bot1002-inspections.json", f"Row-2 monitor drift (`{ok_tabs}/{EXPECTED_CANONICAL_TABS}`, max_abs_delta={max_delta})."))
    if unlogged_execution_failures > 0:
        findings.append(_finding("ledger/execution-failures-ledger.json", f"{unlogged_execution_failures} failure event(s) missing from `{REQUIRED_TAB17_NAME}`."))
    ok = len(findings) == 0
    return {"ok": ok, "verdict": f"VERIFIED_FRESH ({ok_tabs}/{EXPECTED_CANONICAL_TABS})" if ok else f"HEAL_REQUIRED ({ok_tabs}/{EXPECTED_CANONICAL_TABS})", "tabs_verified": f"{ok_tabs}/{EXPECTED_CANONICAL_TABS}", "max_abs_delta": max_delta, "formula_error_count": len(errors), "transient_concurrency_retried": retried, "findings": findings}


def supervise_bot1002_sheet_parity(ctx: dict[str, Any] | None) -> list[dict[str, str]]:
    if not ctx:
        return []
    out = verify_pre_merge_sheet_readiness(ctx)
    if "tab_snapshots" in ctx or int(ctx.get("unlogged_execution_failures") or 0) > 0:
        out.extend(verify_post_event_row2_monitors(list(ctx.get("tab_snapshots") or []), unlogged_execution_failures=int(ctx.get("unlogged_execution_failures") or 0), retry_probe=ctx.get("retry_probe"))["findings"])
    return out


def audit_workspace_bot1002_contract(org_base: Path) -> dict[str, Any]:
    hub_dir = org_base / "task-hub"
    c_fp, b_fp, i_fp = hub_dir / "schema/master-sheet-contract.json", hub_dir / "schema/bots/BOT-1002.json", hub_dir / "ledger/sheets/bot1002-inspections.json"
    if not (c_fp.is_file() and b_fp.is_file()):
        return {"ok": True, "skipped": True, "findings": []}
    contract, bot = json.loads(c_fp.read_text(encoding="utf-8")), json.loads(b_fp.read_text(encoding="utf-8"))
    insp = json.loads(i_fp.read_text(encoding="utf-8")) if i_fp.is_file() else {}
    tabs = contract.get("tabs") or []
    ctx: dict[str, Any] = {"bot_login": bot.get("bot_login"), "app_id": bot.get("app_id"), "contract_tab_count": len(tabs), "tab_names": [t.get("sheet_name") for t in tabs], "prior_verdict": insp.get("verdict") or f"VERIFIED_FRESH ({len(tabs)}/{len(tabs)})", "prior_open_sync_debt": int(insp.get("max_abs_delta") or 0) + int(insp.get("formula_error_count") or 0)}
    if insp.get("tabs"):
        ctx["tab_snapshots"] = insp["tabs"]
    findings = supervise_bot1002_sheet_parity(ctx)
    return {"ok": len(findings) == 0, "tab_count": len(tabs), "findings": findings}
