"""Ground-Truth Evidence Pack Loader & Validator for Gemini CLI + MCP README Orchestration."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_FP = ROOT / "catalog" / "index-40-repos.json"


def load_40_repo_catalog() -> dict:
    doc = json.loads(CATALOG_FP.read_text(encoding="utf-8"))
    if doc.get("total_repositories") != 40 or len(doc.get("repositories", {})) != 40:
        raise ValueError("Expected 40 repositories in catalog/index-40-repos.json")
    return doc
