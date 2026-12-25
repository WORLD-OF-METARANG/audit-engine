#!/usr/bin/env python3
"""Canonical 41-Repository Forensic Dossier URL Index Builder & Verifier.

Task-UID: MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS

Builds and validates `catalog/dossier-url-index.json`, mapping every active
WORLD-OF-METARANG repository slug to its verified `FORENSIC_DOSSIER.md` and
`technical-analysis.json` paths and clickable GitHub blob URLs on `main`.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
from typing import Any

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOG_ROOT = REPO_ROOT / "catalog"
INDEX_REPOS_PATH = CATALOG_ROOT / "index-repos.json"
DOSSIER_INDEX_PATH = CATALOG_ROOT / "dossier-url-index.json"
BASE_BLOB_URL = "https://github.com/WORLD-OF-METARANG/audit-engine/blob/main"
DOSSIER_URL_RE = re.compile(
    r"^https://github\.com/WORLD-OF-METARANG/audit-engine/blob/main/catalog/[a-z0-9-]+/[A-Za-z0-9._-]+/FORENSIC_DOSSIER\.md$"
)
TECH_URL_RE = re.compile(
    r"^https://github\.com/WORLD-OF-METARANG/audit-engine/blob/main/catalog/[a-z0-9-]+/[A-Za-z0-9._-]+/technical-analysis\.json$"
)


def _sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def build_dossier_url_index(
    catalog_root: pathlib.Path = CATALOG_ROOT,
    index_repos_path: pathlib.Path = INDEX_REPOS_PATH,
) -> dict[str, Any]:
    """Scan `catalog/*/*/FORENSIC_DOSSIER.md` and reconcile against `index-repos.json`."""
    index_repos = json.loads(index_repos_path.read_text(encoding="utf-8"))
    repo_meta_map: dict[str, dict[str, Any]] = dict(index_repos.get("repositories") or {})

    entries: dict[str, dict[str, Any]] = {}
    for dossier_file in sorted(catalog_root.glob("*/*/FORENSIC_DOSSIER.md")):
        rel_dossier = dossier_file.relative_to(catalog_root.parent).as_posix()
        category = dossier_file.parent.parent.name
        slug = dossier_file.parent.name
        tech_file = dossier_file.parent / "technical-analysis.json"
        if not tech_file.is_file():
            raise FileNotFoundError(f"Missing technical-analysis.json for {slug} at {tech_file}")
        rel_tech = tech_file.relative_to(catalog_root.parent).as_posix()
        meta = repo_meta_map.get(slug, {})
        entries[slug] = {
            "repo_id": str(meta.get("repo_id") or ""),
            "repo_slug": slug,
            "catalog_category": category,
            "dossier_path": rel_dossier,
            "dossier_url": f"{BASE_BLOB_URL}/{rel_dossier}",
            "technical_analysis_path": rel_tech,
            "technical_analysis_url": f"{BASE_BLOB_URL}/{rel_tech}",
            "dossier_sha256": _sha256_file(dossier_file),
        }

    missing = sorted(set(repo_meta_map.keys()) - set(entries.keys()))
    if missing:
        raise ValueError(f"Missing FORENSIC_DOSSIER.md for indexed repositories: {missing}")

    return {
        "schema_version": "1.0.0",
        "task_uid": "MR-STAGE1-CROSSREPO-ARBITER-TH04-AND-DOSSIER-LINKS",
        "organization": "WORLD-OF-METARANG",
        "base_blob_url": BASE_BLOB_URL,
        "total_repositories": len(entries),
        "repositories": dict(sorted(entries.items(), key=lambda kv: (kv[1]["repo_id"] or "REPO-999", kv[0]))),
    }


def write_dossier_url_index(output_path: pathlib.Path = DOSSIER_INDEX_PATH) -> dict[str, Any]:
    index_doc = build_dossier_url_index()
    output_path.write_text(json.dumps(index_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return index_doc


def validate_dossier_url_index(
    index_path: pathlib.Path = DOSSIER_INDEX_PATH,
    catalog_root: pathlib.Path = CATALOG_ROOT,
) -> dict[str, Any]:
    """Validate that every repository entry resolves cleanly on disk and matches canonical blob URL format."""
    doc = json.loads(index_path.read_text(encoding="utf-8"))
    repos = doc.get("repositories")
    if not isinstance(repos, dict) or not repos:
        raise ValueError("dossier-url-index.json repositories map is empty")

    errors: list[str] = []
    for slug, rec in repos.items():
        d_path = catalog_root.parent / str(rec.get("dossier_path") or "")
        t_path = catalog_root.parent / str(rec.get("technical_analysis_path") or "")
        d_url = str(rec.get("dossier_url") or "")
        t_url = str(rec.get("technical_analysis_url") or "")
        if not d_path.is_file():
            errors.append(f"{slug}: missing dossier file {d_path}")
        if not t_path.is_file():
            errors.append(f"{slug}: missing technical-analysis file {t_path}")
        if not DOSSIER_URL_RE.match(d_url):
            errors.append(f"{slug}: invalid dossier_url {d_url}")
        if not TECH_URL_RE.match(t_url):
            errors.append(f"{slug}: invalid technical_analysis_url {t_url}")
        expected_d_url = f"{BASE_BLOB_URL}/{rec.get('dossier_path')}"
        if d_url != expected_d_url:
            errors.append(f"{slug}: dossier_url mismatch ({d_url} != {expected_d_url})")

    if errors:
        raise AssertionError("Dossier URL index validation failed:\n" + "\n".join(errors))
    return {"ok": True, "total_repositories": len(repos)}


if __name__ == "__main__":
    doc = write_dossier_url_index()
    res = validate_dossier_url_index()
    print(json.dumps({"written": str(DOSSIER_INDEX_PATH), **res}, indent=2))
