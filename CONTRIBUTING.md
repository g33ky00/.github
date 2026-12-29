# Contributing

Changes to the shared workflows affect every repository that calls them. Treat each change as a release.

## Rules

- English only in commits, issues, pull requests and documentation.
- Work on a branch and open a pull request. Never push to `main`.
- Commit messages follow Conventional Commits (`feat`, `fix`, `docs`, `ci`, `chore`, ...). The check is advisory for now.
- Every action is pinned by its full commit SHA, with the release tag in a trailing comment. Never `@latest`, never a branch name.
- Downloaded binaries are pinned in `.github/tool-versions.env` with their sha256 and mirrored in the `env:` block of `ucqcs.yml`. The `tool-versions-sync` job fails when they differ. Use releases that are at least 14 days old.
- Never interpolate `needs.*`, `github.head_ref`, `github.ref_name` or `github.event.*` inside a `run:` script. Pass them through `env:`.
- No `|| true` and no `continue-on-error` in a blocking check.

## Before opening a pull request

- Run actionlint (with shellcheck) and zizmor on the workflows.
- Run `python -m pytest tests/ci-summary` (needs pytest and pyyaml).
- Bump the version in the header of `ucqcs.yml`, in the README and in the changelog.
- For any change to `ucqcs.yml`, attach the link of a real run: the `ucqcs-selftest` job of `self-validate` provides it.

## Releasing

After merge, create an annotated tag `vMAJOR.MINOR[.PATCH]` on the merge commit. Callers pin that tag.
