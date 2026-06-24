# Codex For OSS Application Draft

Finalized answer set for the OpenAI Codex for Open Source form. Each free-text
answer is kept within the form's 500-character limit. Verify every claim before
submitting and replace the organization ID with your own.

## GitHub username

```text
yuxiaoji30-lang
```

## GitHub repository URL

```text
https://github.com/yuxiaoji30-lang/ai-maintainer-copilot-skill
```

## Role

```text
Primary maintainer
```

## Interest area

```text
Codex Security and API credits
```

## OpenAI organization ID

```text
org-XXXXXXXXXXXXXXXXXXXXXXXX
```

## Why your project needs Codex Security

```text
This project is security-critical: it guides AI agents that process untrusted issue and PR content, where prompt injection, secret leakage, and unsafe automated writes are real risks. Codex Security would let me continuously review the skill's scripts and any automation built on it for injection handling, privilege scope, and data-exposure bugs before they reach other maintainers' repos. Security-aware maintenance is the skill's core promise, so its own tooling must meet the same bar.
```

## How API credits will be used

```text
To run and harden the skill's maintainer workflows on real repositories: triaging and summarizing incoming issues, drafting PR review checklists, and preparing release notes—always via dry runs with human approval before any public comment or write. Credits would also fund regression tests of the prompt-injection and privacy guardrails and iteration on the triage, review, and release reference loops, so the skill stays safe and genuinely useful for other maintainers.
```

## Other notes

```text
The repository and my GitHub profile are both public, and the project is MIT-licensed. Rather than one-off scripts, it packages reusable, auditable maintainer infrastructure: an AGENTS.md entry point, prompt-injection-aware triage and review workflows, privacy guardrails, worked examples, and self-contained validators. I plan to dogfood it on my own maintenance work, expand the worked examples and automation patterns, and keep every generated output reviewable and evidence-based.
```
