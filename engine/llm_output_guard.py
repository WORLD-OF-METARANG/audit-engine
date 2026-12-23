"""
WORLD-OF-METARANG / audit-engine — LLM Output Secret Guard (MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING).

Fail-closed scanner applied to every LLM-generated Markdown artefact BEFORE it touches disk.
If any credential-like pattern is detected the artefact is rejected and never written.
Only pattern *names* are ever reported — matched values are never echoed or logged.
"""
from __future__ import annotations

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


def guarded_write_text(path: Path, text: str, label: str | None = None) -> bool:
    """Writes LF-normalised `text` to `path` only if clean. Returns False (no write) on rejection."""
    hits = scan_for_secrets(text)
    if hits:
        print(f"    [OUTPUT-GUARD REJECT] {label or Path(path).name}: {hits} — file NOT written", flush=True)
        return False
    fp = Path(path)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    return True
