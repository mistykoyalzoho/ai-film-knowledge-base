# C1 Review and Acceptance Index

> Purpose (Public Navigation): Separate "getting it made" from "genuinely passing acceptance." This section collects review, directed-return, evidence, and public release-gate methods that can be reused independently of any individual, project, or specific tool; it excludes private postmortems, session logs, personal profiles, project logs, or internal runtime state.

## Where to Start

| Current Issue | Entry Point |
|---|---|
| Unsure what status the current output actually holds | [C1-01 Status and Evidence Levels](C1-01-Status-and-Evidence-Levels.md) |
| Scope keeps expanding mid-production or mixing in legacy decisions | [C1-02 Input Freezing and Scope Conservation](C1-02-Input-Freezing-and-Scope-Conservation.md) |
| Only knowing how to "try again" without knowing which step to return to | [C1-03 Failure Localization and Directed Return](C1-03-Failure-Localization-and-Directed-Return.md) |
| Reviewing a script, storyboard, visuals, audio, or final cut | [C1-04 AI Film Five-Gate Acceptance](C1-04-AI-Film-Five-Gate-Acceptance.md) |
| Determining whether a Skill module can be extracted for standalone use | [C1-05 Skill Module Review and Standalone Standards](C1-05-Skill-Module-Review-and-Standalone-Standards.md) |
| Publishing knowledge notes or images publicly on GitHub | [C1-06 Public Knowledge and Image Release Gate](C1-06-Public-Knowledge-and-Image-Release-Gate.md) |

## Shared Workflow

```text
Freeze inputs and permissions
  -> Produce a judgeable output
  -> Select the review gate by deliverable type
  -> Fail: locate the earliest break point and issue a directed return
  -> Pass: record evidence matching the deliverable
  -> Tag the true status
  -> If publishing publicly, clear copyright, privacy, and provenance gates
```

## Three Bottom Lines

1. File existence, structural completeness, or passing automated checks only prove their respective layer; they cannot substitute for content, visual, runtime, or user acceptance.
2. A directed return must point to the earliest invalidated decision and preserve already-confirmed constraints; treating "redo everything" or "regenerate once more" as the default fix is prohibited.
3. Public knowledge retains only reusable methods and public evidence. Personal information, personal projects, private postmortems, raw conversations, internal paths, and images with unclear rights do not become automatically publishable just because they are "valuable."

## Relationship to Layers A and B

- **A-Theory** answers why something works and how to evaluate it.
- **B-Practice** answers how to produce and how to operate.
- **C-Review-and-Acceptance** answers when to return work, how to review it, and what evidence counts as passing.

The three layers can be chained into a complete system, or a single knowledge note can be opened and used on its own.
