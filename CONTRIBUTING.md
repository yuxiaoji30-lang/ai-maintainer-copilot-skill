# Contributing

Contributions are welcome when they make the skill more useful for real open-source maintainers.

## Good Changes

- Clearer issue triage or PR review workflows
- Better privacy and prompt-injection guardrails
- More accurate Codex for OSS application preparation guidance
- Maintainer automation patterns with dry-run and human-approval steps

## Review Expectations

1. Keep `SKILL.md` focused and concise.
2. Put detailed optional guidance in `references/`.
3. Do not add secrets, private logs, or unverifiable adoption claims.
4. Validate the skill before submitting changes:

```bash
python C:\Users\LEGION\.codex\skills\.system\skill-creator\scripts\quick_validate.py .agents\skills\ai-maintainer-copilot
```
