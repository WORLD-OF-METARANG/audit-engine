import unittest
from engine.evidence_pack_builder import load_repo_catalog, load_40_repo_catalog
from engine.ten_layer_auditor import load_dynamic_registry


class TestEvidencePackCatalog(unittest.TestCase):
    def test_all_active_repos_classified_dynamically(self):
        doc = load_repo_catalog()
        expected_n = len(load_dynamic_registry())
        self.assertEqual(doc["total_repositories"], expected_n)
        self.assertEqual(len(doc["repositories"]), expected_n)
        self.assertEqual(load_40_repo_catalog()["total_repositories"], expected_n)
        branches = {r["taxonomy"]["science_branch"] for r in doc["repositories"].values()}
        self.assertGreaterEqual(len(branches), 7)


if __name__ == "__main__":
    unittest.main()
