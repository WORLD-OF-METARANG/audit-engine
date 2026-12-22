#!/usr/bin/env python3
"""
WORLD-OF-METARANG / audit-engine (`REPO-040`)
Quota-Resilient Staged Repository Source-Code Forensic & 7-Language Documentation Worker.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

AUDIT_ROOT = Path(__file__).resolve().parents[1]
SAFE_SLUG_RE = re.compile(r"^[a-zA-Z0-9._-]+$")
GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"

MODEL_CASCADE = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
]

AUDIT_VERSION_R3 = "AUDIT-v2026.12.19-R3"
HEADER_START = "<!-- METARANG-7LANG-HEADER-START -->"
HEADER_END = "<!-- METARANG-7LANG-HEADER-END -->"

SKIP_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "out",
    "cache", "artifacts", "vendor", "__pycache__", "Library", "Temp", "Logs",
}
CODE_EXTS = {
    ".ts", ".tsx", ".js", ".mjs", ".py", ".go", ".sol", ".php", ".cs",
    ".proto", ".yaml", ".yml", ".toml", ".json", ".sh",
}

FUNC_PATTERNS = [
    re.compile(r"^\s*export\s+(?:async\s+)?function\s+([A-Za-z0-9_$]+)", re.MULTILINE),
    re.compile(r"^\s*export\s+(?:const|class|interface|type|enum)\s+([A-Za-z0-9_$]+)", re.MULTILINE),
    re.compile(r"^\s*(?:async\s+)?def\s+([A-Za-z0-9_]+)\s*\(", re.MULTILINE),
    re.compile(r"^\s*class\s+([A-Za-z0-9_]+)", re.MULTILINE),
    re.compile(r"^\s*func\s+(?:\([^)]+\)\s*)?([A-Z][A-Za-z0-9_]*)\s*\(", re.MULTILINE),
    re.compile(r"^\s*type\s+([A-Z][A-Za-z0-9_]*)\s+(?:struct|interface)", re.MULTILINE),
    re.compile(r"^\s*(?:contract|library|interface)\s+([A-Za-z0-9_]+)", re.MULTILINE),
    re.compile(r"^\s*function\s+([A-Za-z0-9_]+)\s*\([^)]*\)\s*(?:external|public)", re.MULTILINE),
    re.compile(r"^\s*rpc\s+([A-Za-z0-9_]+)\s*\(", re.MULTILINE),
]

IMPORT_PATTERNS = [
    re.compile(r"""from\s+["']([^"']+)["']"""),
    re.compile(r"""require\(\s*["']([^"']+)["']\s*\)"""),
]

LOCALES_7 = [
    ("en", "en-US", "English", "English", "ltr"),
    ("fa", "fa-IR", "Persian", "فارسی", "rtl"),
    ("ar", "ar-SA", "Arabic", "العربية", "rtl"),
    ("ru", "ru-RU", "Russian", "Русский", "ltr"),
    ("zh", "zh-CN", "Simplified Chinese", "简体中文", "ltr"),
    ("tr", "tr-TR", "Turkish", "Türkçe", "ltr"),
    ("ja", "ja-JP", "Japanese", "日本語", "ltr"),
]


def get_work_dirs() -> tuple[Path, Path]:
    tmp_root = Path(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir())
    work_base = Path(os.environ.get("METARANG_WORK_BASE") or (tmp_root / "metarang-work"))
    bundle_out = Path(os.environ.get("METARANG_BUNDLE_OUT") or (tmp_root / "metarang-forensic-stage"))
    return work_base, bundle_out


def sanitize_md(raw: str) -> str:
    txt = (raw or "").strip()
    out_lines = []
    started = False
    for ln in txt.splitlines():
        s = ln.strip()
        if not started:
            if not s or s.startswith(("Loaded cached", "Update successful", "Authenticated with", "Connecting to MCP", "YOLO mode", "Approval mode", "ℹ")):
                continue
            started = True
        out_lines.append(ln)
    txt = "\n".join(out_lines).strip()
    for fence in ("```markdown", "```md", "```"):
        if txt.startswith(fence):
            txt = txt[len(fence):].strip()
            break
    if txt.endswith("```"):
        txt = txt[:-3].strip()
    return txt.strip()


def query_local_mcp_context(slug: str, work_base: Path) -> str:
    mcp_script = AUDIT_ROOT / "mcp" / "polyrepo-stdio-server.mjs"
    if not mcp_script.is_file():
        return ""
    rpc_lines = "\n".join([
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
        json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "get_repo_evidence_pack", "arguments": {"repo_slug": slug}}}),
        json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_i18n_glossary", "arguments": {}}}),
    ]) + "\n"
    env_mcp = {**os.environ, "METARANG_ORG_BASE": str(work_base.resolve())}
    res = subprocess.run(
        ["node", str(mcp_script)],
        input=rpc_lines,
        env=env_mcp,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
        check=False,
    )
    chunks = []
    for ln in (res.stdout or "").splitlines():
        try:
            obj = json.loads(ln)
            if obj.get("id") in (2, 3):
                for c in (obj.get("result") or {}).get("content", []):
                    if c.get("text"):
                        chunks.append(c["text"][:6000])
        except Exception:
            pass
    return "\n".join(chunks)


def harvest_deep_source_forensics(rdir: Path, slug: str) -> dict:
    files_inventory = []
    total_loc = 0
    total_test_files = 0
    exported_symbols = []
    module_imports = set()
    code_excerpts = []
    excerpt_budget = 24000

    candidate_files = []
    for root, dirs, files in os.walk(rdir):
        dirs[:] = sorted([d for d in dirs if d not in SKIP_DIRS])
        for fn in sorted(files):
            fp = Path(root) / fn
            rel = fp.relative_to(rdir).as_posix()
            ext = fp.suffix.lower()
            if fn.startswith(".env") and not fn.endswith((".example", ".sample")):
                continue
            if ext in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".glb", ".ktx2", ".woff2", ".ico", ".lock"} or fn == "package-lock.json":
                continue
            try:
                sz = fp.stat().st_size
            except Exception:
                continue
            if sz > 350_000:
                continue
            is_test = ("test" in rel.lower() or "spec" in rel.lower())
            if is_test:
                total_test_files += 1
            prio = 50
            if rel in {"package.json", "go.mod", "go.work", "composer.json", "foundry.toml", "wrangler.toml", "metarang.dna.json"}:
                prio = 10
            elif any(rel.startswith(p) for p in ("src/", "engine/", "worker/src/", "contracts/", "mcp/", "cmd/", "internal/", "app/", "Packages/")):
                prio = 20 if not is_test else 40
            elif ext in {".proto", ".sol", ".ts", ".tsx", ".go", ".py", ".js", ".mjs", ".cs"}:
                prio = 30 if not is_test else 45
            candidate_files.append((prio, rel, fp, ext, sz, is_test))

    candidate_files.sort(key=lambda x: (x[0], x[1]))

    for prio, rel, fp, ext, sz, is_test in candidate_files:
        if ext not in CODE_EXTS and rel not in {"Dockerfile", "Makefile"}:
            continue
        txt = fp.read_text(encoding="utf-8", errors="replace")
        loc = len(txt.splitlines())
        total_loc += loc
        file_syms = []
        for pat in FUNC_PATTERNS:
            for m in pat.finditer(txt):
                sym = m.group(1)
                if sym not in file_syms and len(file_syms) < 25:
                    file_syms.append(sym)
                if f"{rel}:{sym}" not in exported_symbols and len(exported_symbols) < 120:
                    exported_symbols.append(f"{rel}:{sym}")
        for ipat in IMPORT_PATTERNS:
            for im in ipat.finditer(txt):
                imp = im.group(1)
                if not imp.startswith(".") and len(module_imports) < 60:
                    module_imports.add(imp)

        files_inventory.append({
            "path": rel,
            "loc": loc,
            "bytes": sz,
            "is_test": is_test,
            "symbols": file_syms[:12],
        })

        if excerpt_budget > 0 and prio <= 35 and loc > 0:
            snippet = txt[: min(3200, excerpt_budget)]
            code_excerpts.append(f"--- FILE: {rel} ({loc} LOC) ---\n{snippet}")
            excerpt_budget -= len(snippet)

    return {
        "repo_slug": slug,
        "analyzed_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_source_files_scanned": len(files_inventory),
        "total_lines_of_code": total_loc,
        "total_test_files": total_test_files,
        "exported_symbols": exported_symbols,
        "external_module_imports": sorted(module_imports),
        "files_inventory": files_inventory[:80],
        "prioritized_source_excerpts": "\n\n".join(code_excerpts),
    }


def build_header(slug: str, stack: str, root_rel: str, bcp47: str) -> str:
    links = []
    for code, _bcp, _en, native, _dir in LOCALES_7:
        href = root_rel if code == "en" else f"docs/i18n/README.{code}.md"
        links.append(f"[{native}](https://github.com/WORLD-OF-METARANG/{slug}/blob/main/{href})")
    v_b = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg"
    s_b = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg"
    f_b = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg"
    return (
        f"{HEADER_START}\n"
        f'<div itemscope itemtype="https://schema.org/SoftwareSourceCode">\n'
        f'  <meta itemprop="name" content="WORLD-OF-METARANG / {slug}" />\n'
        f'  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/{slug}" />\n'
        f'  <meta itemprop="programmingLanguage" content="{stack}" />\n'
        f'  <meta itemprop="version" content="{AUDIT_VERSION_R3}" />\n'
        f'  <meta itemprop="inLanguage" content="{bcp47}" />\n'
        f"</div>\n\n"
        f"![Audit Version]({v_b}) ![Org Repo Readiness]({s_b}) ![8 Operational Flows]({f_b})\n\n"
        f"**Official Languages (7/7):** {' · '.join(links)}\n"
        f"{HEADER_END}"
    )


def _load_vault_repos() -> dict[str, str]:
    fp = AUDIT_ROOT / "schema" / "auditor-profiles.json"
    raw = json.loads(fp.read_text(encoding="utf-8")) if fp.is_file() else {}
    return {str(k): str(v) for k, v in (raw.get("vault_repos") or {}).items()}


VAULT_REPOS = _load_vault_repos()


def setup_workspace_mcp(work_base: Path):
    work_base.mkdir(parents=True, exist_ok=True)
    ae_link = work_base / VAULT_REPOS["audit"]
    if not ae_link.exists():
        shutil.copytree(AUDIT_ROOT / "catalog", ae_link / "catalog", dirs_exist_ok=True)
    mcp_cfg = {
        "security": {"folderTrust": {"enabled": False}},
        "mcpServers": {
            "metarang-polyrepo-mcp": {
                "command": "node",
                "args": [str((AUDIT_ROOT / "mcp" / "polyrepo-stdio-server.mjs").resolve())],
                "env": {"METARANG_ORG_BASE": str(work_base.resolve())},
                "timeout": 30000,
                "trust": True,
            }
        },
    }
    trusted_map = {
        str(work_base.resolve()): "TRUST_FOLDER",
        str(AUDIT_ROOT.resolve()): "TRUST_FOLDER",
    }
    for gdir in [work_base / ".gemini", Path.home() / ".gemini"]:
        gdir.mkdir(parents=True, exist_ok=True)
        (gdir / "settings.json").write_text(json.dumps(mcp_cfg, indent=2) + "\n", encoding="utf-8")
        (gdir / "trustedFolders.json").write_text(json.dumps(trusted_map, indent=2) + "\n", encoding="utf-8")


def detect_cli_flags() -> tuple[bool, bool, list[str]]:
    h = subprocess.run(["gemini", "--help"], capture_output=True, encoding="utf-8", errors="replace", check=False)
    htxt = (h.stdout or "") + (h.stderr or "")
    preferred = os.environ.get("PREFERRED_GEMINI_MODEL", "").strip()
    models = []
    if preferred:
        models.append(preferred)
    for m in MODEL_CASCADE:
        if m not in models:
            models.append(m)
    return ("-m" in htxt or "--model" in htxt), ("--skip-trust" in htxt), models


def call_gemini_rest_fallback(prompt_text: str, models: list[str]) -> str:
    api_key = (os.environ.get("GEMINI_FORENSIC_API_KEY") or os.environ.get("GEMINI_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is empty in cloud runner environment")
    sys_inst = "Output ONLY the requested clean GitHub-Flavored Markdown document with zero conversational preamble or closing remarks."
    last_detail = ""
    for model_name in models:
        url = f"{GEMINI_API_BASE}/{model_name}:generateContent"
        payload = json.dumps({
            "systemInstruction": {"parts": [{"text": sys_inst}]},
            "contents": [{"role": "user", "parts": [{"text": prompt_text}]}],
            "generationConfig": {"temperature": 0.2, "maxOutputTokens": 8192},
        }).encode("utf-8")
        for attempt in range(1, 4):
            req = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=240) as resp:
                    body = json.loads(resp.read().decode("utf-8", errors="replace"))
                parts = (((body.get("candidates") or [{}])[0].get("content") or {}).get("parts")) or []
                text = "\n".join(p.get("text", "") for p in parts if p.get("text"))
                cleaned = sanitize_md(text)
                if len(cleaned) >= 350:
                    print(f"    [REST-FALLBACK OK] model={model_name} ({len(cleaned):,} chars)", flush=True)
                    time.sleep(5)
                    return cleaned
                last_detail = f"model={model_name} short_response={len(cleaned)}"
            except urllib.error.HTTPError as he:
                err_body = he.read().decode("utf-8", errors="replace")[:500]
                last_detail = f"model={model_name} HTTP {he.code}: {err_body}"
                print(f"    [REST-FALLBACK {model_name} attempt {attempt}/3] HTTP {he.code}", flush=True)
                if he.code == 429:
                    m_wait = re.search(r'"retryDelay"\s*:\s*"(\d+)s"', err_body)
                    wait_s = min(45, int(m_wait.group(1)) + 2) if m_wait else (attempt * 12)
                    if attempt < 2:
                        time.sleep(wait_s)
                        continue
                    break
                if he.code in (400, 404):
                    break
                time.sleep(attempt * 5)
            except Exception as ex:
                last_detail = f"model={model_name} err={ex}"
                time.sleep(attempt * 5)
    raise RuntimeError(f"All Gemini CLI & REST models exhausted quota: {last_detail}")


def invoke_gemini(prompt_text: str, supports_model_flag: bool, use_skip_trust: bool, models: list[str], work_base: Path) -> str:
    instruction = "Output ONLY the requested clean GitHub-Flavored Markdown document with zero conversational intro or outro."
    cli_env = {k: v for k, v in os.environ.items() if k != "GOOGLE_API_KEY"}
    if os.environ.get("GEMINI_FORENSIC_API_KEY"):
        cli_env["GEMINI_API_KEY"] = os.environ["GEMINI_FORENSIC_API_KEY"]
    cli_env["GEMINI_CLI_TRUST_WORKSPACE"] = "true"

    for model_name in models[:2]:
        cmd = ["gemini"]
        if use_skip_trust:
            cmd.append("--skip-trust")
        if supports_model_flag:
            cmd.extend(["-m", model_name])
        cmd.extend(["-p", instruction])

        res = subprocess.run(
            cmd,
            cwd=str(work_base),
            env=cli_env,
            input=prompt_text,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=300,
            check=False,
        )
        cleaned = sanitize_md(res.stdout)
        if res.returncode == 0 and len(cleaned) >= 350:
            print(f"    [GEMINI-CLI OK] model={model_name} ({len(cleaned):,} chars)", flush=True)
            time.sleep(5)
            return cleaned
        stderr_short = (res.stderr or "")[:320]
        last_line = stderr_short.splitlines()[-1] if stderr_short else "empty"
        print(f"    [GEMINI-CLI {model_name}] exit={res.returncode} -> switching model/transport ({last_line})", flush=True)
        if "TerminalQuotaError" in (res.stderr or "") or "429" in (res.stderr or ""):
            time.sleep(3)
            continue

    return call_gemini_rest_fallback(prompt_text, models)


def process_one_repo_forensic_and_7lang(slug: str, catalog: dict, supports_model_flag: bool, use_skip_trust: bool, models: list[str], stage_id: str, work_base: Path, bundle_out: Path):
    if not SAFE_SLUG_RE.match(slug) or slug not in catalog.get("repositories", {}):
        raise ValueError(f"Invalid or unregistered repository slug: {slug}")
    pack = catalog["repositories"][slug]
    tx = pack["taxonomy"]
    sci_branch = tx["science_branch"]

    token = os.environ.get("CROSS_REPO_TOKEN", "").strip()
    env_gh = {**os.environ}
    if token:
        env_gh["GH_TOKEN"] = token
        subprocess.run(["gh", "auth", "setup-git"], env=env_gh, capture_output=True, check=False)

    rdir = work_base / slug
    if rdir.exists():
        shutil.rmtree(rdir)
    clone_url = f"https://github.com/WORLD-OF-METARANG/{slug}.git"
    cl = subprocess.run(["git", "clone", "--depth", "1", "--branch", "main", clone_url, str(rdir)], cwd=str(work_base), env=env_gh, capture_output=True, encoding="utf-8", check=False)
    if cl.returncode != 0:
        raise RuntimeError(f"git clone failed for {slug}: {cl.stderr[:400]}")

    is_dot_gh = (slug == VAULT_REPOS.get("org_profile", "") and (rdir / "profile/README.md").is_file())
    root_rel = "profile/README.md" if is_dot_gh else "README.md"
    orig_rm = (rdir / root_rel).read_text(encoding="utf-8", errors="replace")[:7000] if (rdir / root_rel).is_file() else ""

    print(f"\n=== [STAGE `{stage_id}` — DEEP SOURCE FORENSIC & 7-LANG] WORLD-OF-METARANG/{slug} ({pack['repo_id']}) ===", flush=True)
    ast_scan = harvest_deep_source_forensics(rdir, slug)
    mcp_live_dump = query_local_mcp_context(slug, work_base)
    print(f"  [AST + MCP HARVESTED] files={ast_scan['total_source_files_scanned']} | LOC={ast_scan['total_lines_of_code']} | tests={ast_scan['total_test_files']} | symbols={len(ast_scan['exported_symbols'])} | mcp_bytes={len(mcp_live_dump)}", flush=True)

    forensic_prompt = "\n".join([
        "You are the Chief Enterprise Systems Auditor & Principal Architect of WORLD-OF-METARANG (Metaverse Rang).",
        f"Perform an ultra-specialized, code-grounded architectural, security, contract, and algorithmic forensic analysis of `WORLD-OF-METARANG/{slug}` (`{pack['repo_id']}`).",
        "Write a comprehensive BILINGUAL (Part I in English, Part II in Persian / فارسی) Forensic Dossier grounded strictly on the MCP Evidence Pack, AST inventory, and source code excerpts below.",
        "",
        "INCLUDE THESE 6 SPECIALIZED SECTIONS IN BOTH ENGLISH AND PERSIAN:",
        "1. Executive Identity & 4D Governance Taxonomy (Repo ID, Science Branch, Execution Plane, Criticality Tier, LOC, Test Files, Readiness Score)",
        "2. Module-by-Module Source Anatomy & Exported Symbols (exact files, functions/classes/types/contracts, state management, internal data flow)",
        "3. Cross-Repository Contract Mesh & Blast-Radius Topology (Mermaid sequence/flowchart diagram + exact ABIs, Protobufs, OpenAPI routes, OAuth 2.1 / SDK / i18n bindings)",
        "4. Security, Cryptography, Supply-Chain & CI Gate Audit (auth boundaries, secret hygiene, SHA pinning, SAST/dependency posture, potential vulnerabilities or edge cases)",
        "5. Hyperscale Performance (1M+ Concurrent Citizens), Test Coverage Gaps & Technical Debt Assessment",
        "6. Prioritized Engineering Evolution Roadmap (concrete actionable tasks for `WORLD-OF-METARANG/task-hub`)",
        "",
        "POLYREPO MCP SERVER EVIDENCE & GLOSSARY:",
        mcp_live_dump or json.dumps(pack, ensure_ascii=False, indent=2),
        "",
        "AST & FILE INVENTORY SUMMARY:",
        json.dumps({k: v for k, v in ast_scan.items() if k != "prioritized_source_excerpts"}, ensure_ascii=False, indent=2),
        "",
        "REAL SOURCE CODE EXCERPTS:",
        ast_scan["prioritized_source_excerpts"],
    ])
    forensic_dossier_md = invoke_gemini(forensic_prompt, supports_model_flag, use_skip_trust, models, work_base)
    print(f"  [PASS 1/8 FORENSIC DOSSIER GENERATED] {len(forensic_dossier_md):,} chars (EN + FA)", flush=True)

    v_audit = bundle_out / "vaults" / VAULT_REPOS["audit"] / "catalog" / sci_branch / slug
    v_audit.mkdir(parents=True, exist_ok=True)
    (v_audit / "FORENSIC_DOSSIER.md").write_text(forensic_dossier_md + "\n", encoding="utf-8", newline="\n")
    tech_analysis_json = {
        "schema_version": "2.2.0",
        "stage_id": stage_id,
        "audit_version": AUDIT_VERSION_R3,
        "metadata": pack,
        "ast_metrics": {
            "total_source_files_scanned": ast_scan["total_source_files_scanned"],
            "total_lines_of_code": ast_scan["total_lines_of_code"],
            "total_test_files": ast_scan["total_test_files"],
            "exported_symbols_count": len(ast_scan["exported_symbols"]),
            "exported_symbols": ast_scan["exported_symbols"],
            "external_module_imports": ast_scan["external_module_imports"],
        },
        "analyzed_at_utc": ast_scan["analyzed_at_utc"],
    }
    (v_audit / "technical-analysis.json").write_text(json.dumps(tech_analysis_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    v_graph = bundle_out / "vaults" / VAULT_REPOS["graph"] / "snapshots" / "repos"
    v_graph.mkdir(parents=True, exist_ok=True)
    (v_graph / f"{slug}.symbols.json").write_text(
        json.dumps({k: v for k, v in ast_scan.items() if k != "prioritized_source_excerpts"}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n"
    )

    v_topo = bundle_out / "vaults" / VAULT_REPOS["topology"] / "topology" / "agents-guides"
    v_topo.mkdir(parents=True, exist_ok=True)
    agent_guide_md = (
        f"# GEMINI.md — Verified AI Agent Engineering Blueprint for `WORLD-OF-METARANG/{slug}` (`{pack['repo_id']}`)\n\n"
        f"- **Science Branch / Plane / Tier:** `{sci_branch}` · `{tx['execution_plane']}` · `{tx['criticality_tier']}`\n"
        f"- **Source Metrics (`{AUDIT_VERSION_R3}`):** `{ast_scan['total_source_files_scanned']}` source files · `{ast_scan['total_lines_of_code']}` LOC · `{ast_scan['total_test_files']}` test files\n"
        f"- **Key Entrypoints:** `{', '.join(pack['entrypoints']) or 'declarative'}`\n"
        f"- **Exported Symbols Sample:** `{', '.join(ast_scan['exported_symbols'][:25]) or 'declarative'}`\n"
        f"- **Build & Test Scripts:** `{json.dumps(pack['build_and_test_scripts'], ensure_ascii=False)}`\n"
        f"- **Governance Rule:** Issue-First via `WORLD-OF-METARANG/task-hub`, DCO sign-off (`git commit -s`), 40-char Action SHA pinning, and Zero-Override 4-Gate `ci-actions@v2`.\n"
    )
    (v_topo / f"{slug}.GEMINI.md").write_text(agent_guide_md, encoding="utf-8", newline="\n")

    v_specs = bundle_out / "vaults" / VAULT_REPOS["specs"] / "architecture" / "dossiers" / sci_branch
    v_specs.mkdir(parents=True, exist_ok=True)
    (v_specs / f"{slug}-charter.md").write_text(forensic_dossier_md + "\n", encoding="utf-8", newline="\n")

    v_media = bundle_out / "vaults" / VAULT_REPOS["media"] / "geo-dossiers"
    v_media.mkdir(parents=True, exist_ok=True)
    (v_media / f"{slug}.md").write_text(forensic_dossier_md + "\n", encoding="utf-8", newline="\n")

    en_prompt = "\n".join([
        "You are the Principal Enterprise Architect of WORLD-OF-METARANG (Metaverse Rang).",
        f"Using the freshly completed Deep Forensic Dossier and AST Symbol Inventory below plus the existing `{root_rel}` on main, author a definitive, deeply technical English `{root_rel}` for `WORLD-OF-METARANG/{slug}` (`{pack['repo_id']}`).",
        "",
        "STRICT GROUNDING RULES:",
        "1. Document real modules, exported functions/classes/types, scripts, contracts, and environment variable keys verified in the Forensic Dossier and AST Inventory.",
        "2. Preserve domain-specific technical content, dynamic markers, and formulas from the Existing README.",
        "3. Structure into these 8 complete sections in clean GitHub-Flavored Markdown:",
        f"   - `# WORLD-OF-METARANG / {slug} ({pack['repo_id']})` + executive architectural overview",
        f"   - `## 1. Architectural Role & Multi-Dimensional Taxonomy` (table with Repo ID `{pack['repo_id']}`, Science Branch `{sci_branch}`, Execution Plane `{tx['execution_plane']}`, Criticality `{tx['criticality_tier']}`, LOC `{ast_scan['total_lines_of_code']}`, Audit Version `{AUDIT_VERSION_R3}`, Readiness `{tx['audit_readiness_pct']}%`)",
        "   - `## 2. Cross-Repository Architecture & Mermaid Integration Diagram` (valid ```mermaid flowchart LR``` showing real upstream/downstream peers)",
        "   - `## 3. Codebase Anatomy, Modules & Exported Symbols` (tree of actual directories/files + table/list of real exported symbols & modules)",
        "   - `## 4. Exported & Consumed Contracts, APIs, ABIs & SDK Bindings`",
        "   - `## 5. Installation, Local Development, Build & Test Commands` (exact commands from `build_and_test_scripts`)",
        "   - `## 6. Environment Variables & Runtime Configuration` (table of keys from `environment_variable_keys` — no secret values)",
        "   - `## 7. Zero-Override CI/CD Four-Gate Governance (ci-actions@v2) & Open-Source XP Workflow (task-hub)`",
        "",
        "DEEP FORENSIC DOSSIER:",
        forensic_dossier_md[:16000],
        "",
        f"EXISTING `{root_rel}` ON `main`:",
        orig_rm,
    ])
    en_body = invoke_gemini(en_prompt, supports_model_flag, use_skip_trust, models, work_base)
    hdr_en = build_header(slug, tx["primary_stack_detected"], root_rel, "en-US")
    full_en = hdr_en + "\n\n" + en_body + "\n"

    t_out = bundle_out / "target_repos" / slug
    t_out.mkdir(parents=True, exist_ok=True)
    (t_out / root_rel).parent.mkdir(parents=True, exist_ok=True)
    (t_out / root_rel).write_text(full_en, encoding="utf-8", newline="\n")
    if not (rdir / "GEMINI.md").is_file():
        (t_out / "GEMINI.md").write_text(agent_guide_md, encoding="utf-8", newline="\n")
    print(f"  [PASS 2/8 EN README GENERATED] {root_rel} ({len(en_body):,} chars)", flush=True)

    for idx, (code, bcp47, lang_en, lang_native, direction) in enumerate(LOCALES_7[1:], start=3):
        tr_prompt = "\n".join([
            f"Translate the ENTIRE English technical README.md below for `WORLD-OF-METARANG/{slug}` into fluent, publication-grade **{lang_en} ({lang_native}, `{bcp47}`)** with FULL technical depth.",
            "",
            "STRICT RULES:",
            "1. DO NOT summarize, shorten, or omit ANY section, table row, Mermaid diagram, exported symbol description, CLI command block, or directory tree item.",
            "2. Keep code blocks, file paths, symbol names, repository slugs, CLI commands, environment variable names, and Mermaid keywords intact; translate prose, headings, table headers, and explanations accurately.",
            "3. Output ONLY the translated Markdown body.",
            "",
            "SOURCE ENGLISH README BODY:",
            en_body,
        ])
        tr_body = invoke_gemini(tr_prompt, supports_model_flag, use_skip_trust, models, work_base)
        hdr_loc = build_header(slug, tx["primary_stack_detected"], root_rel, bcp47)
        wrapped = f'{hdr_loc}\n\n<div dir="{direction}" lang="{bcp47}">\n\n{tr_body}\n\n</div>\n'
        (t_out / "docs" / "i18n").mkdir(parents=True, exist_ok=True)
        (t_out / "docs" / "i18n" / f"README.{code}.md").write_text(wrapped, encoding="utf-8", newline="\n")
        print(f"  [PASS {idx}/8 {code.upper()} FULL TRANSLATION] docs/i18n/README.{code}.md ({len(tr_body):,} chars)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage-id", default="stage0-pilot")
    ap.add_argument("--repos-csv", default=VAULT_REPOS.get("default_sample_repo", ""))
    args = ap.parse_args()

    catalog = json.loads((AUDIT_ROOT / "catalog" / "index-40-repos.json").read_text(encoding="utf-8"))
    work_base, bundle_out = get_work_dirs()
    setup_workspace_mcp(work_base)
    supports_model_flag, use_skip_trust, models = detect_cli_flags()

    repos = [r.strip() for r in args.repos_csv.split(",") if r.strip()]
    for slug in repos:
        process_one_repo_forensic_and_7lang(slug, catalog, supports_model_flag, use_skip_trust, models, args.stage_id, work_base, bundle_out)


if __name__ == "__main__":
    main()
