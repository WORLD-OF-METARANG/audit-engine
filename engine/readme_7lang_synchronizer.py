"""Cyclic 7+N Language README.md Synchronizer wired to i18n-engine."""
import json
from pathlib import Path

FALLBACK_LOCALES = [
    {"code": "en", "nameNative": "English"},
    {"code": "fa", "nameNative": "فارسی"},
    {"code": "ar", "nameNative": "العربية"},
    {"code": "ru", "nameNative": "Русский"},
    {"code": "zh", "nameNative": "简体中文"},
    {"code": "tr", "nameNative": "Türkçe"},
    {"code": "ja", "nameNative": "日本語"},
]


def load_dynamic_locales(org_base: Path) -> list[dict]:
    loc_fp = org_base / "i18n-engine/registry/locales.json"
    if loc_fp.is_file():
        try:
            items = json.loads(loc_fp.read_text(encoding="utf-8")).get("locales", [])
            if items:
                return [x for x in items if x.get("code") == "en"] + [x for x in items if x.get("code") != "en"]
        except Exception:
            pass
    return FALLBACK_LOCALES


def build_audit_header_block(repo_slug: str, audit_version: str, locales: list[dict]) -> str:
    slug_safe = repo_slug.replace(".", "dot-")
    badge_url = f"https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/{slug_safe}.svg"
    links = [
        f"[{loc.get('nameNative') or loc['code']}](https://github.com/WORLD-OF-METARANG/{repo_slug}/blob/main/{'README.md' if loc['code'] == 'en' else 'docs/i18n/README.' + loc['code'] + '.md'})"
        for loc in locales
    ]
    nl = "\n"
    return (
        f'<div itemscope itemtype="https://schema.org/SoftwareSourceCode">{nl}'
        f'  <meta itemprop="name" content="WORLD-OF-METARANG / {repo_slug}" />{nl}'
        f'  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/{repo_slug}" />{nl}'
        f'  <meta itemprop="version" content="{audit_version}" />{nl}{nl}'
        f'![Audit Status]({badge_url}){nl}{nl}'
        f'**Official Languages ({len(locales)}):** {" · ".join(links)}{nl}'
    )
