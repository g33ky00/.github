# Changelog

## v4.15
- **Fix (gitleaks)**: the `"$CFG"` quoting introduced in v4.14 passed `--config .gitleaks.toml` as a single argument, so gitleaks exited with a usage error (exit 126, reproduced with v8.18.4) in any repository that contains a `.gitleaks.toml`. Arguments now go through a bash array. The binary is verified against a pinned sha256 before it runs.
- **Fix (tools)**: the jobs `actionlint`, `zizmor`, `pinact`, `yamllint`, `shellcheck`, `shfmt`, `prettier`, `cspell`, `commitlint`, `osv-scanner`, `lychee`, `vale` and `hadolint` called tools that are not installed on `ubuntu-latest` (only shellcheck, yamllint and jq are), and `phase2/3/4-checks` were listed in `needs` but absent from the gate table, so their failures were ignored. They are replaced by one job, `static-analysis`, which installs actionlint, zizmor, hadolint, osv-scanner and vale from pinned releases verified by sha256 and runs only the checks that apply to the repository. `phase2/3/4-checks` are removed (`|| true`, `@latest`, unpinned `npm install -g`, tools that need a URL or a schema).
- **Fix (pinning)**: `dtolnay/rust-toolchain` is pinned to a commit. A non-existent `ruby/setup-ruby` commit (404) disappeared with `phase3-checks`. A deterministic offline check now fails any third-party action that is not pinned by a full commit SHA. It is written in Python: the mawk shipped on runners crashes on `{40}` and silently reports "no violation".
- **Fix (concurrency)**: the group is now `ucqcs-<repository>-<pull request number or ref>`. Previously a push or a pull request cancelled every other run of the repository. `cancel-in-progress` applies to pull requests only.
- **Fix (python)**: `ruff format --check` can now fail (`|| true` removed).
- **Tests**: `tests/ci-summary` no longer contains an absolute path, is executed in CI (`gate-selftest`) and is driven by the `JOBS` table of the workflow. It fails when a job is not gated or when `needs` and the table diverge. 52 cases.
- **Self-validation**: `self-validate` runs the reusable workflow on this repository (`ucqcs-selftest`) and its gate fails on any job that is not successful (`!cancelled()` plus a result check). `tool-versions-sync` fails when `tool-versions.env` and `ucqcs.yml` disagree or when a declared sha256 is unused. The zizmor and pinact sha256 values that were declared in `tool-versions.env` were wrong and unused.
- **Repository**: Dependabot configuration moved to `.github/dependabot.yml` (the root file was never read); `.github/zizmor.yml` removed (no finding at medium severity or above remains); `.pinact.yaml` removed; CODEOWNERS covers workflows, `tool-versions.env`, tests and `STANDARD.md`; SECURITY, CONTRIBUTING and the PR template are expanded.
- **Known gaps (planned for v5)**: gosec, go vet, bandit, mypy, pytest and npm tests are still non-blocking in the language jobs; language jobs still use `@latest` installs; pip-audit and mypy run before the project dependencies are installed; `docs-check` requires `docs/INSTALLATION.md` and `docs/USAGE.md` in every repository (policy to confirm); the commit-message check is advisory.

## v4.14.1 — DEFECTIVE, do not use
- Fix: phase2-4 adjustments — npx setup, sqlfluff/rubocop/php-cs-fixer, cosign/stryker.
- Migrate all callers to @v4.14.1. (Not verified: on 2026-12-21 `coresynq_agent` still referenced `@v4.8`.)
- Add pull_request trigger to hcbs and fitness.
- Add ci-unified.yml to repos without workflow.
- Defects: see v4.15 (gitleaks failure with `.gitleaks.toml`, tools not installed, jobs outside the gate).

## v4.14 — DEFECTIVE, do not use
- No entry was written. Same defects as v4.14.1.

## v4.13
- Fix (gate): `ci-summary` now runs with `if: ${{ !cancelled() }}`. Previously the implicit `success()` made it skip whenever any needed job was skipped (any single-language repo, any non-PR event), and a skipped required check is treated as passing by GitHub. A failed, cancelled or unexpectedly skipped job now fails the gate. Ecosystem jobs may only be skipped if `detect` did not find that ecosystem.
- Fix (gate): the step summary is now written before the failing exit. Previously it was never written when checks failed.
- Security (script injection): `ci-summary` no longer interpolates `${{ needs.*.outputs.* }}` or `${{ github.ref_name }}` into the shell script (command execution through `$(...)` in test names, tool output or branch names). All values go through `env:` and are sanitized before display.
- Security (secret leak): gitleaks now runs with `--redact` and never copies the raw report into job outputs or logs. A gitleaks execution error (no report, non-zero exit) now fails the job instead of being reported as clean.
- Job id and display name `CI Summary` are unchanged, so existing required status checks keep working.
- Not in this release (tracked for v5): shared concurrency group across PRs, `|| true` in ruff format, non-blocking gosec/vet/bandit/mypy/pytest, unpinned actions and `@latest` installs, pip-audit/mypy before dependency install.

## v4.12
- Hardening: find precedence, TS condition, blocking lint/PS, pip masking, timeouts, semgrep config, ci-summary.
- Remove leaked secret from .gitleaks.toml.
- Translate STANDARD.md to English.
- Align versions to v4.12.
