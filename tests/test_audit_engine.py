import unittest
from datetime import datetime, timezone
from engine.ten_layer_auditor import TEN_LAYER_WEIGHTS, validate_committed_snapshots
from engine.operational_flow_probes import FLOW_WEIGHTS, check_bilingual_title_defects
from engine.self_healing_orchestrator import compute_fault_fingerprint, evaluate_blast_radius_gate, evaluate_repair_eligibility


class TestTwoPlaneAuditAndTitleGate(unittest.TestCase):
    def test_dynamic_signals_and_bilingual_title_detector(self):
        self.assertEqual(sum(TEN_LAYER_WEIGHTS.values()), 100)
        self.assertEqual(sum(FLOW_WEIGHTS.values()), 100)
        rep = validate_committed_snapshots()
        expected_n = len(rep["repositories"])
        expected_signals = expected_n * len(TEN_LAYER_WEIGHTS) + rep["total_operational_flows_probed"]
        self.assertGreaterEqual(expected_n, 40)
        self.assertEqual(rep["total_repositories"], expected_n)
        self.assertEqual(rep["total_combined_signals"], expected_signals)
        self.assertIsInstance(rep["total_defects_detected"], int)
        self.assertGreaterEqual(rep["organization_avg_stability_pct"], 85.0)

        broken_sample = [{"discussionNumber": 67, "canonicalId": "TASK:EP-01-UI", "titleEn": "Registered Engineering Task EP-01-UI (L2)", "titleFa": "EP-01-UI"}]
        self.assertEqual(len(check_bilingual_title_defects(broken_sample)), 1)
        healed_sample = [{"discussionNumber": 67, "canonicalId": "TASK:EP-01-UI", "titleEn": "[OPEN TASK] EP-01-UI: Sovereign Property Escrow Design System", "titleFa": "[EP-01-UI] طراحی سیستم رابط کاربری و وایرفریم‌های معامله امن"}]
        self.assertEqual(len(check_bilingual_title_defects(healed_sample)), 0)

    def test_anti_loop_and_anti_domino_gates(self):
        fp = compute_fault_fingerprint("core-microservices", "L05", "missing test")
        self.assertFalse(evaluate_repair_eligibility(fp, "chore(self-heal): auto", [])["eligible"])
        now = datetime.now(timezone.utc)
        hist = [{"fingerprint": fp, "attempts": 2, "healed_at": now.strftime("%Y-%m-%dT%H:%M:%SZ")}]
        self.assertEqual(evaluate_repair_eligibility(fp, "feat: x", hist, now)["state"], "CIRCUIT_OPEN_ESCALATED")
        self.assertFalse(evaluate_blast_radius_gate(True, {"web-nextjs": {"tests_passed": False, "score_delta": -4}})["allow_auto_merge"])


if __name__ == "__main__":
    unittest.main()
