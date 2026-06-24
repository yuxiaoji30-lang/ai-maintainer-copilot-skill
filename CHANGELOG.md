# Changelog

All notable changes to this project are documented here. The format is based
on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `references/security-review-checklist.md` for security-focused PR/issue review,
  wired into the PR review workflow in `SKILL.md`.
- Worked examples for pull request review and release notes.
- Issue templates, a pull request template, and a security contact link.
- `CODE_OF_CONDUCT.md`.
- Finalized Codex for OSS application answer set in the example draft.

## [0.1.0] - 2026-06-23

### Added

- Initial `ai-maintainer-copilot` skill with operating rules and workflows for
  issue triage, pull request review, release work, maintainer automation, and
  Codex for OSS application support.
- Reference guides: `ai-maintenance-patterns.md` and
  `codex-for-oss-application.md`.
- Worked example showing an end-to-end issue triage pass.
- Codex for OSS application draft template.
- Self-contained validation scripts (`validate_skill.py`, `check_links.py`)
  with no third-party dependencies, plus a drop-in CI workflow documented in
  `CONTRIBUTING.md`.
- `AGENTS.md`, `SECURITY.md`, and contribution guidance.
