"""Regression tests for GOV-STAGE-11 / AUD-05 Grafana k6 Stage Auth Audit Suite."""

from __future__ import annotations

import json
import pathlib
import re
import sys

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from perf_k6.adaptive_scheduler import evaluate_telemetry_circuit_breaker  # noqa: E402

SHA_PIN_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")


def test_stage_auth_thresholds_config_enforces_zero_403_and_5xx():
    cfg_path = REPO_ROOT / "perf_k6" / "configs" / "stage-auth-thresholds.json"
    assert cfg_path.is_file()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert cfg["law_id"] == "GOV-STAGE-11"
    assert cfg["rule_code"] == "AUD-05"
    assert cfg["evidence_marker"] == "METARANG-STAGE-K6-EVIDENCE"
    thresholds = cfg["thresholds"]
    assert thresholds["unexpected_403"] == ["count==0"]
    assert thresholds["unexpected_5xx"] == ["count==0"]
    assert thresholds["redirect_allowlist_ok"] == ["rate==1.0"]
    assert thresholds["cookie_path_root_ok"] == ["rate==1.0"]
    assert thresholds["citizen_id_case_ok"] == ["rate==1.0"]
    assert cfg["circuit_breaker"]["max_cpu_pct"] == 90
    assert cfg["circuit_breaker"]["max_ram_pct"] == 90


def test_k6_auth_script_covers_all_contracts_and_emits_aud05_evidence():
    script_path = REPO_ROOT / "perf_k6" / "scripts" / "auth-sso-redirect-and-session.k6.js"
    assert script_path.is_file()
    raw = script_path.read_bytes()
    assert b"\r\n" not in raw, "LF line endings required"
    text = raw.decode("utf-8")
    assert "../configs/stage-auth-thresholds.json" in text
    assert "unexpected_403" in text
    assert "unexpected_5xx" in text
    assert "redirect_to" in text and "back_url" in text
    assert "hm-2000001" in text and "HM-2000001" in text
    assert "<!-- METARANG-STAGE-K6-EVIDENCE" in text
    assert "thresholds_passed" in text
    assert "handleSummary" in text
    assert "stage_ci_passed: true" not in text, "stage_ci_passed must not be hardcoded true"
    assert "__ENV.STAGE_CI_PASSED" in text
    assert "workflow_run_id" in text
    assert "repository:" in text
    assert "K6_OUTPUT_DIR" in text


def test_stage_k6_workflow_sha_pinned_circuit_breaker_and_append_only():
    wf_path = REPO_ROOT / ".github" / "workflows" / "stage-k6-auth-audit.yml"
    assert wf_path.is_file()
    raw = wf_path.read_bytes()
    assert b"\r\n" not in raw, "CRLF forbidden in workflow YAML"
    text = raw.decode("utf-8")
    doc = yaml.safe_load(text)
    triggers = doc.get("on") or doc.get(True) or {}
    assert "workflow_dispatch" in triggers
    assert "workflow_call" in triggers
    assert "concurrency" in doc
    assert "secrets: inherit" not in text
    assert "updateComment" not in text, "Zero PATCH edits allowed per GOV-PR-TIMELINE-02"
    assert "evaluate_telemetry_circuit_breaker" in text
    assert "perf_k6/scripts/auth-sso-redirect-and-session.k6.js" in text
    assert "k6-stage-evidence.md" in text
    assert "/check-runs" in text
    assert "STAGE_CI_PASSED" in text
    assert "WORKFLOW_RUN_ID" in text
    assert "WORKFLOW_REPOSITORY" in text
    assert "chmod 0777" in text

    for lineno, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(?:-\s*)?uses\s*:\s*([^\s#]+)", line)
        if m:
            ref = m.group(1).strip("'\"")
            assert SHA_PIN_RE.match(ref), f"stage-k6-auth-audit.yml:{lineno} unpinned action: {ref}"


def test_cyclic_and_7lang_workflows_hardened():
    cyclic_path = REPO_ROOT / ".github" / "workflows" / "cyclic-audit-loop.yml"
    cyclic_text = cyclic_path.read_text(encoding="utf-8")
    cyclic_doc = yaml.safe_load(cyclic_text)
    assert "concurrency" in cyclic_doc
    assert "PyYAML==" in cyclic_text

    sync_path = REPO_ROOT / ".github" / "workflows" / "cloud-gemini-7lang-readme-sync.yml"
    sync_text = sync_path.read_text(encoding="utf-8")
    sync_doc = yaml.safe_load(sync_text)
    assert "concurrency" in sync_doc
    assert "client-id:" in sync_text
    assert "app-id:" not in sync_text
    assert "|| true" not in sync_text
    assert "git diff --cached --quiet" in sync_text


def test_adaptive_scheduler_circuit_breaker_thresholds():
    ok = evaluate_telemetry_circuit_breaker(45.0, 62.5)
    assert ok == {"safe_to_continue": True, "circuit_breaker_tripped": False}

    tripped_cpu = evaluate_telemetry_circuit_breaker(90.0, 50.0)
    assert tripped_cpu == {"safe_to_continue": False, "circuit_breaker_tripped": True}

    tripped_ram = evaluate_telemetry_circuit_breaker(40.0, 91.2)
    assert tripped_ram == {"safe_to_continue": False, "circuit_breaker_tripped": True}
