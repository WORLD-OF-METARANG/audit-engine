#!/usr/bin/env python3
"""
WORLD-OF-METARANG / audit-engine — Isolated Repository Workspace Phase (clone + local MCP evidence).

Runs in its OWN workflow step, separate from LLM generation:
* `clone` is the only phase that may see `CROSS_REPO_TOKEN`; the token is handed to `git` via a
  scoped `GIT_CONFIG_*` extra header (never in argv, URLs, or persisted `.git/config`);
* every child process receives a minimal allow-listed environment (never `os.environ` wholesale),
  so Gemini keys and VCS tokens can never leak into git or node children.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.llm_output_guard import confine_path  # noqa: E402
from engine.repo_index_resolver import SAFE_SLUG_RE, build_worker_catalog  # noqa: E402

ENV_ALLOWLIST = ("PATH", "HOME", "LANG", "LC_ALL", "TMPDIR", "SYSTEMROOT")
ORG_GIT_BASE = "https://github.com/WORLD-OF-METARANG"


def get_work_dirs() -> tuple[Path, Path]:
    tmp_root = Path(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir())
    work_base = Path(os.environ.get("METARANG_WORK_BASE") or (tmp_root / "metarang-work"))
    bundle_out = Path(os.environ.get("METARANG_BUNDLE_OUT") or (tmp_root / "metarang-forensic-stage"))
    return work_base, bundle_out


def minimal_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = {k: os.environ[k] for k in ENV_ALLOWLIST if k in os.environ}
    env.update(extra or {})
    return env


def git_auth_env(token: str | None) -> dict[str, str]:
    env = {"GIT_TERMINAL_PROMPT": "0"}
    if token:
        b64 = base64.b64encode(f"x-access-token:{token}".encode("utf-8")).decode("ascii")
        env.update({
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
            "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {b64}",
        })
    return env


def validate_slugs(slugs: list[str], catalog: dict) -> list[str]:
    known = catalog.get("repositories", {})
    bad = [s for s in slugs if not SAFE_SLUG_RE.match(s) or s in {".", ".."} or s not in known]
    if bad:
        raise ValueError(f"Invalid or unregistered repository slug(s): {bad}")
    return slugs


def clone_repos(slugs: list[str], work_base: Path, catalog: dict, token: str | None = None) -> list[Path]:
    work_base.mkdir(parents=True, exist_ok=True)
    out = []
    for slug in validate_slugs(slugs, catalog):
        rdir = confine_path(work_base / slug, work_base)
        if rdir.exists():
            shutil.rmtree(rdir)
        cmd = ["git", "clone", "--depth", "1", "--single-branch", "--no-tags", "--branch", "main",
               f"{ORG_GIT_BASE}/{slug}.git", str(rdir)]
        res = subprocess.run(cmd, cwd=str(work_base), env=minimal_env(git_auth_env(token)),
                             capture_output=True, encoding="utf-8", errors="replace", timeout=600, check=False)
        if res.returncode != 0:
            raise RuntimeError(f"git clone failed for {slug} (exit {res.returncode})")
        print(f"  [CLONED] WORLD-OF-METARANG/{slug}", flush=True)
        out.append(rdir)
    return out


def prepare_mcp_workspace(work_base: Path, audit_vault_slug: str) -> None:
    """Mirrors only the committed catalog for the local MCP server (no CLI settings/trust files)."""
    work_base.mkdir(parents=True, exist_ok=True)
    ae_link = work_base / audit_vault_slug
    if audit_vault_slug and not ae_link.exists():
        shutil.copytree(ROOT / "catalog", ae_link / "catalog", dirs_exist_ok=True)


def query_local_mcp_context(slug: str, work_base: Path) -> str:
    mcp_script = ROOT / "mcp" / "polyrepo-stdio-server.mjs"
    if not mcp_script.is_file() or shutil.which("node") is None:
        return ""
    calls = [("initialize", {}), ("tools/call", {"name": "get_repo_evidence_pack", "arguments": {"repo_slug": slug}}),
             ("tools/call", {"name": "get_i18n_glossary", "arguments": {}})]
    rpc = "".join(json.dumps({"jsonrpc": "2.0", "id": i, "method": m, "params": p}) + "\n"
                  for i, (m, p) in enumerate(calls, start=1))
    res = subprocess.run(["node", str(mcp_script)], input=rpc,
                         env=minimal_env({"METARANG_ORG_BASE": str(work_base.resolve())}),
                         capture_output=True, encoding="utf-8", errors="replace", timeout=20, check=False)
    chunks = []
    for ln in (res.stdout or "").splitlines():
        try:
            obj = json.loads(ln)
        except ValueError:
            continue
        if isinstance(obj, dict) and obj.get("id") in (2, 3):
            chunks.extend(c["text"][:6000] for c in (obj.get("result") or {}).get("content", []) if c.get("text"))
    return "\n".join(chunks)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Isolated clone phase (token-scoped, no LLM keys).")
    ap.add_argument("phase", choices=["clone"])
    ap.add_argument("--repos-csv", required=True)
    args = ap.parse_args(argv)
    work_base, _ = get_work_dirs()
    slugs = [r.strip() for r in args.repos_csv.split(",") if r.strip()]
    clone_repos(slugs, work_base, build_worker_catalog(), (os.environ.get("CROSS_REPO_TOKEN") or "").strip() or None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
