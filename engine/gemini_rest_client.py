"""
WORLD-OF-METARANG / audit-engine — Stateless Isolated Gemini REST Client.

Replaces the former `@google/gemini-cli` subprocess transport (A05-03). Properties:
* stdlib `urllib` HTTPS only; no child processes, no settings files, no environment hand-off;
* API key travels ONLY in the `x-goog-api-key` header (never in the URL query string);
* key-pool rotation (`GEMINI_API_KEY_POOL`, comma/newline separated; falls back to
  `GEMINI_FORENSIC_API_KEY` / `GEMINI_API_KEY`) and model rotation on 429 / 5xx / 404;
* rules are sent via top-level `system_instruction`; keys are never printed (index only).
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable, Mapping

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
DEFAULT_MODEL_CASCADE: tuple[str, ...] = ("gemini-2.5-flash", "gemini-2.5-flash-lite")
DEPRECATED_MODEL_PREFIXES: tuple[str, ...] = ("gemini-1.", "gemini-2.0")
MODEL_SLUG_RE = re.compile(r"^gemini-[0-9][0-9a-z.-]{0,60}$")
ROTATE_KEY_CODES = frozenset({401, 403, 429, 500, 502, 503, 504})
NEXT_MODEL_CODES = frozenset({400, 404})
KEY_POOL_SPLIT_RE = re.compile(r"[,\r\n]+")


class GeminiExhaustedError(RuntimeError):
    """Raised when every key x model combination failed (message never contains key material)."""


def parse_key_pool(env: Mapping[str, str] | None = None) -> list[str]:
    env = os.environ if env is None else env
    keys = [k.strip() for k in KEY_POOL_SPLIT_RE.split(env.get("GEMINI_API_KEY_POOL", "") or "") if k.strip()]
    if not keys:
        keys = [(env.get(n) or "").strip() for n in ("GEMINI_FORENSIC_API_KEY", "GEMINI_API_KEY")]
    return list(dict.fromkeys(k for k in keys if k))


def is_supported_model(slug: str) -> bool:
    return bool(MODEL_SLUG_RE.match(slug or "")) and not slug.startswith(DEPRECATED_MODEL_PREFIXES)


def resolve_model_cascade(env: Mapping[str, str] | None = None) -> list[str]:
    env = os.environ if env is None else env
    preferred = (env.get("PREFERRED_GEMINI_MODEL") or "").strip()
    head = [preferred] if is_supported_model(preferred) else []
    return list(dict.fromkeys([*head, *DEFAULT_MODEL_CASCADE]))


def build_payload(system_instruction: str, user_text: str, temperature: float, max_tokens: int) -> bytes:
    return json.dumps({
        "system_instruction": {"parts": [{"text": system_instruction}]},
        "contents": [{"role": "user", "parts": [{"text": user_text}]}],
        "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens},
    }, ensure_ascii=False).encode("utf-8")


def build_request(model: str, api_key: str, payload: bytes) -> urllib.request.Request:
    if not is_supported_model(model):
        raise ValueError(f"Unsupported Gemini model slug: {model!r}")
    url = f"{GEMINI_API_BASE}/{urllib.parse.quote(model, safe='.-')}:generateContent"
    headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}
    return urllib.request.Request(url, data=payload, headers=headers, method="POST")


def extract_text(body: dict) -> str:
    parts = (((body.get("candidates") or [{}])[0].get("content") or {}).get("parts")) or []
    return "\n".join(p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text"))


class GeminiRestClient:
    def __init__(self, keys: list[str], models: list[str] | None = None, timeout_s: float = 240.0,
                 backoff_s: float = 2.0, sleep: Callable[[float], None] = time.sleep):
        self._keys = [k for k in keys if k]
        if not self._keys:
            raise ValueError("No Gemini API key configured (GEMINI_API_KEY_POOL / GEMINI_FORENSIC_API_KEY / GEMINI_API_KEY)")
        self.models = [m for m in (models or list(DEFAULT_MODEL_CASCADE)) if is_supported_model(m)]
        if not self.models:
            raise ValueError("No supported Gemini model in cascade")
        self.timeout_s, self.backoff_s, self._sleep = timeout_s, backoff_s, sleep

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None, **kwargs) -> "GeminiRestClient":
        return cls(parse_key_pool(env), resolve_model_cascade(env), **kwargs)

    @property
    def key_count(self) -> int:
        return len(self._keys)

    def generate(self, system_instruction: str, user_text: str, temperature: float = 0.2,
                 max_output_tokens: int = 8192) -> str:
        payload = build_payload(system_instruction, user_text, temperature, max_output_tokens)
        last = "no-attempt"
        for model in self.models:
            for idx, key in enumerate(self._keys, start=1):
                tag = f"model={model} key#{idx}/{len(self._keys)}"
                try:
                    with urllib.request.urlopen(build_request(model, key, payload), timeout=self.timeout_s) as resp:
                        text = extract_text(json.loads(resp.read().decode("utf-8", errors="replace") or "{}"))
                    if text.strip():
                        print(f"    [GEMINI-REST OK] {tag} ({len(text):,} chars)", flush=True)
                        return text
                    last = f"{tag} empty-response"
                except urllib.error.HTTPError as he:
                    last = f"{tag} HTTP {he.code}"
                    print(f"    [GEMINI-REST ROTATE] {last}", flush=True)
                    if he.code in NEXT_MODEL_CODES:
                        break
                    if he.code in ROTATE_KEY_CODES:
                        self._sleep(self.backoff_s)
                except (urllib.error.URLError, TimeoutError, ValueError) as ex:
                    last = f"{tag} transport-error {type(ex).__name__}"
                    self._sleep(self.backoff_s)
        raise GeminiExhaustedError(f"All Gemini keys x models exhausted ({last})")
