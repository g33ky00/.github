## Summary

<!-- What changed and why. Link the issue or the audit finding. -->

## Checklist

- [ ] Version bumped (workflow header, README, CHANGELOG) and tag planned
- [ ] actionlint, zizmor and `python -m pytest tests/ci-summary` pass locally
- [ ] Actions pinned by full commit SHA; new binaries pinned in `.github/tool-versions.env` with their sha256
- [ ] No untrusted context (`needs.*`, `github.event.*`, branch names) interpolated in a `run:` script
- [ ] No secrets in the diff
- [ ] For any change to `ucqcs.yml`: link of a real run (`ucqcs-selftest`)
