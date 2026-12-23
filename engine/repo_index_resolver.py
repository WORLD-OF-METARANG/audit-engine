"""
WORLD-OF-METARANG / audit-engine — Dynamic Repository Index Resolver (AE-HC-02).

Resolves the active repository set exclusively from `task-hub/schema/repo-registry.json`
(zero hardcoded slug lists or repository counts) and joins it with taxonomy evidence packs
from `catalog/index-repos.json`. Resolution order (reusing `ten_layer_auditor.load_dynamic_registry`):
  1. local sibling clone `<METARANG_ORG_BASE>/task-hub/schema/repo-registry.json`;
  2. raw GitHub fetch of task-hub `main` (disable with `METARANG_REGISTRY_FETCH=0`);
  3. committed local registry aliases under `registry/`.
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.evidence_pack_builder import load_repo_catalog  # noqa: E402
from engine.ten_layer_auditor import load_dynamic_registry  # noqa: E402

REGISTRY_REL = Path("task-hub") / "schema" / "repo-registry.json"
REGISTRY_RAW_URL = "https://raw.githubusercontent.com/WORLD-OF-METARANG/task-hub/main/schema/repo-registry.json"
SAFE_SLUG_RE = re.compile(r"^[a-zA-Z0-9._-]+$")
MAX_REGISTRY_BYTES = 8 * 1024 * 1024


def resolve_org_base() -> Path:
    return Path(os.environ.get("METARANG_ORG_BASE") or ROOT.parent)


def _fetch_enabled(allow_fetch: bool | None) -> bool:
    if allow_fetch is not None:
        return allow_fetch
    return os.environ.get("METARANG_REGISTRY_FETCH", "1").strip() not in {"0", "false", "no"}


def _fetch_remote_registry(url: str = REGISTRY_RAW_URL) -> list[dict] | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "metarang-audit-engine/registry-resolver"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read(MAX_REGISTRY_BYTES + 1)
        if len(raw) > MAX_REGISTRY_BYTES:
            return None
        doc = json.loads(raw.decode("utf-8"))
        if not isinstance(doc, dict) or not isinstance(doc.get("repositories"), list):
            return None
        with tempfile.TemporaryDirectory(prefix="metarang-registry-") as tmp:
            fp = Path(tmp) / REGISTRY_REL
            fp.parent.mkdir(parents=True, exist_ok=True)
            fp.write_text(json.dumps(doc), encoding="utf-8")
            return load_dynamic_registry(Path(tmp))
    except (OSError, ValueError):
        return None


def load_active_registry(org_base: Path | None = None, allow_fetch: bool | None = None) -> list[dict]:
    base = Path(org_base) if org_base is not None else resolve_org_base()
    if (base / REGISTRY_REL).is_file():
        return load_dynamic_registry(base)
    if _fetch_enabled(allow_fetch):
        remote = _fetch_remote_registry()
        if remote:
            return remote
    return load_dynamic_registry(base)


def _safe_component(value: str, default: str = "unclassified") -> str:
    v = str(value or "").strip()
    return v if SAFE_SLUG_RE.match(v) and v not in {".", ".."} else default


def synthesize_pack(entry: dict) -> dict:
    """Minimal evidence pack for an active repository that is not yet in the taxonomy catalog."""
    return {
        "repo_id": entry.get("repo_id") or "REPO-UNCLASSIFIED",
        "repo_slug": entry["slug"],
        "taxonomy": {
            "science_branch": _safe_component(entry.get("science_branch")),
            "execution_plane": str(entry.get("layer") or "unclassified"),
            "criticality_tier": "unclassified",
            "primary_stack_detected": str(entry.get("primary_stack") or "Multi-Stack"),
            "audit_readiness_pct": 0,
        },
        "entrypoints": [],
        "build_and_test_scripts": {},
    }


def build_worker_catalog(org_base: Path | None = None, catalog_doc: dict | None = None,
                         allow_fetch: bool | None = None) -> dict:
    """Active-registry-driven catalog: {'total_repositories': N, 'repositories': {slug: pack}}."""
    active = load_active_registry(org_base, allow_fetch)
    if catalog_doc is None:
        try:
            catalog_doc = load_repo_catalog()
        except (OSError, ValueError):
            catalog_doc = {}
    packs = (catalog_doc or {}).get("repositories", {}) or {}
    repos: dict[str, dict] = {}
    for entry in active:
        slug = str(entry.get("slug") or "").strip()
        if not slug or not SAFE_SLUG_RE.match(slug) or slug in repos:
            continue
        pack = dict(packs.get(slug) or synthesize_pack(entry))
        tx = dict(pack.get("taxonomy") or {})
        tx["science_branch"] = _safe_component(tx.get("science_branch"))
        pack["taxonomy"] = tx
        repos[slug] = pack
    return {"total_repositories": len(repos), "repositories": repos}
