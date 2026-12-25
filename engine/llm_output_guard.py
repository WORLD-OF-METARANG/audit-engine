"""
WORLD-OF-METARANG / audit-engine — LLM Output Secret & Path Confinement Guard.

Fail-closed scanner and directory confinement guard applied to every generated
artefact BEFORE it touches disk.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SECRET_PATTERNS: dict[str, re.Pattern[str]] = {
    "github_classic_pat": re.compile(r"ghp_[A-Za-z0-9]{16,}"),
    "github_oauth_token": re.compile(r"gho_[A-Za-z0-9]{16,}"),
    "github_server_token": re.compile(r"ghs_[A-Za-z0-9]{16,}"),
    "github_fine_grained_pat": re.compile(r"github_pat_[A-Za-z0-9_]{16,}"),
    "google_api_key": re.compile(r"AIza[0-9A-Za-z_-]{20,}"),
    "google_aq_token": re.compile(r"(?<![A-Za-z0-9])AQ\.[0-9A-Za-z_-]{16,}"),
    "pem_private_block": re.compile(r"-----BEGIN [A-Z0-9 ]{0,40}-----"),
    "slack_token": re.compile(r"xox[bap]-[0-9A-Za-z-]{8,}"),
}


class UnsafeLLMOutputError(RuntimeError):
    """Raised when generated content contains credential-like material."""


class PathConfinementError(RuntimeError):
    """Raised when a target path escapes its confined workspace/bundle root."""


def confine_path(target: Path, allowed_root: Path, *, allow_root_equal: bool = False) -> Path:
    """Resolve `target` and verify it remains strictly inside `allowed_root` without symlink escape."""
    raw_target = Path(target)
    if ".." in raw_target.parts:
        raise PathConfinementError(f"Parent traversal segment rejected: {raw_target}")
    root_real = Path(allowed_root).resolve()
    probe = raw_target if raw_target.is_absolute() else (root_real / raw_target)
    cur = probe
    while True:
        if cur.exists() and cur.is_symlink():
            raise PathConfinementError(f"Symlink escape rejected: {cur}")
        if cur == cur.parent or cur == root_real:
            break
        cur = cur.parent
    target_real = probe.resolve()
    if allow_root_equal and target_real == root_real:
        return target_real
    if target_real == root_real or not target_real.is_relative_to(root_real):
        raise PathConfinementError(f"Path {target_real} escapes confined root {root_real}")
    return target_real


def scan_for_secrets(text: str) -> list[str]:
    """Returns the sorted names of matched secret patterns (never the matched values)."""
    body = text or ""
    return sorted(name for name, pat in SECRET_PATTERNS.items() if pat.search(body))


def assert_safe_output(text: str, label: str = "llm-output") -> str:
    """Returns `text` unchanged when clean; raises UnsafeLLMOutputError otherwise."""
    hits = scan_for_secrets(text)
    if hits:
        raise UnsafeLLMOutputError(f"[OUTPUT-GUARD REJECT] {label}: secret patterns detected {hits}")
    return text


def guarded_write_text(
    path: Path,
    text: str,
    label: str | None = None,
    *,
    allowed_root: Path | None = None,
) -> bool:
    """Writes LF-normalised `text` to `path` (confined to `allowed_root` when given) only if clean."""
    fp = confine_path(Path(path), Path(allowed_root)) if allowed_root is not None else Path(path)
    hits = scan_for_secrets(text)
    if hits:
        print(f"    [OUTPUT-GUARD REJECT] {label or fp.name}: {hits} — file NOT written", flush=True)
        return False
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    return True


def confined_write_json(path: Path, payload: dict, *, allowed_root: Path, label: str = "json-output") -> Path:
    """Serializes JSON, verifies zero secret leakage, and writes strictly inside `allowed_root`."""
    fp = confine_path(Path(path), Path(allowed_root))
    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    assert_safe_output(serialized, label=label)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(serialized, encoding="utf-8", newline="\n")
    return fp
