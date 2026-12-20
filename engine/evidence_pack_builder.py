"""Ground-Truth Evidence Pack Loader & Validator for Gemini CLI + MCP README Orchestration."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_CATALOG_FP = ROOT / "catalog" / "index-repos.json"
LEGACY_CATALOG_FP = ROOT / "catalog" / "index-40-repos.json"
CATALOG_FP = CANONICAL_CATALOG_FP if CANONICAL_CATALOG_FP.is_file() else LEGACY_CATALOG_FP


def load_repo_catalog() -> dict:
    fp = CANONICAL_CATALOG_FP if CANONICAL_CATALOG_FP.is_file() else LEGACY_CATALOG_FP
    doc = json.loads(fp.read_text(encoding="utf-8"))
    repos = doc.get("repositories", {})
    total = int(doc.get("total_repositories", 0))
    if total < 1 or total != len(repos):
        raise ValueError(
            f"Catalog total_repositories ({total}) does not match len(repositories) ({len(repos)}) in {fp.name}"
        )
    return doc


# Backward-compatible alias for existing callers
load_40_repo_catalog = load_repo_catalog

