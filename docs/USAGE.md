# Usage — UCQCS

## Objectif
UCQCS est le contrôleur de norme et sécurité pour tous les dépôts de la flotte `g33ky00`.

## Utilisation
- Chaque dépôt appelle le workflow réutilisable via `ci-unified.yml`.
- Le job `ci-summary` consolide les résultats.
- Les jobs sont bloquants selon leur type (`always`, `eco`, `pr`).

## Conformité README
- Sections requises : `## About`, `## Structure`, `## Stack`, `## Contributing`/`## Contribution`, `## License`.
- Badge shields.io obligatoire.
- Version README alignée avec `package.json`/`go.mod`.

## Documentation obligatoire
- `docs/INSTALLATION.md`
- `docs/USAGE.md`

## Dépannage
- Échec actionlint/shellcheck : corriger le shell dans le workflow.
- VERSIONS_MISMATCH : aligner la version README avec le manifeste.
- Secrets détectés : allowlist ciblée dans `.gitleaks.toml`.
