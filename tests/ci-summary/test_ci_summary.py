"""Tests du gate UCQCS (job `ci-summary` de ucqcs.yml).

Aucun chemin en dur, aucune copie du script : tout est extrait de .github/workflows/ucqcs.yml.
La table des jobs est lue dans le script lui-même : ajouter ou retirer un job sans mettre à jour
la table JOBS et `needs` fait échouer ces tests.
"""
import json
import os
import re
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"
DOC = yaml.safe_load((WORKFLOWS / "ucqcs.yml").read_text(encoding="utf-8"))
GATE = DOC["jobs"]["ci-summary"]
SCRIPT = GATE["steps"][0]["run"]

_m = re.search(r"JOBS='(.*?)'\n", SCRIPT, re.S)
assert _m, "table JOBS introuvable dans le script de ci-summary"
TABLE = [tuple(line.strip().split("|")) for line in _m.group(1).splitlines() if line.strip()]
KEYS = [t[0] for t in TABLE]
ALWAYS = [t[0] for t in TABLE if t[2] == "always"]
ECO = [(t[0], t[3]) for t in TABLE if t[2] == "eco"]


def good_needs(detected=None):
    """Contexte `needs` d'une exécution réussie ; `detected` = clé has_* de l'écosystème présent."""
    needs = {k: {"result": "success", "outputs": {}} for k in KEYS}
    outputs = {}
    for key, has in ECO:
        present = has == detected
        outputs[has] = "true" if present else "false"
        if not present:
            needs[key] = {"result": "skipped", "outputs": {}}
    for key, _label, kind, _has in TABLE:
        if kind == "pr":
            needs[key] = {"result": "skipped", "outputs": {}}
    needs["detect"]["outputs"] = outputs
    return needs


def run_gate(needs, tmp_path, ref="main"):
    summary = tmp_path / "step-summary.md"
    summary.write_text("")
    env = {
        **os.environ,
        "NEEDS_JSON": json.dumps(needs),
        "REPO": "owner/repo",
        "SHA": "abc123",
        "REF_NAME": ref,
        "EVENT_NAME": "pull_request",
        "GITHUB_STEP_SUMMARY": str(summary),
    }
    proc = subprocess.run(["bash", "-e", "-c", SCRIPT], env=env, capture_output=True, text=True, check=False)
    return proc, summary.read_text(encoding="utf-8")


# ---------- structure du workflow ----------

def test_gate_runs_even_when_needs_fail_or_skip():
    cond = str(GATE.get("if", ""))
    assert "!cancelled()" in cond or "always()" in cond, "sans cela, un check requis skippé passe au vert"


def test_needs_match_jobs_table():
    assert set(GATE["needs"]) == set(KEYS)


def test_every_job_is_gated():
    ungated = set(DOC["jobs"]) - {"ci-summary"} - set(GATE["needs"])
    assert not ungated, f"jobs hors gate : {sorted(ungated)}"


def test_no_untrusted_context_interpolated_in_run_scripts():
    forbidden = re.compile(r"\$\{\{\s*(needs\.|github\.head_ref|github\.ref_name|github\.event\.)")
    offenders = []
    for wf in WORKFLOWS.glob("*.y*ml"):
        doc = yaml.safe_load(wf.read_text(encoding="utf-8"))
        for job_id, job in (doc.get("jobs") or {}).items():
            for step in job.get("steps", []) or []:
                if "run" in step and forbidden.search(step["run"]):
                    offenders.append(f"{wf.name}:{job_id}")
    assert not offenders, f"interpolation dangereuse dans run: {offenders} (passer par env:)"


def test_all_actions_pinned_by_sha():
    offenders = []
    for wf in WORKFLOWS.glob("*.y*ml"):
        for n, line in enumerate(wf.read_text(encoding="utf-8").splitlines(), 1):
            m = re.match(r"^\s*-?\s*uses:\s*(\S+)", line)
            if m and not m.group(1).startswith(("./", "docker://")) and not re.search(r"@[0-9a-f]{40}$", m.group(1).strip("\"'")):
                offenders.append(f"{wf.name}:{n}")
    assert not offenders, offenders


# ---------- comportement du gate ----------

def test_success_single_ecosystem(tmp_path):
    proc, summary = run_gate(good_needs("has_go"), tmp_path)
    assert proc.returncode == 0, proc.stdout
    assert "ALL CHECKS PASSED" in summary


@pytest.mark.parametrize("bad_result", ["failure", "cancelled", "skipped"])
@pytest.mark.parametrize("key", ALWAYS)
def test_always_job_must_succeed(key, bad_result, tmp_path):
    needs = good_needs()
    needs[key] = {"result": bad_result, "outputs": {}}
    proc, summary = run_gate(needs, tmp_path)
    assert proc.returncode == 1
    assert "FAILED" in summary, "le step summary doit être écrit même en cas d'échec"


@pytest.mark.parametrize("key,has", ECO)
def test_detected_ecosystem_cannot_be_skipped(key, has, tmp_path):
    needs = good_needs(has)
    needs[key] = {"result": "skipped", "outputs": {}}
    proc, _ = run_gate(needs, tmp_path)
    assert proc.returncode == 1


@pytest.mark.parametrize("key,has", ECO)
def test_detected_ecosystem_failure_fails_gate(key, has, tmp_path):
    needs = good_needs(has)
    needs[key] = {"result": "failure", "outputs": {"details": "boom"}}
    proc, _ = run_gate(needs, tmp_path)
    assert proc.returncode == 1


def test_missing_job_result_fails(tmp_path):
    needs = good_needs()
    del needs[ALWAYS[-1]]
    proc, _ = run_gate(needs, tmp_path)
    assert proc.returncode == 1


def test_everything_skipped_after_detect_failure(tmp_path):
    needs = {k: {"result": "skipped", "outputs": {}} for k in KEYS}
    needs["detect"] = {"result": "failure", "outputs": {}}
    proc, _ = run_gate(needs, tmp_path)
    assert proc.returncode == 1


def test_malicious_tool_output_is_not_executed(tmp_path):
    marker = tmp_path / "pwned"
    payload = f"x $(touch {marker}) `touch {marker}` | col\n::error::boom"
    needs = good_needs("has_go")
    needs["go-checks"] = {"result": "failure", "outputs": {"details": payload}}
    proc, summary = run_gate(needs, tmp_path)
    assert proc.returncode == 1
    assert not marker.exists(), "injection de commande exécutée"
    assert not any(line.startswith("::") for line in proc.stdout.splitlines()), "commande de workflow injectée"
    assert "boom" in summary


def test_malicious_branch_name_is_not_executed(tmp_path):
    marker = tmp_path / "pwned-ref"
    proc, _ = run_gate(good_needs("has_go"), tmp_path, ref=f"x$(touch {marker})`touch {marker}`")
    assert proc.returncode == 0
    assert not marker.exists()
