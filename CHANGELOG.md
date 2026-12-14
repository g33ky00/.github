# Changelog

## v4.14.1
- Fix: phase2-4 adjustments — npx setup, sqlfluff/rubocop/php-cs-fixer, cosign/stryker.
- Migrate all callers to @v4.14.1.
- Add pull_request trigger to hcbs and fitness.
- Add ci-unified.yml to repos without workflow.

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
