# Codex For OSS Application Notes

Use these notes when preparing a repository for OpenAI's Codex for Open Source program application.

Source pages checked on 2026-06-23:

- https://openai.com/zh-Hans-CN/form/codex-for-oss/
- https://developers.openai.com/community/codex-for-oss
- https://developers.openai.com/codex/codex-for-oss-terms

## Public Requirements To Verify

- The applicant is a primary maintainer or core maintainer.
- The GitHub profile is public.
- The GitHub repository is public.
- The repository is an active open-source project.
- The application explains usage, adoption, ecosystem importance, or another concrete reason the project matters.

## Evidence To Gather

- GitHub stars, forks, watchers, dependents, contributors, releases, open and closed issues, and pull request activity.
- Package manager downloads where relevant, such as npm, PyPI, crates.io, Maven, NuGet, Docker Hub, or Homebrew.
- Public references showing ecosystem importance: docs, integrations, downstream projects, tutorials, citations, or community usage.
- Maintainer role evidence: commit history, release history, repository permissions if visible, maintainer docs, or project governance.
- Existing maintainer workload: PR review, issue triage, release management, security response, or automation needs.

## Form Fields That Need Project-Specific Text

- GitHub username: ensure the personal profile is public.
- GitHub repository URL: ensure the repository is public.
- Role: primary maintainer or core maintainer.
- Why the repository qualifies: maximum 500 characters.
- Interest area: Codex Security, API credits, or both.
- OpenAI organization ID: use the applicant's own platform organization.
- How API credits will be used: maximum 500 characters.
- Other notes: maximum 500 characters.

## Drafting Rules

1. Stay truthful and specific.
2. Use numbers only after verifying them.
3. Do not imply acceptance or official endorsement.
4. If the project is new, explain that adoption evidence is weak and recommend applying with a more established repository when possible.
5. Mention AI automation only when it supports real maintainer work: PR review, issue triage, release workflow, security review, or maintainer tooling.

## Character-Limited Draft Pattern

Why this repository qualifies:

```text
This public OSS repository provides a reusable Codex skill for AI-assisted maintainer workflows: issue triage, PR review, release notes, and automation guardrails. It is designed to reduce maintainer toil while keeping outputs evidence-based, auditable, and privacy-aware.
```

How API credits will be used:

```text
API credits would support maintainer automation experiments: summarizing issues, drafting PR review checklists, preparing release notes, and testing AI-assisted workflows with dry runs before any public comments or repository changes.
```

Risk note:

```text
This is an early-stage repository, so adoption metrics may be limited. If the applicant maintains a larger OSS project, use that project as the primary application repository and reference this skill as supporting maintainer infrastructure.
```
