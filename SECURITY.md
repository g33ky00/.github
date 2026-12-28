# Security Policy

## Reporting a vulnerability

Report privately through GitHub Security Advisories (the "Report a vulnerability" button in the Security tab of the affected repository). Do not open public issues, pull requests or discussions for vulnerabilities or leaked secrets.

Please include the affected workflow or file, the tag or commit, the steps to reproduce and the impact you observed.

## Scope

This repository publishes reusable workflows that other repositories execute. In scope:

- command or script injection (untrusted values reaching a shell),
- secrets exposed in logs, outputs, artifacts or reports,
- excessive permissions or token exposure,
- supply-chain weaknesses (unpinned actions, unverified downloads),
- gate bypass: a failing check reported as passing.

## Supported versions

Only the latest tagged release receives fixes. The tags `v4.14` and `v4.14.1` are defective and must not be used.

## Handling

Reports are handled on a best-effort basis by the repository owner. A fix ships as a new tag and is described in `CHANGELOG.md`; callers must pin the new tag.
