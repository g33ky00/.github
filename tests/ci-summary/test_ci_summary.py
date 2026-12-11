import json
import os
import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

REPO = Path("/home/g33ky/projects/g33ky00-github")
UCQCS = REPO / ".github" / "workflows" / "ucqcs.yml"


def extract_report_script():
    data = yaml.safe_load(UCQCS.read_text())
    for job in data["jobs"].values():
        if job.get("name") == "CI Summary":
            for step in job["steps"]:
                if step.get("name") == "Report":
                    return step["run"]
    raise RuntimeError("Report step not found")


SCRIPT = extract_report_script()


def base_needs():
    # Minimal needs object matching script expectations.
    needs = {
        "detect": {"result": "success", "outputs": {"details": "No issues detected"}},
    }
    # Add detect outputs for has_* defaults false
    needs["detect"]["outputs"] = {"details": "No issues detected"}
    for k in ["has_go", "has_node", "has_typescript", "has_python", "has_php",
              "has_rust", "has_powershell", "has_java", "has_ruby"]:
        needs["detect"].setdefault("outputs", {})[k] = "false"
    for j in ["secrets-scan", "readme-check", "license-compliance", "markdown-lint",
              "semgrep-checks"]:
        needs[j] = {"result": "success", "outputs": {"details": "No issues detected"}}
    # eco jobs success but skipped? For mono-lang success scenario override.
    for j in ["go-checks", "node-checks", "typescript-checks", "python-checks",
              "php-checks", "rust-checks", "powershell-checks", "java-checks",
              "ruby-checks"]:
        needs[j] = {"result": "skipped", "outputs": {"details": ""}}
    needs["strix-quick"] = {"result": "skipped", "outputs": {"details": ""}}
    return needs


def run_script(needs, env_extra=None, ref_name="main"):
    env = dict(os.environ)
    env["NEEDS_JSON"] = json.dumps(needs)
    env["REPO"] = "g33ky00/test"
    env["SHA"] = "abc123"
    env["REF_NAME"] = ref_name
    env["EVENT_NAME"] = "push"
    fd, summary_path = tempfile.mkstemp(prefix="gh_summary_")
    os.close(fd)
    env["GITHUB_STEP_SUMMARY"] = summary_path
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run(["bash"], input=SCRIPT, text=True, capture_output=True, env=env)
    summary = Path(summary_path).read_text() if Path(summary_path).exists() else ""
    Path(summary_path).unlink(missing_ok=True)
    return proc, summary


def test_extract_script():
    assert "sanitize()" in SCRIPT
    assert "GITHUB_STEP_SUMMARY" in SCRIPT


def test_success_mono_lang():
    needs = base_needs()
    needs["python-checks"] = {"result": "success", "outputs": {"details": "No issues detected"}}
    needs["detect"]["outputs"]["has_python"] = "true"
    proc, summary = run_script(needs)
    assert proc.returncode == 0, proc.stderr
    assert "ALL CHECKS PASSED" in summary


def test_malicious_detail_injection():
    pwned = Path(tempfile.gettempdir()) / "pwned_detail"
    pwned.unlink(missing_ok=True)
    needs = base_needs()
    payload = f"$(touch {pwned}) `rm -rf /`"
    needs["secrets-scan"]["outputs"]["details"] = payload
    needs["secrets-scan"]["result"] = "failure"
    proc, summary = run_script(needs)
    # exit may be 1 due to failure; summary still written
    assert Path(pwned).exists() is False
    assert payload in summary or "$(touch" in summary


def test_detect_failure_all_skipped():
    needs = base_needs()
    needs["detect"]["result"] = "failure"
    # all eco remain skipped; detect outputs default false
    proc, summary = run_script(needs)
    assert proc.returncode != 0
    assert "GITHUB_STEP_SUMMARY" not in summary  # sanity: content not path
    assert "UCQCS" in summary or "RESULT" in summary


def test_ecosystem_detected_but_skipped():
    needs = base_needs()
    needs["detect"]["outputs"]["has_python"] = "true"
    needs["python-checks"] = {"result": "skipped", "outputs": {"details": ""}}
    proc, summary = run_script(needs)
    assert proc.returncode != 0
    assert "python" in summary.lower() or "Python" in summary


def test_cancelled_job():
    needs = base_needs()
    needs["readme-check"]["result"] = "cancelled"
    proc, summary = run_script(needs)
    assert proc.returncode != 0
    assert summary  # written even on failure


def test_malicious_ref_name():
    needs = base_needs()
    payload = "main; $(touch /tmp/pwned_ref) `id`"
    proc, summary = run_script(needs, ref_name=payload)
    assert proc.returncode == 0
    assert "main;" in proc.stdout


def test_static_lint_no_interpolation():
    data = yaml.safe_load(UCQCS.read_text())

    def collect_runs(obj):
        out = []
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "run" and isinstance(v, str):
                    out.append(v)
                else:
                    out.extend(collect_runs(v))
        elif isinstance(obj, list):
            for item in obj:
                out.extend(collect_runs(item))
        return out

    forbidden = ["${{ needs.", "${{ github.head_ref", "${{ github.ref_name", "${{ github.event."]
    for run in collect_runs(data):
        for f in forbidden:
            assert f not in run, f"forbidden interpolation found: {f}"


def test_summary_written_on_failure():
    needs = base_needs()
    needs["secrets-scan"]["result"] = "failure"
    proc, summary = run_script(needs)
    assert proc.returncode != 0
    assert "RESULT:" in summary or "RESULT :" in summary or "RESULT" in summary
    assert len(summary) > 0
