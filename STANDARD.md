# Requirement Standard — UCQCS v4.13 (Unified Code Quality Control System)

> UCQCS and CI Unified are one and the same: the reusable workflow `g33ky00/.github/.github/workflows/ucqcs.yml` is the UCQCS engine, and the caller in each repo is named `ci-unified.yml`. The two terms are interchangeable.

## Fundamental principles
- **Language**: English is used absolutely everywhere in GitHub writings (README, commits, issues, PRs, workflows, documentation).
- **About**: the "About" block of every project must be duly completed (description, topics, homepage).
- **Licenses**: private repositories → GNU Affero General Public License v3 (AGPL-3.0); public repositories → MIT License.
- **Forks**: repositories of type "fork" are NOT processed by UCQCS (we are not responsible for them). They are excluded from the UCQCS fleet.
- **Terminology**: UCQCS = CI Unified. No confusion tolerated between the two terms.

## Security level (blocking)
- **Secrets scan** (gitleaks): no secret in clear text in code or history
- **SAST** (Semgrep CE on all repos + Strix quick on PR): no critical/high finding
- **Dependencies**: no unpatched critical CVE (Dependabot)
- **Free OSS tools**: gitleaks, Semgrep CE, bandit, gosec, brakeman, phpstan, cargo audit, bundler-audit, pip-audit, npm audit

## Editorial compliance level (blocking)
- README.md with sections: About, Structure, Stack, Contributing, License
- CI shields.io badge
- No IP, server paths, or secrets in the README
- Consistent versions (README = package.json/go.mod/etc.)
- Referenced files exist locally
- LICENSE file present if referenced

## Code quality level (progressive)
- Formatting: gofmt, ruff format, cargo fmt, prettier (blocking)
- Linting: eslint, ruff check, golangci-lint (blocking)
- Type checking: tsc --noEmit, mypy (blocking)
- Dependency vulnerabilities: npm audit, pip-audit, cargo audit (blocking)
- Multi-language SAST: Semgrep CE (30+ languages, free, replaces CodeQL on private repos)

## Test level (progressive)
- Unit tests executed on every PR
- Minimum coverage: 60% (target 80%)

## Implementation schedule
- **Level 1**: immediate GO (secrets, critical CVEs, formatting, build, Semgrep, Strix quick)
- **Level 2**: D+15 (linting, type checking, Strix quick, 60% coverage)
- **Level 3**: D+45 (80% coverage, Strix deep, documentation)
- **Level 4**: D+60 (90% coverage, performance benchmarks)

## Workflows required per repo
- `ci-unified.yml` → UCQCS v4.13+ (reusable from g33ky00/.github)
- `strix-quick.yml` → Strix scan on PR + full report on error
- `strix-deep.yml` → weekly Strix scan (Monday 3am)
- `dependabot.yml` → weekly github-actions updates
- Each caller repo extends dependabot.yml to its own ecosystems (npm, pip, cargo, go) per its stack.

## GitHub free tier limitations (private repos)
- No SARIF upload (GHAS paid) → use $GITHUB_STEP_SUMMARY + ::error:: + artifacts
- No CodeQL (GHAS paid) → Semgrep CE
- No branch protection (Pro paid) → manage manually
- 2,000 min/month, 20 concurrent jobs, 6 h max/job, 10 GB cache/repo

## Documentation obligatoire

Chaque dépôt doit contenir `docs/INSTALLATION.md` et `docs/USAGE.md`. Contrôlé par UCQCS (job `docs-check`, bloquant).

## Langue

Toute la documentation déposée sur GitHub DOIT être rédigée en anglais (README, INSTALLATION.md, USAGE.md, STANDARD.md, workflows, commits, issues, PRs).
