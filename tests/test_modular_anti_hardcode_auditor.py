import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.modular_anti_hardcode_auditor import evaluate_ae_mod_rules


class TestModularAntiHardcodeAuditor(unittest.TestCase):
    def test_ae_mod_01_vetoes_oversized_gs_and_new_script(self):
        big_gs = "\n".join(f"var x{i} = {i};" for i in range(145))
        findings = evaluate_ae_mod_rules(
            [{"filename": "scripts/sheets-modules/00_Huge.gs", "status": "added", "content": big_gs}],
            sheets_simulator_passed=True,
        )
        codes = {f["rule_code"] for f in findings}
        self.assertIn("AE-MOD-01", codes)

        big_py = "\n".join(f"x_{i} = {i}" for i in range(305))
        py_findings = evaluate_ae_mod_rules(
            [{"filename": "scripts/new_monolith.py", "status": "added", "content": big_py}],
        )
        self.assertIn("AE-MOD-01", {f["rule_code"] for f in py_findings})

    def test_ae_hc_02_vetoes_hardcoded_repo_counts_slug_arrays_and_gs_headers(self):
        bad_gs = (
            'const REPO_REGISTRY_HEADERS = ["repo_id", "repo_slug"];\n'
            'const TOTAL_REPOS = 41;\n'
            'const SLUGS = ["web-nextjs","app-reactjs","sso-core","task-hub","ci-actions","audit-engine"];\n'
        )
        findings = evaluate_ae_mod_rules(
            [{"filename": "scripts/sheets-modules/03_Exec.gs", "status": "modified", "content": bad_gs}],
            sheets_simulator_passed=True,
        )
        codes = {f["rule_code"] for f in findings}
        self.assertIn("AE-HC-02", codes)

    def test_ae_iso_03_vetoes_monolithic_multi_tab_gs(self):
        mono_gs = (
            "function syncTabA() {}\n"
            "function syncTabB() {}\n"
            "function syncTabC() {}\n"
        )
        findings = evaluate_ae_mod_rules(
            [{"filename": "scripts/sheets-modules/99_Mono.gs", "status": "modified", "content": mono_gs}],
            sheets_simulator_passed=True,
        )
        self.assertIn("AE-ISO-03", {f["rule_code"] for f in findings})

    def test_ae_sim_04_vetoes_gs_or_contract_edit_without_simulator(self):
        clean_gs = "function helper_() { return 1; }\n"
        findings = evaluate_ae_mod_rules(
            [{"filename": "scripts/sheets-modules/00_ContractAndDigest.gs", "status": "modified", "content": clean_gs}],
        )
        self.assertIn("AE-SIM-04", {f["rule_code"] for f in findings})

    def test_clean_modular_gs_with_simulator_passes_all_four_rules(self):
        clean_gs = "function loadManifest_(url) { return UrlFetchApp.fetch(url); }\n"
        findings = evaluate_ae_mod_rules(
            [
                {"filename": "scripts/sheets-modules/00_ContractAndDigest.gs", "status": "added", "content": clean_gs},
                {"filename": "worker/test/sheets-modules-simulator.test.mjs", "status": "added", "content": "// vm sim"},
            ],
        )
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
