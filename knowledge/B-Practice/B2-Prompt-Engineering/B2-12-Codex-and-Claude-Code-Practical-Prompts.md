# Codex and Claude Code Practical Prompts
> Purpose (Ready-to-Use Templates): Practical prompt templates for daily use with Codex and Claude Code, covering monthly retrospectives, first-principles analysis, adversarial review, CLAUDE.md configuration, and the four-phase workflow.

---

## 1. Codex Prompt Templates

### Monthly Retrospective Prompt (Copy & Paste)
> Source: Toutiao self-media post, not independently verified - low reliability

```
Look across my threads and projects and come up with five ways to simplify and work more efficiently with Codex. Use sub-agents.
```

### First-Principles Analysis (Copy & Paste)
> Source: Toutiao self-media post, not independently verified - low reliability

```
Analyze the root cause of this issue from first principles instead of applying a superficial patch.
```

### Adversarial Review (Copy & Paste)
```
Perform an adversarial review of the code we just wrote, focusing on edge cases, malformed inputs, concurrency, performance, security risks, and anything that could cause a production incident.
```

### Combined Prompt
```
First, analyze the root cause of this issue from first principles; then run an adversarial review on the proposed solution to uncover hidden risks and identify a more robust implementation.
```

---

## 2. Claude Code Configuration Templates

### CLAUDE.md Configuration Template
> Source: Official Claude Code Best Practices documentation (verified): https://code.claude.com/docs/en/best-practices

```markdown
# Code style
- Use ES modules (import/export) syntax, not CommonJS (require)
- Destructure imports when possible (eg. import { foo } from 'bar')

# Workflow
- Be sure to typecheck when you're done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance
```

Key takeaways: Only include commands Claude cannot infer on its own and code style rules that differ from defaults; use `IMPORTANT` or `YOU MUST` to emphasize critical rules; use `@path/to/file` to import other files.

### Layered Configuration Hierarchy
- User-level: `~/.claude/CLAUDE.md` — personal preferences applied across all projects
- Project-level: `./CLAUDE.md` — core project standards applied to the current repository
- Module-level: `./src/api/CLAUDE.md` — module-specific rules

In `CLAUDE.md`, state "what" and "why," rather than prescribing "how."

### Four-Phase Workflow (Officially Recommended)

Phase 1 - Explore:
```
read /src/auth and understand how we handle sessions and login. also look at how we manage environment variables for secrets.
```

Phase 2 - Plan:
```
I want to add Google OAuth. What files need to change? What's the session flow? Create a plan.
```

Phase 3 - Implement:
```
implement the OAuth flow from your plan. write tests for the callback handler, run the test suite and fix any failures.
```

Phase 4 - Commit:
```
commit with a descriptive message and open a PR
```

Rule of thumb: If you can describe the diff in one sentence, skip planning and implement directly. Always use Plan Mode when changes span 3 or more files.

### Verification-Driven Development Prompt Comparison

| Before (Poor) | After (Good) |
|---|---|
| `implement a function that validates email addresses` | `write a validateEmail function. example test cases: user@example.com is true, invalid is false, user@.com is false. run the tests after implementing` |
| `make the dashboard look better` | `[paste screenshot] implement this design. take a screenshot of the result and compare it to the original. list differences and fix them` |
| `the build is failing` | `the build fails with this error: [paste error]. fix it and verify the build succeeds. address the root cause, don't suppress the error` |
