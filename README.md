# .github — Organisation CI Standards

[![UCQCS](https://img.shields.io/badge/UCQCS-v4.15-blue)](https://github.com/g33ky00/.github)

Reusable workflows and CI standards for the `g33ky00` GitHub organisation.

## Reusable workflow: UCQCS (Unified Code Quality Control System)

```yaml
permissions:
  contents: read

jobs:
  ci:
    # Pin the tag; for the strictest setup pin the commit SHA of the tag instead.
    uses: g33ky00/.github/.github/workflows/ucqcs.yml@v4.15
```

The workflow needs no secret: do not add `secrets: inherit`.

### Versioning

Tags follow `vMAJOR.MINOR[.PATCH]`. Current stable: `v4.15` (the tag is created when the release is merged).
`v4.14` and `v4.14.1` are defective and must not be used (see the changelog).

### What a run checks

A single gate job, `CI Summary`, fails when any job fails, is cancelled or is skipped without reason.

- Secrets: gitleaks with redaction, binary verified by sha256.
- Static analysis (applies only to what the repository contains): actionlint with shellcheck, zizmor, full-SHA pinning of every action, yamllint, shellcheck, hadolint, osv-scanner, vale (opt-in with `.vale.ini`). Commit messages are checked against Conventional Commits as advisory.
- Per-language jobs (Go, Node.js, TypeScript, Python, PHP, Rust, PowerShell, Java, Ruby), Semgrep, license and documentation checks.

### Migration from inline ci-unified.yml

Replace the entire `ci-unified.yml` content with the caller snippet above.

## About

Organisation-level reusable workflows, Dependabot templates and CI standards for `g33ky00`.

## Structure

```
.github/
├── workflows/
│   ├── ucqcs.yml          # reusable UCQCS workflow (v4.15)
│   └── self-validate.yml  # validates this repository, including a real run of UCQCS
├── tool-versions.env      # pinned tool versions and sha256 (mirrored in ucqcs.yml)
├── dependabot.yml         # Dependabot for this repository (github-actions, weekly)
├── CODEOWNERS
└── PULL_REQUEST_TEMPLATE.md
tests/
└── ci-summary/            # tests of the gate, executed by self-validate
docs/                      # installation and usage
STANDARD.md                # UCQCS standard of requirement
CHANGELOG.md
SECURITY.md
CONTRIBUTING.md
LICENSE                    # MIT
```

Dependabot configuration is not inherited by other repositories: each repository carries its own file.

## Stack

- GitHub Actions (reusable workflows)
- Pinned security tooling: gitleaks, actionlint, zizmor, hadolint, osv-scanner, vale

## Contributing

Changes to shared workflows affect the whole fleet. Open a PR, keep `self-validate` green and bump the tag.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).
