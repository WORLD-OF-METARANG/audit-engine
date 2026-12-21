import json
import pathlib
import re
import unittest

from engine.dossier_url_index import (
    BASE_BLOB_URL,
    CATALOG_ROOT,
    DOSSIER_INDEX_PATH,
    DOSSIER_URL_RE,
    INDEX_REPOS_PATH,
    TECH_URL_RE,
    build_dossier_url_index,
    validate_dossier_url_index,
)


class TestDossierUrlIndex(unittest.TestCase):
    def test_all_41_dossiers_indexed_and_exist_on_disk(self):
        self.assertTrue(DOSSIER_INDEX_PATH.is_file(), "catalog/dossier-url-index.json must exist")
        doc = json.loads(DOSSIER_INDEX_PATH.read_text(encoding="utf-8"))
        index_repos = json.loads(INDEX_REPOS_PATH.read_text(encoding="utf-8"))
        expected_slugs = set(index_repos["repositories"].keys())
        indexed_slugs = set(doc["repositories"].keys())

        self.assertEqual(len(indexed_slugs), 41)
        self.assertEqual(doc["total_repositories"], 41)
        self.assertEqual(indexed_slugs, expected_slugs)

        res = validate_dossier_url_index(DOSSIER_INDEX_PATH, CATALOG_ROOT)
        self.assertTrue(res["ok"])
        self.assertEqual(res["total_repositories"], 41)

    def test_every_dossier_url_matches_canonical_github_blob_format(self):
        doc = json.loads(DOSSIER_INDEX_PATH.read_text(encoding="utf-8"))
        for slug, rec in doc["repositories"].items():
            d_url = rec["dossier_url"]
            t_url = rec["technical_analysis_url"]
            self.assertRegex(d_url, DOSSIER_URL_RE, f"{slug} dossier_url must be full clickable blob URL")
            self.assertRegex(t_url, TECH_URL_RE, f"{slug} technical_analysis_url must be full clickable blob URL")
            self.assertTrue(d_url.startswith(f"{BASE_BLOB_URL}/catalog/"))
            self.assertNotIn("WORLD-OF-METARANG/audit-engine/catalog", d_url.replace("https://github.com/", ""))
            self.assertTrue((CATALOG_ROOT.parent / rec["dossier_path"]).is_file())
            self.assertTrue((CATALOG_ROOT.parent / rec["technical_analysis_path"]).is_file())

    def test_sec_rt_02_repo_topology_dossier_regression(self):
        doc = json.loads(DOSSIER_INDEX_PATH.read_text(encoding="utf-8"))
        rt = doc["repositories"]["repo-topology"]
        self.assertEqual(
            rt["dossier_url"],
            "https://github.com/WORLD-OF-METARANG/audit-engine/blob/main/catalog/architecture-topology/repo-topology/FORENSIC_DOSSIER.md",
        )
        dossier_file = CATALOG_ROOT.parent / rt["dossier_path"]
        self.assertTrue(dossier_file.is_file())
        content = dossier_file.read_text(encoding="utf-8")
        self.assertIn("SEC-RT-02", content)
        self.assertIn("scripts/analyze_snapshots.py", content)

    def test_committed_index_matches_fresh_build(self):
        committed = json.loads(DOSSIER_INDEX_PATH.read_text(encoding="utf-8"))
        fresh = build_dossier_url_index()
        self.assertEqual(committed, fresh)


if __name__ == "__main__":
    unittest.main()
