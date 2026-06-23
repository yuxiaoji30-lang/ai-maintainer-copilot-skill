# Contributing

Contributions are welcome when they make the skill more useful for real
open-source maintainers.

## Good Changes

- Clearer issue triage or PR review workflows
- Better privacy and prompt-injection guardrails
- More accurate Codex for OSS application preparation guidance
- Maintainer automation patterns with dry-run and human-approval steps
- Additional worked examples under `examples/`

## Review Expectations

1. Keep `SKILL.md` focused and concise.
2. Put detailed optional guidance in `references/`.
3. Do not add secrets, private logs, or unverifiable adoption claims.
4. Validate before opening a pull request. The validators are self-contained
   and require only Python 3.10+ (no third-party packages):

   ```bash
   python scripts/validate_skill.py
   python scripts/check_links.py
   ```

## Optional CI

The validators are self-contained, so wiring them into CI is a drop-in step.
Add the following as `.github/workflows/validate.yml` (this requires a token
or login with the `workflow` scope to push):

```yaml
name: validate
on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:
jobs:
  validate-skill:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python scripts/validate_skill.py
      - run: python scripts/check_links.py
```

## Commit and PR style

- Use small, focused commits with clear messages.
- Explain the maintainer problem a change solves, not just what changed.
