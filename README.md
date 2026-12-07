# .github — Organisation CI Standards

[![UCQCS](https://img.shields.io/badge/UCQCS-v4.12-blue)](https://github.com/g33ky00/.github)

Reusable workflows and CI standards for the `g33ky00` GitHub organisation.

## Reusable workflow: UCQCS (Unified Code Quality Control System)

```yaml
jobs:
  ci:
    uses: g33ky00/.github/.github/workflows/ucqcs.yml@v4.12
    secrets: inherit
```

### Versioning
Tags follow `vMAJOR.MINOR`. Current stable: `v4.12`.

### Migration from inline ci-unified.yml
Replace the entire `ci-unified.yml` content with the caller snippet above.

## About

Organisation-level reusable workflows, Dependabot config and CI standards for `g33ky00`.

## Structure

```
.github/
└── workflows/
    └── ucqcs.yml          # reusable UCQCS workflow (v4.12)
.gitleaks.toml             # Gitleaks config (secrets scan) — repo root
STANDARD.md                # UCQCS standard of requirement — repo root
README.md                  # This file — repo root
LICENSE                    # MIT — repo root
dependabot.yml             # Dependabot config (github-actions, weekly) — repo root
```

## Stack

- GitHub Actions (reusable workflows)

## Contributing

Changes to shared workflows affect the whole fleet. Open a PR and bump the tag.

## License

MIT — see [LICENSE](LICENSE).
