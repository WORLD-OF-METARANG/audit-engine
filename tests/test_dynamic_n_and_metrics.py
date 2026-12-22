import unittest
from engine.governance_metrics import CONTROL_PLANE_WEIGHTS, compute_seven_governance_metrics
from engine.ten_layer_auditor import load_dynamic_registry, validate_committed_snapshots


class TestDynamicNAndSevenMetrics(unittest.TestCase):
    def test_control_plane_weights_sum_to_100_percent(self):
        self.assertEqual(len(CONTROL_PLANE_WEIGHTS), 10)
        self.assertAlmostEqual(sum(CONTROL_PLANE_WEIGHTS.values()), 100.0, places=4)
        self.assertEqual(CONTROL_PLANE_WEIGHTS["task-hub"], 22.0)
        self.assertEqual(CONTROL_PLANE_WEIGHTS["ci-actions"], 14.0)
        self.assertEqual(CONTROL_PLANE_WEIGHTS["audit-engine"], 12.0)
        self.assertEqual(CONTROL_PLANE_WEIGHTS[".github"], 4.0)

    def test_seven_metrics_computed_on_live_snapshot(self):
        rep = validate_committed_snapshots()
        gm = rep.get("governance_metrics")
        self.assertIsNotNone(gm)
        self.assertEqual(gm["dynamic_n_repositories"], len(load_dynamic_registry()))
        metrics = gm["metrics"]
        for key in ("GPI", "CDR", "AOR", "TTFG", "BRI", "CCR", "DCR"):
            self.assertIn(key, metrics)
            val = metrics[key]["value"]
            self.assertIsInstance(val, (int, float))
            self.assertGreater(val, 0)
            if key != "TTFG":
                self.assertLessEqual(val, 100.0)

    def test_dynamic_scaling_to_500_repositories(self):
        synthetic = [
            {
                "repo_slug": slug,
                "science_branch": "devops-cybersecurity",
                "ci_profile": "cloudflare-workers",
                "stability_score_pct": 92.0,
                "scores": {"L01_git_ci_governance": 15, "L04_cross_repo_contract_drift": 15},
                "defects": [],
            }
            for slug in CONTROL_PLANE_WEIGHTS
        ]
        for idx in range(490):
            synthetic.append({
                "repo_slug": f"metarang-service-{idx:03d}",
                "science_branch": f"branch-{idx % 8}",
                "ci_profile": "node" if idx % 2 == 0 else "golang",
                "stability_score_pct": 90.0,
                "scores": {"L01_git_ci_governance": 15, "L04_cross_repo_contract_drift": 15},
                "defects": [],
            })
        gm = compute_seven_governance_metrics(synthetic, operational_health_pct=100.0, readme_merged_count=500, readme_staged_count=0)
        self.assertEqual(gm["dynamic_n_repositories"], 500)
        self.assertAlmostEqual(gm["metrics"]["GPI"]["value"], 92.0, places=2)
        self.assertAlmostEqual(gm["metrics"]["CDR"]["value"], 100.0, places=2)
        self.assertGreater(gm["metrics"]["CCR"]["value"], 95.0)

    def test_schema_profiles_loaded_dynamically_with_zero_ae_hc_02_findings(self):
        from pathlib import Path
        from engine.cloud_gemini_7lang_worker import VAULT_REPOS
        from engine.governance_metrics import DEVICE_TIER_MAP
        from engine.modular_anti_hardcode_auditor import evaluate_ae_mod_rules
        from engine.ten_layer_auditor import TEN_LAYER_PROFILES

        self.assertEqual(len(DEVICE_TIER_MAP), 4)
        self.assertIn(".github", TEN_LAYER_PROFILES["ci_exempt_repos"])
        self.assertEqual(VAULT_REPOS["audit"], "audit-engine")

        root = Path(__file__).resolve().parents[1]
        descriptors = []
        for rel in (
            "engine/cloud_gemini_7lang_worker.py",
            "engine/governance_metrics.py",
            "engine/ten_layer_auditor.py",
        ):
            txt = (root / rel).read_text(encoding="utf-8")
            descriptors.append({"filename": rel, "status": "modified", "content": txt, "line_count": len(txt.splitlines())})
        findings = evaluate_ae_mod_rules(descriptors)
        self.assertEqual(findings, [], f"Expected 0 AE-HC-02 findings, got: {findings}")


if __name__ == "__main__":
    unittest.main()
