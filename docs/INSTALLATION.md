# Installation — UCQCS (g33ky00/.github)

## Prerequisites
- Public GitHub repository `g33ky00/.github` (reusable workflow host).
- Token with `repo` scope for metadata changes.

## Installing the reusable workflow
1. The `ucqcs.yml` workflow already exists under `.github/workflows/`.
2. In each target repository, create `.github/workflows/ci-unified.yml`:

```yaml
jobs:
  ci:
    uses: g33ky00/.github/.github/workflows/ucqcs.yml@v4.13
    secrets: inherit
```

3. Push and verify the run.

## Updating
- Bump the `v4.13` tag when modifying the workflow.
- Update README/STANDARD in the same commit.

## Verification
- `gh run list --repo g33ky00/<repo> --limit 5`
- `gh api repos/g33ky00/<repo>/actions/runs/<id>/jobs --jq '.jobs[] | "\(.name): \(.conclusion)"'`
