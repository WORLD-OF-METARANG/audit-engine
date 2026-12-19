import unittest
from engine.evidence_pack_builder import load_40_repo_catalog


class TestEvidencePackCatalog(unittest.TestCase):
    def test_all_40_repos_classified_across_8_science_branches(self):
        doc = load_40_repo_catalog()
        self.assertEqual(doc["total_repositories"], 40)
        branches = {r["taxonomy"]["science_branch"] for r in doc["repositories"].values()}
        self.assertEqual(len(branches), 8)


if __name__ == "__main__":
    unittest.main()
