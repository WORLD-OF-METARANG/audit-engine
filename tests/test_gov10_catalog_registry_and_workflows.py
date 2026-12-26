"""M0.5 GOV-10 Regression Suite for audit-engine (MR-AUDIT-REM-09 Stage 2)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.dossier_url_index import DOSSIER_INDEX_PATH, build_dossier_url_index  # noqa: E402
from engine.modular_anti_hardcode_auditor import HARDCODED_REPO_COUNT_RE  # noqa: E402


class TestGov10CatalogRegistryAndWorkflows(unittest.TestCase):
    def test_all_workflows_enforce_root_default_deny_permissions_and_safe_key_pool(self):
        wf_dir = ROOT / ".github" / "workflows"
        yml_files = sorted(wf_dir.glob("*.yml"))
        self.assertGreaterEqual(len(yml_files), 4)
        for wf in yml_files:
            raw = wf.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF forbidden in {wf.name}")
            doc = yaml.safe_load(raw.decode("utf-8"))
            self.assertEqual(doc.get("permissions"), {}, f"{wf.name} must set root permissions: {{}}")
            for job_id, job_cfg in (doc.get("jobs") or {}).items():
                self.assertIsInstance(
                    job_cfg.get("permissions"),
                    dict,
                    f"{wf.name} job {job_id} must declare explicit least-privilege permissions",
                )

        core_doc = yaml.safe_load((wf_dir / "metarang-core.yml").read_text(encoding="utf-8"))
        sec_secrets = (core_doc["jobs"]["security-gate"].get("secrets") or {})
        spec_secrets = (core_doc["jobs"]["ai-spec-gate"].get("secrets") or {})
        self.assertNotIn("GEMINI_API_KEY_POOL", sec_secrets)
        self.assertEqual(spec_secrets.get("GEMINI_API_KEY_POOL"), "${{ secrets.GEMINI_API_KEY_POOL }}")

        cyclic_txt = (wf_dir / "cyclic-audit-loop.yml").read_text(encoding="utf-8")
        cyclic_doc = yaml.safe_load(cyclic_txt)
        cyclic_on = cyclic_doc.get("on") or cyclic_doc.get(True) or {}
        self.assertIn("workflow_dispatch", cyclic_on)
        self.assertEqual(cyclic_on["schedule"][0]["cron"], "30 */6 * * *")
        self.assertEqual(cyclic_txt.count("PYTHONPATH=."), 3)

    def test_debt_ae_01_registry_normalization_and_security_http3_api_parity(self):
        hub_reg_fp = ROOT.parent / "task-hub" / "schema" / "repo-registry.json"
        expected_ci_profile = "golang"
        if hub_reg_fp.is_file():
            hub_repos = json.loads(hub_reg_fp.read_text(encoding="utf-8")).get("repositories", [])
            for item in hub_repos:
                if item.get("name") == "security-http3-api":
                    expected_ci_profile = item["ci_profile"]
                    break

        sh3_dir = ROOT.parent / "security-http3-api"
        url_re = re.compile(r"https://github\.com/WORLD-OF-METARANG/security-http3-api/blob/main/([A-Za-z0-9._/-]+)")

        for reg_name, expected_min in (("repos-40.json", 40), ("repos-registry.json", 41)):
            fp = ROOT / "registry" / reg_name
            doc = json.loads(fp.read_text(encoding="utf-8"))
            repos = doc["repositories"]
            self.assertGreaterEqual(len(repos), expected_min)
            ae_entry = repos[39]
            self.assertEqual(ae_entry.get("name"), "audit-engine")
            self.assertEqual(ae_entry.get("repo_slug"), "audit-engine")
            self.assertEqual(ae_entry.get("repo_id"), "REPO-040")

            sh3_entry = repos[27]
            self.assertEqual(sh3_entry.get("name"), "security-http3-api")
            self.assertEqual(sh3_entry.get("ci_profile"), expected_ci_profile)
            summary = str(sh3_entry.get("raw_tech_summary") or "")
            self.assertNotIn("HTTP 404", summary)
            self.assertTrue(sh3_entry.get("detected_stack"))
            m = url_re.search(summary)
            self.assertIsNotNone(m, f"{reg_name} security-http3-api raw_tech_summary must include canonical blob URL")
            if sh3_dir.is_dir():
                self.assertTrue((sh3_dir / m.group(1)).is_file(), f"Missing target file {m.group(1)}")

    def test_reconciled_catalog_findings_preserve_rows_and_match_dossier_index(self):
        cases = [
            (".github", ["SEC-GH-01", "SEC-GH-02", "SEC-GH-03", "SEC-GH-04"], 4, []),
            ("ci-actions", ["SEC-CI-01", "SEC-CI-02", "SEC-CI-03", "SEC-CI-04", "SEC-CI-05"], 5, []),
            ("audit-engine", ["SEC-AE-01", "SEC-AE-02", "SEC-AE-03", "SEC-AE-04", "SEC-AE-05"], 5, ["DEBT-AE-01"]),
        ]
        for slug, sec_ids, min_count, debt_ids in cases:
            base = ROOT / "catalog" / "devops-cybersecurity" / slug
            tech = json.loads((base / "technical-analysis.json").read_text(encoding="utf-8"))
            sec_findings = tech["security_and_ci_findings"]
            self.assertGreaterEqual(len(sec_findings), min_count)
            by_id = {f["id"]: f for f in sec_findings}
            for fid in sec_ids:
                self.assertIn(fid, by_id)
                self.assertEqual(by_id[fid].get("status"), "REMEDIATED")
            debt_by_id = {f["id"]: f for f in tech.get("hyperscale_and_debt_findings", [])}
            for did in debt_ids:
                self.assertEqual(debt_by_id[did].get("status"), "REMEDIATED")

            md = (base / "FORENSIC_DOSSIER.md").read_text(encoding="utf-8")
            for fid in sec_ids + debt_ids:
                self.assertIn(fid, md)
            self.assertIn("REMEDIATED", md)

        committed = json.loads(DOSSIER_INDEX_PATH.read_text(encoding="utf-8"))
        fresh = build_dossier_url_index()
        self.assertEqual(committed, fresh)
        committed_sha = hashlib.sha256(json.dumps(committed, sort_keys=True).encode("utf-8")).hexdigest()
        fresh_sha = hashlib.sha256(json.dumps(fresh, sort_keys=True).encode("utf-8")).hexdigest()
        self.assertEqual(committed_sha, fresh_sha)

    def test_dna_210_agents_md_and_zero_manifest_hygiene(self):
        self.assertFalse((ROOT / "requirements.txt").exists())
        self.assertFalse((ROOT / "pyproject.toml").exists())
        self.assertIn("* text=auto eol=lf", (ROOT / ".gitattributes").read_text(encoding="utf-8"))

        dna = json.loads((ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        self.assertEqual(dna.get("dna_schema_version"), "2.1.0")
        self.assertEqual(dna.get("repo_slug"), "audit-engine")

        agents_txt = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(agents_txt.splitlines()), 60)
        self.assertIn("## 0. Autonomous Preflight Bootloader", agents_txt)
        self.assertIsNone(HARDCODED_REPO_COUNT_RE.search(agents_txt))
        self.assertIsNone(HARDCODED_REPO_COUNT_RE.search((ROOT / "GEMINI.md").read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
