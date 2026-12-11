# Installation — UCQCS (g33ky00/.github)

## Prérequis
- Dépôt GitHub public `g33ky00/.github` (host reusable workflow).
- Token avec scope `repo` pour modifications metadata.

## Installation du workflow réutilisable
1. Le workflow `ucqcs.yml` est déjà présent dans `.github/workflows/`.
2. Dans chaque dépôt cible, créer `.github/workflows/ci-unified.yml` :

```yaml
jobs:
  ci:
    uses: g33ky00/.github/.github/workflows/ucqcs.yml@v4.13
    secrets: inherit
```

3. Pousser et vérifier le run.

## Mise à jour
- Bumper le tag `v4.13` si modification du workflow.
- Mettre à jour README/STANDARD dans le même commit.

## Vérification
- `gh run list --repo g33ky00/<repo> --limit 5`
- `gh api repos/g33ky00/<repo>/actions/runs/<id>/jobs --jq '.jobs[] | "\(.name): \(.conclusion)"'`
