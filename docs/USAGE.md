# Usage — UCQCS

## Purpose
UCQCS is the standard and security controller for all repositories in the `g33ky00` fleet.

## Usage
- Each repository calls the reusable workflow via `ci-unified.yml`.
- The `ci-summary` job consolidates results.
- Jobs are blocking according to their type (`always`, `eco`, `pr`).

## README Compliance
- Required sections: `## About`, `## Structure`, `## Stack`, `## Contributing`/`## Contribution`, `## License`.
- shields.io badge mandatory.
- README version aligned with `package.json`/`go.mod`.

## Mandatory documentation
- `docs/INSTALLATION.md`
- `docs/USAGE.md`

## Troubleshooting
- actionlint/shellcheck failure: fix the shell in the workflow.
- VERSIONS_MISMATCH: align README version with the manifest.
- Secrets detected: targeted allowlist in `.gitleaks.toml`.
