# Public Edition Structure and Classification Guidelines

## 1. Three Top-Level Sections Only

```text
knowledge/
├── 00-Overview/   Scope, navigation, rules, and errata
├── A-Theory/      Explainable, transferable film principles and creative judgment
└── B-Practice/    Executable storyboarding, prompting, shot, and platform methods
```

The public repository does not create sections for personal projects, private postmortems, AI infrastructure, or inspiration archives.

## 2. How to Separate Theory and Practice

- Content that answers "why", "what is the basis", or "which audience response does this change" goes into `A-Theory`.
- Content that answers "what are the inputs", "what steps to follow", "what is the output", or "how to verify acceptance" goes into `B-Practice`.
- If a single topic includes both principles and workflow, split it into two cross-linked notes rather than piling everything into one oversized file.

## 3. Every Note Must Stand on Its Own

Each note must at minimum let the reader know:

1. What problem this note solves;
2. What inputs or prerequisites are required;
3. What the core judgment or execution method is;
4. What the output or applied result is;
5. Under what conditions it cannot be applied mechanically;
6. Where to find further reading.

Notes may reference other notes in the same repository, but key conclusions must never be hidden in private paths, another unpublished repository, or personal memory.

## 4. Numbering and Naming

- `A1` Cinematography, `A2` Directing, `A3` Screenwriting.
- `B1` Storyboarding, `B2` Prompt Engineering, `B3` Platform Practice.
- `-00` in each group is that group's index.
- New notes increment sequentially within their group; previously published numbers are never reused.
- Filenames should state the actual topic; do not use unsearchable names such as "other", "misc", or "random notes".

## 5. Portable Format

- Write body text in UTF-8 Markdown.
- Prefer relative links; never write local machine absolute paths.
- Do not rely on Obsidian-specific private state; wikilinks may be kept, but public entry points must remain accessible via standard Markdown links.
- Commit images only when their source and redistribution rights are clear; otherwise retain a text description or a public-edition missing-image notice.

## 6. Update Principles

When a theoretical mechanism is revised, state the reason for the change. Time-sensitive information such as platforms, models, pricing, versions, features, and policies must include a verification date and prioritize official sources. When something cannot be confirmed, mark it as "Pending verification" rather than filling it in from memory.
