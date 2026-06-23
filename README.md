# AI Maintainer Copilot Skill

AI Maintainer Copilot is a public Codex skill for open-source maintainers who want practical AI help with issue triage, pull request review, release notes, maintainer automation, and Codex for OSS application preparation.

The skill is intentionally evidence-first. It tells Codex to ground recommendations in repository facts, avoid invented metrics, protect private data, and keep generated maintainer outputs reviewable.

## Why This Exists

Open-source maintainers spend a large amount of time reviewing pull requests, triaging issues, preparing releases, and keeping automation trustworthy. This repository packages a reusable workflow that helps Codex support those jobs without pretending that AI output is authoritative.

The workflow is aligned with the public Codex for Open Source program themes: PR review, issue triage, release workflow support, security-aware maintenance, and API-credit-backed maintainer automation.

## Repository Structure

```text
.agents/skills/ai-maintainer-copilot/
  SKILL.md
  agents/openai.yaml
  references/
    ai-maintenance-patterns.md
    codex-for-oss-application.md
examples/
  codex-for-oss-application-draft.md
```

## Use With Codex

Launch Codex from this repository or copy `.agents/skills/ai-maintainer-copilot` into another repository's `.agents/skills` directory.

Example prompts:

```text
Use $ai-maintainer-copilot to triage the latest open issues.
Use $ai-maintainer-copilot to review this pull request for release readiness.
Use $ai-maintainer-copilot to draft Codex for OSS application text for this repository.
```

## Codex For OSS Readiness

The OpenAI Codex for Open Source form asks for a public GitHub profile, a public repository URL, maintainer role, project importance or usage evidence, and intended API-credit usage. This repository includes an application helper reference and example draft, but acceptance is not guaranteed.

Important caveat: a brand-new repository may have weak adoption evidence. If you maintain a larger OSS project, use that established project as the primary application repository and reference this skill as supporting maintainer infrastructure.

## License

MIT
