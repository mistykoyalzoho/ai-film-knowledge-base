# Skill Module Review and Standalone Standards

> Purpose (Module Gate): Determine whether an Agent Skill can be understood on GitHub, taken and used standalone, return cleanly on failure, and avoid passing off structural checks as field-proven readiness.

## Eight-Part Public Contract

Every standalone Skill's GitHub documentation must answer at least:

1. **Purpose**: Which visible problem it solves;
2. **Design Philosophy**: Why it operates in this causal sequence;
3. **Inputs**: What must already be known, approved, or supplied by the user;
4. **Workflow**: The steps from input to usable output;
5. **Return Design**: Which layer each type of failure returns to;
6. **Review Gate**: What to inspect item by item before delivery;
7. **Pass Criteria**: What observable evidence is sufficient;
8. **Outputs and Boundaries**: What it delivers, and what it explicitly does not decide.

## Standalone Usability Gate

- [ ] A standard `SKILL.md` exists in the root directory
- [ ] All references, scripts, templates, and assets required for execution reside inside that Skill folder
- [ ] No reliance on the maintainer's local paths, private knowledge bases, or another undeclared repository
- [ ] Optional platform metadata is not a hard runtime dependency
- [ ] All relative links remain resolvable after downloading the folder standalone
- [ ] The GitHub page links directly to `SKILL.md` without requiring installation first to be understood
- [ ] Agents without native Skill support can still read `SKILL.md` and local resources as instructions

## Design and Workflow Gate

- One primary Skill owns the current deliverable; a second Skill takes over only when the output contract differs and handoff is genuinely necessary.
- Task order is governed by causal dependency - never add irrelevant steps merely to follow directory order or to "complete a process."
- Upstream decisions produce explicit handoff artifacts once approved; downstream stages must not silently rewrite them.
- Failures return to the responsible layer rather than re-running the entire chain from scratch.
- Actions requiring human aesthetic judgment, payment, publishing, deletion, or formal repository ingestion must retain a permission gate.

## Review and Acceptance Gate

| Inspection Layer | Pass Standard |
|---|---|
| Structure | Frontmatter, files, dependencies, and links are valid |
| Readability | GitHub docs let a first-time visitor grasp purpose, workflow, returns, and evidence |
| Installability | Supported Agents can discover or ingest the complete folder |
| Usability | Outputs are artifacts the user can directly judge or continue producing from |
| Field Practice | Real-world tasks record triggers, artifacts, revisions, and feedback |
| Acceptance | Explicitly approved by the user; cannot be substituted by the author's self-check |

## Versioning and Status

- **Packaged**: Structurally ready for release.
- **Deployed**: In active use in the current runtime environment, which does not imply long-term stability.
- **Experimental**: Isolated, not installed by default, and not formally approved.
- **Practice-validated**: Backed by accepted evidence from at least three distinct real-world tasks.
- **Retired**: Has an explicit discontinuation reason and must not be automatically restored from historical files.

## How to Return on Failure

| Failure | Return Target |
|---|---|
| Standalone package missing dependencies | Packaging and relative references |
| Loads cleanly but produces generic output | Design philosophy, inputs, or output contract |
| Many checklist items pass, yet result is unusable | Earliest content decision affecting usability |
| One Skill oversteps and rewrites another layer | Handoff contract and responsibility boundaries |
| Automated checks pass, but real tasks fail | Field samples, failure causes, and gate revisions |
| Public docs diverge from runtime instructions | Synchronize both and re-verify |

Passing this knowledge note only certifies the corresponding tier. Structural verification must never be misrepresented as "native compatibility with all Agents" or "consistently producing high-quality results."
