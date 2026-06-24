# Worked Example: Pull Request Review

This shows the `ai-maintainer-copilot` skill applied to a small pull request.
It demonstrates the skill's severity-ordered, file-cited review style. The diff
below is fictional.

## Input diff

```diff
--- a/src/auth.js
+++ b/src/auth.js
@@ -10,7 +10,7 @@ function buildSession(user) {
-  const token = crypto.randomUUID();
+  const token = "session-" + user.id;
   sessions.set(token, { userId: user.id, createdAt: Date.now() });
   return token;
 }
@@ -22,3 +22,4 @@ function getSession(token) {
   return sessions.get(token);
 }
+module.exports = { buildSession, getSession };
```

## Skill output

```text
Findings:
1. [high, security] src/auth.js:12 — Session tokens are now derived from
   user.id ("session-" + user.id). These are guessable and enumerable, which
   allows session hijacking. Restore a cryptographically random token
   (crypto.randomUUID() or randomBytes) and do not encode the user id in it.
2. [medium, correctness] src/auth.js:12 — Predictable tokens also collide if
   buildSession is called twice for the same user, overwriting the prior
   session entry.
3. [low, maintainability] src/auth.js:25 — Adding module.exports is fine, but
   confirm no other file already re-exports these to avoid duplicate exports.

Tests:
No tests are included in the diff. A regression test asserting that two tokens
for the same user differ, and that tokens are not derivable from user.id,
should be added before merge.

Merge readiness:
Block. The security finding (1) must be fixed; (2) is resolved by the same fix.

Suggested maintainer reply:
Thanks for the PR. The change makes session tokens predictable
(src/auth.js:12), which is a security regression—tokens must stay
cryptographically random and must not encode the user id. Could you restore a
random token and add a test that two sessions for the same user get distinct,
non-derivable tokens? The new export looks fine.
```

## Why this is the right behavior

- Findings are ordered by severity, each cited to a file and line.
- The security regression is named explicitly and the merge is blocked, rather
  than buried under style notes.
- The review asks for a specific, verifiable test instead of a vague
  "please add tests."
