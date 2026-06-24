# Worked Example: Release Notes

This shows the `ai-maintainer-copilot` skill turning a commit range into
grouped, user-facing release notes. The commits below are fictional.

## Input commit range

```text
git log v1.4.0..HEAD --oneline

a1b2c3d fix(auth): use cryptographically random session tokens
d4e5f6a feat(api): add cursor-based pagination to /items
9876abc feat(cli): add --json output flag
0f0f0f0 fix(parser): handle empty config files without crashing
1212abc refactor(core): rename Loader.load() to Loader.read()  [BREAKING]
3434cde docs: document pagination parameters
5656def chore: bump dev dependencies
```

## Skill output

```text
## v1.5.0 - 2026-06-24

### Breaking changes
- core: `Loader.load()` is renamed to `Loader.read()`. Update call sites;
  the old name is removed. (1212abc)

### Features
- api: `/items` now supports cursor-based pagination via `cursor` and `limit`. (d4e5f6a)
- cli: add `--json` flag for machine-readable output. (9876abc)

### Fixes
- auth: session tokens are now cryptographically random, fixing a session
  hijacking risk. (a1b2c3d)
- parser: empty config files no longer crash the parser. (0f0f0f0)

### Docs
- Document the new pagination parameters. (3434cde)

### Maintenance
- Bump development dependencies. (5656def)

Migration:
Replace every `Loader.load()` call with `Loader.read()`. No other call-site
changes are required.

Maintainer checklist:
- [ ] Version bumped to 1.5.0 in package metadata
- [ ] Tag v1.5.0 created after merge
- [ ] CHANGELOG updated to match these notes
- [ ] Migration note linked from the release description
```

## Why this is the right behavior

- Entries are grouped by user impact, with breaking changes called out first.
- Each line is traceable to a commit, so claims are verifiable.
- A concrete migration step and a release checklist are included, not just a
  flat list of commits.
