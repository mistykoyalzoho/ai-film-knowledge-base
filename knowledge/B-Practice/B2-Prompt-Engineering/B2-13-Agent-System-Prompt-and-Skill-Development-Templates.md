# Agent System Prompt and Skill Development Templates
> Purpose (ready-to-use templates): Practical templates and checklists for writing Agent System Prompts, developing Skills (Anthropic Agent Skills specification), and reverse-engineering prompts.
> ⚠️ Pending Verification (carried over from the 2026-07-05 audit; specification attribution and model table corrected during the 2026-07-09 migration): Coze `{{}}` variable syntax details have not been verified against official documentation and remain pending verification.

---

## 1. General Agent System Prompt Structure (Copy-Paste Ready)

> Source: Toutiao independent creator post, not independently verified - low reliability

```
[Role Definition] You are a [Role Name] in [Domain], specializing in [Core Capabilities].
[Task Description] Based on the following [Input Information], complete [Specific Task].
[Constraints]
- [Mandatory Rule 1]
- [Mandatory Rule 2]
- [Prohibited Actions]
[Output Format]
- [Format Requirements: Markdown / JSON / Table, etc.]
- [Fields included in each output item]
```

Six-element checklist: Role definition, task objective, rules and steps, available tools, constraints, output format.

---

## 2. Skill Development Templates

> Specification Attribution Correction (2026-07-09): The `SKILL.md` specification below—frontmatter metadata, three-level progressive loading, and the `scripts/references/assets` directory structure—originates from the **Anthropic Agent Skills specification** (Coze has no such specification). The previous attribution "per Coze official Skill specification" in the original note was erroneous and has been corrected.

### Core Skill Formula (Copy-Paste Ready)
> Source: CSDN blog post, not independently verified - low reliability (the "Coze official Skill specification" attribution has been debunked; the template has been updated to follow the Anthropic Agent Skills specification)

```
You are a professional skill development engineer. Generate a deployment-ready skill package following the Anthropic Agent Skills specification.

[Skill Name]: XXX
[Core Objective]: One sentence explaining what problem the skill solves
[Applicable Scenarios]: User trigger conditions and target users
[Input Requirements]: User input format, required fields, examples
[Execution Workflow]: Step-by-step execution procedure (must be clear)
[Output Format]: Structured / Markdown / JSON / file type
[Tool Calls]: Required web access / documents / code / plugins, etc.
[Constraints]: Prohibited actions, exception handling, security requirements
[Deliverables]: Generate SKILL.md, scripts, and resource packages conforming to the Agent Skills directory specification
```

### Standard Skill Directory Structure (Anthropic Agent Skills Specification)
```
my-skill/
├── SKILL.md        # Required: metadata + core instructions
├── scripts/        # Optional: executable code (Python, Shell, etc.)
├── references/     # Optional: reference docs, specs, knowledge materials
└── assets/         # Optional: templates, images, resource files
```

Three-level progressive loading mechanism:
- Level 1 (Always loaded): `SKILL.md` `name` + `description` metadata, approx. 100 tokens
- Level 2 (Loaded on trigger): Full body of `SKILL.md`, recommended under 5,000 tokens
- Level 3 (Loaded on demand): Sub-documents, scripts, reference files

### Minimum Viable Complete `SKILL.md` Example (Code Review Skill)
> Source: Toutiao independent creator post, not independently verified - low reliability (example structure aligns with the Anthropic Agent Skills specification)

```markdown
---
name: code-reviewer
description: Perform structured code review on backend code, focusing on
  security risks, logic errors, and maintainability issues. Trigger when
  the user asks to review code, check code quality, or analyze potential bugs.
---

## Review Order
1. Check security issues first
2. Then check logic correctness
3. Finally check maintainability and readability

## Mandatory Checks
### P0: Security Issues
- SQL concatenation
- Hardcoded secrets
- Unauthenticated endpoints

### P1: Logic Issues
- Null pointer risks
- Concurrency safety issues
- Missing boundary conditions

### P2: Quality Issues
- Overly long functions
- Duplicated logic
- Ambiguous naming

## Output Format
Output each issue in the following format:
- Severity level
- Issue description
- Root cause
- Suggested fix
```

### Coze Variable Management Rules (⚠️ Pending Verification: Not verified against official Coze documentation)
- Variables must be wrapped in double curly braces `{{}}`: `{{user_name}}` is valid; `{{ user_name }}` is invalid
- Variable names are case-sensitive
- Empty-value handling: `{{#if data}}Result: {{data}}{{/if}}`
- List joining: `{{db_query_list|list_join:", "}}` generates `"Beijing, Shanghai, Shenzhen"`

### Model Selection Strategy Table (Baseline as of 2026-08-03)

> Currency Note: Models evolve rapidly, so this table no longer permanently binds specific model versions to tasks. See C2-12 for the current model family snapshot; in execution, benchmark against currently available models using identical sample tests.

| Use Case | Recommended Model Tier | Rationale |
|---|---|---|
| Lightweight text such as product selling points | Current mini / Flash / Haiku / domestic lightweight tier | Test accuracy, tone, and latency on 20 real samples first |
| Creative copywriting | Current mid-to-high capability text tier | Blind-evaluate linguistic feel, brand constraints, and repetition rate rather than assuming a winner by brand |
| Video storyboarding | Current high-capability tier supporting long context, structured output, and visual input | Must also verify character, spatial, prop, and shot continuity; do not mistake pretty prose for shootability |
| Complex data analysis | Current high-reasoning tier + verifiable toolchain | Code and calculation results must be backtested; price is only one constraint |

---

## 3. Skill Development Checklist

- [ ] Does it trigger when it is supposed to trigger?
- [ ] Does it avoid false triggers when it is not supposed to trigger?
- [ ] Is the output format stable and consistent?
- [ ] Are boundary conditions handled properly?
- [ ] Do destructive operations require user confirmation?
- [ ] Is the `SKILL.md` body kept under 5,000 tokens?
- [ ] Does `description` include trigger keywords?
- [ ] Are deterministic operations delegated to scripts rather than the model?

---

## 4. Prompt Reverse-Engineering Templates

### Reverse-Deducing Prompts (Copy-Paste Ready)
> Source: Toutiao independent creator post, not independently verified - low reliability

Feed someone else's AI-generated work to an LLM and have it infer the prompt:
1. Obtain someone else's AI-generated work (slides, article, image, etc.)
2. Feed a screenshot or the content of the work to the LLM
3. Ask the LLM to infer the instructions that generated the work
4. Take the reverse-engineered prompt and fine-tune it
5. Regenerate with that prompt and compare results to verify

### Analytical Reverse-Engineering Prompt
> Source: Toutiao independent creator post, not independently verified - low reliability

```
What is [x]? What characteristics define a good [x]?
Now, analyze the following [x] across [Trait 1], [Trait 2], [Trait 3], [Trait 4], and other characteristics,
and provide a Prompt capable of generating this [x].
```

### Meta-Prompting (AI-Generated Prompts)
```
Feed a brief description of the task to an LLM and let it generate a well-structured Prompt for you. Make minor tweaks to what it returns, then use that "AI-written instruction for AI" to generate the content—the results are often surprisingly good.
```

---

## 5. Prompt / Skill / MCP Division of Responsibilities

| Dimension | Prompt | MCP | Skill |
|---|---|---|---|
| Core Role | Express current intent | Connect external systems | Organize workflows and rules |
| Question Solved | "What to do this time" | "How to connect systems" | "How to get things done" |
| Analogy | Assigning a current task to a colleague | Standardized interface protocol | Team's accumulated operating manual |
| Long-Term Asset | No | Yes | Yes |
