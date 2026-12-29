"""Unit Tests for AE-SHEET-PARITY-05 Supervising world-of-metarang-bot-1002[bot] Across 17 Tabs (<= 122 LOC)."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.modular_anti_hardcode_auditor import evaluate_ae_mod_rules
from engine.sheet_parity_supervisor import (
    EXPECTED_CANONICAL_TABS,
    REQUIRED_TAB17_NAME,
    RULE_CODE,
    SUPERVISED_BOT_APP_ID,
    SUPERVISED_BOT_LOGIN,
    audit_workspace_bot1002_contract,
    verify_post_event_row2_monitors,
    verify_pre_merge_sheet_readiness,
)


def _mk_17_snapshots(delta_tab0: int = 0, err_cell: str = "") -> list[dict]:
    names = [f"Tab_{i:02d}" for i in range(1, 17)] + [REQUIRED_TAB17_NAME]
    return [{
        "tab_id": "execution_failures_ledger" if nm == REQUIRED_TAB17_NAME else nm.lower(),
        "sheet_name": nm,
        "row2_monitor_ok": True,
        "delta": delta_tab0 if idx == 0 else 0,
        "row2_cells": ["📊 BOT-1002-MONITOR", err_cell] if (idx == 16 and err_cell) else ["📊 BOT-1002-MONITOR", "Total=12"],
    } for idx, nm in enumerate(names)]


class TestAeSheetParity05Supervisor(unittest.TestCase):
    def test_module_loc_ceilings_and_strict_lf(self) -> None:
        for fp, cap in (
            (ROOT / "engine/sheet_parity_supervisor.py", 124),
            (ROOT / "engine/modular_anti_hardcode_auditor.py", 232),
            (ROOT / "tests/test_m0_audit_engine_hardening.py", 135),
            (ROOT / "tests/test_gov10_catalog_registry_and_workflows.py", 133),
            (Path(__file__).resolve(), 122),
        ):
            raw = fp.read_bytes()
            self.assertNotIn(b"\r", raw, fp.name)
            self.assertLessEqual(len(raw.decode("utf-8").splitlines()), cap, fp.name)
        self.assertNotIn("||" + " true", (ROOT / ".github/workflows/cyclic-audit-loop.yml").read_text(encoding="utf-8"))

    def test_pre_merge_readiness_and_bot1002_identity_guards(self) -> None:
        valid_ctx = {
            "bot_login": SUPERVISED_BOT_LOGIN, "app_id": SUPERVISED_BOT_APP_ID,
            "contract_tab_count": EXPECTED_CANONICAL_TABS, "tab_names": [f"T{i}" for i in range(16)] + [REQUIRED_TAB17_NAME],
            "task_uid_registered": True, "task_xp_scored": True, "wave_dao_approved": True,
            "prior_verdict": "VERIFIED_FRESH (17/17)", "prior_open_sync_debt": 0,
        }
        self.assertEqual(verify_pre_merge_sheet_readiness(valid_ctx), [])
        findings = verify_pre_merge_sheet_readiness({**valid_ctx, "app_id": 999, "contract_tab_count": 16, "task_xp_scored": False, "prior_open_sync_debt": 2})
        self.assertGreaterEqual(len(findings), 4)
        self.assertTrue(all(f["rule_code"] == RULE_CODE for f in findings))

    def test_post_event_17tab_monitors_3s_transient_retry_and_failure_capture(self) -> None:
        clean = verify_post_event_row2_monitors(_mk_17_snapshots())
        self.assertEqual((clean["ok"], clean["verdict"]), (True, "VERIFIED_FRESH (17/17)"))
        sleeps: list[float] = []
        retried = verify_post_event_row2_monitors(_mk_17_snapshots(delta_tab0=1), retry_probe=lambda: _mk_17_snapshots(delta_tab0=0), sleep_fn=lambda s: sleeps.append(s))
        self.assertTrue(retried["ok"] and retried["transient_concurrency_retried"] and sleeps == [3.0])
        ferr = verify_post_event_row2_monitors(_mk_17_snapshots(err_cell="#REF!"), unlogged_execution_failures=1)
        self.assertEqual((ferr["ok"], len(ferr["findings"])), (False, 2))
        mod_f = evaluate_ae_mod_rules([], sheet_parity_context={"contract_tab_count": 17, "tab_names": [REQUIRED_TAB17_NAME], "unlogged_execution_failures": 1, "tab_snapshots": _mk_17_snapshots()})
        self.assertIn(RULE_CODE, {f["rule_code"] for f in mod_f})
        ws = audit_workspace_bot1002_contract(ROOT.parent)
        self.assertTrue(ws["ok"] and ws.get("tab_count", 17) == 17, ws.get("findings"))


if __name__ == "__main__":
    unittest.main()
