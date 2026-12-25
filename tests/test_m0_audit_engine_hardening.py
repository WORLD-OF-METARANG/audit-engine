"""M0.2 Regression Suite for audit-engine (SEC-AE-01..05, Issue #32 & Q-195)."""
from __future__ import annotations

import ssl
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.badge_generator import generate_all_badges, resolve_repo_stability_pct
from engine.llm_output_guard import PathConfinementError, confine_path, confined_write_json, guarded_write_text
from engine.operational_flow_probes import _http_json, build_verified_tls_context, validate_probe_schema
from engine.ten_layer_auditor import TEN_LAYER_WEIGHTS, audit_repo_10_layers


class TestM0AuditEngineHardening(unittest.TestCase):
    def test_sec_ae_01_and_issue32_workflows_hardened(self):
        sync_wf = (ROOT / ".github/workflows/cloud-gemini-7lang-readme-sync.yml").read_text(encoding="utf-8")
        self.assertIn("permissions: {}", sync_wf)
        self.assertIn("--force-with-lease", sync_wf)
        self.assertNotRegex(sync_wf, r"--force(?!-with-lease)")
        self.assertNotIn("@google/gemini-cli", sync_wf)

        cyclic_wf = (ROOT / ".github/workflows/cyclic-audit-loop.yml").read_text(encoding="utf-8")
        self.assertIn("permissions: {}", cyclic_wf)
        self.assertIn("PyYAML==", cyclic_wf)
        self.assertIn("pytest==", cyclic_wf)
        self.assertIn("python -m pytest -v tests/", cyclic_wf)

    def test_sec_ae_02_gitignore_blocks_bytecode(self):
        gi = ROOT / ".gitignore"
        self.assertTrue(gi.is_file(), ".gitignore must exist at repository root")
        txt = gi.read_text(encoding="utf-8")
        self.assertIn("__pycache__/", txt)
        self.assertIn("*.py[cod]", txt)

    def test_sec_ae_03_http_probe_tls_auth_and_schema_hardening(self):
        ctx = build_verified_tls_context()
        self.assertEqual(ctx.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(ctx.check_hostname)
        self.assertGreaterEqual(ctx.minimum_version, ssl.TLSVersion.TLSv1_2)

        with self.assertRaises(ValueError):
            _http_json("http://insecure.example.com/health")

        self.assertFalse(validate_probe_schema(["not-a-dict"], {"ok": bool}))
        self.assertFalse(validate_probe_schema({"ok": "yes"}, {"ok": bool}))
        self.assertTrue(validate_probe_schema({"ok": True, "bale_router_bound": True}, {"ok": bool}))

        seen_headers: dict[str, str] = {}

        def fake_ok(req, timeout=0, context=None):
            self.assertIsInstance(context, ssl.SSLContext)
            seen_headers.update(dict(req.header_items()))
            cm = mock.MagicMock()
            cm.__enter__.return_value.status = 200
            cm.__enter__.return_value.read.return_value = b'{"ok": true, "bale_router_bound": true}'
            return cm

        with mock.patch("urllib.request.urlopen", side_effect=fake_ok):
            st, body = _http_json(
                "https://example.metarang.com/health",
                required_schema={"ok": bool, "bale_router_bound": bool},
                env={"AUDIT_PROBE_API_KEY": "probe-token-test"},
            )
        self.assertEqual(st, 200)
        self.assertTrue(body["ok"])
        self.assertEqual(seen_headers.get("X-audit-key"), "probe-token-test")

        with mock.patch("urllib.request.urlopen", side_effect=ssl.SSLError("bad cert")):
            st_tls, info_tls = _http_json("https://example.metarang.com/health")
        self.assertEqual(st_tls, -1)
        self.assertIn("tls_error", info_tls)

        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError(ssl.SSLError("mitm"))):
            st_wrapped, _ = _http_json("https://example.metarang.com/health")
        self.assertEqual(st_wrapped, -1)

    def test_sec_ae_04_output_path_confinement(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            inside = confine_path(base / "vaults/audit-engine/out.md", base)
            self.assertTrue(str(inside).startswith(str(base.resolve())))
            with self.assertRaises(PathConfinementError):
                confine_path(base / "../escape.md", base)
            with self.assertRaises(PathConfinementError):
                guarded_write_text(base.parent / "escape.md", "# Bad\n", allowed_root=base)
            fp = confined_write_json(base / "sub/meta.json", {"ok": True}, allowed_root=base)
            self.assertTrue(fp.is_file())

    def test_sec_ae_05_badge_uses_computed_score_not_hardcoded_95(self):
        sample_report = {
            "audit_version": "AUDIT-v2026.12.19-R3",
            "organization_avg_stability_pct": 89.2,
            "operational_flows": {"operational_health_pct": 100},
            "total_repositories": 41,
            "total_defects_detected": 0,
            "repositories": [{"repo_slug": "audit-engine", "stability_score_pct": 87}],
        }
        self.assertEqual(resolve_repo_stability_pct(sample_report, "audit-engine"), 87)
        with tempfile.TemporaryDirectory() as td:
            bdir = Path(td)
            generate_all_badges(sample_report, bdir)
            svg = (bdir / "audit-engine.svg").read_text(encoding="utf-8")
            self.assertIn("87% | AUDIT-v2026.12.19-R3", svg)
            self.assertNotIn("95%", svg)

    def test_q195_ten_layer_auditor_dynamic_l04_l07_l10(self):
        self.assertEqual(sum(TEN_LAYER_WEIGHTS.values()), 100)
        locales = [{"code": "en"}, {"code": "fa"}]
        meta = {"repo_id": "REPO-901", "slug": "demo-svc", "domain_category": "core", "primary_stack": "python"}
        with tempfile.TemporaryDirectory() as td:
            rdir = Path(td) / "demo-svc"
            (rdir / ".github/workflows").mkdir(parents=True)
            (rdir / "engine").mkdir()
            (rdir / "engine/mod.py").write_text("x = 1\n", encoding="utf-8")
            (rdir / ".github/workflows/bad.yml").write_text(
                "name: Bad\non: [push]\njobs:\n  j:\n    runs-on: ubuntu-latest\n"
                "    secrets: inherit\n    uses: WORLD-OF-METARANG/ci-actions/.github/workflows/reusable-auto-ci.yml@main\n",
                encoding="utf-8",
            )
            res = audit_repo_10_layers(meta, rdir, locales)
            self.assertLess(res["scores"]["L04_cross_repo_contract_drift"], 15)
            self.assertLess(res["scores"]["L07_code_health_complexity"], 5)
            self.assertLess(res["scores"]["L10_operational_sla_hygiene"], 6)


if __name__ == "__main__":
    unittest.main()
