# B2 - Prompt Engineering Group - Index

> Purpose (Category Index): Internal navigation for B2-Prompt-Engineering. This group governs how prompts are written—from image fields, workflows, terminology, and light-source quick references to advanced Skills, coding/Agent prompt templates, film-aesthetics-to-prompt translation rules, and QC release gates. For video tasks, the current `ai-storyboard-director` Skill must first determine the platform and execution mode; fixed field skeletons must no longer replace generation-architecture decisions.

> [!workbench] Prompt Workbench | Translate Only Established Visual Decisions
> Lock down shot design, lighting/color, and blocking in Layer A before choosing a prompt system. Having all fields populated does not mean a shot is ready to generate; cross-cut continuity, platform constraints, and QC gates must still be passed separately.

## Usage Navigation Guide

- **Choose a prompt system before writing** (English pipeline / Dreamina pipeline / cross-platform / storyboard docs) -> [B2-05 Prompt System Selection Guide](B2-05-Prompt-System-Selection-Guide.md)
- **Field structure foundation** for English prompts -> [B2-01 Roles and Seven-Field Definitions](B2-01-Roles-and-Seven-Field-Definitions.md)
- **Standard workflow** from concept to finished output -> [B2-02 Four-Step Workflow](B2-02-Four-Step-Workflow.md)
- How many shots to split into and which to generate first -> [B2-03 Shot Breakdown and Generation Principles](B2-03-Shot-Breakdown-and-Generation-Principles.md)
- Look up **film prompt terminology** (shot scale / camera movement / lighting / style / depth of field) -> [B2-04 Film Prompt Terminology Quick Reference](B2-04-Film-Prompt-Terminology-Quick-Reference.md); mood/shadow reference for light-source direction -> [B2-06 Light Source Direction Reference Table](B2-06-Light-Source-Direction-Reference-Table.md)
- Top-lighting deep dive -> [B2-07 Top-Lighting Prompt Reference Table](B2-07-Top-Lighting-Prompt-Reference-Table.md) -> [B2-08 Top-Lighting Prompt Fill-in Templates](B2-08-Top-Lighting-Prompt-Fill-in-Templates.md)
- **Cinematic parameters** (master table of camera / lens / color grading / texture tags) -> [B2-09 Cinematic Image Prompt Skill](B2-09-Cinematic-Image-Prompt-Skill.md)
- How to break down frames and write prompts for **action / fight scenes** -> [B2-10 Action Director Prompt Skill](B2-10-Action-Director-Prompt-Skill.md)
- **Coding / tooling** prompts -> [B2-11 General Coding Prompt Template Library](B2-11-General-Coding-Prompt-Template-Library.md), [B2-12 Codex and Claude Code Practical Prompts](B2-12-Codex-and-Claude-Code-Practical-Prompts.md), [B2-13 Agent System Prompt and Skill Development Templates](B2-13-Agent-System-Prompt-and-Skill-Development-Templates.md)
- **Film aesthetics -> AI prompt** translation -> [B2-14 Film Aesthetics AI Translation Rules](B2-14-Film-Aesthetics-AI-Translation-Rules.md) (rules) + [B2-15 Reusable Prompt Expression Library](B2-15-Reusable-Prompt-Expression-Library.md) (ready-to-use templates)
- **Color -> prompt** translation -> [B2-16 AI Film Color Translation](B2-16-AI-Film-Color-Translation.md); **mandatory pre-prompt release gate check** -> [B2-17 Color Prompt Anti-Pattern Cases](B2-17-Color-Prompt-Anti-Pattern-Cases.md)
- Distilling transferable prompt methods from classic films -> [B2-18 Classic Film Breakdown Library](B2-18-Classic-Film-Breakdown-Library.md)
- Retirement notice for the legacy ten-segment and six-module architectures -> [B2-19 Ten-Segment Video Prompt Architecture](B2-19-Ten-Segment-Video-Prompt-Architecture.md)

## Note List (19 Notes)

| New ID | Title | Predecessor | Notes |
|---|---|---|---|
| B2-01 | [B2-01 Roles and Seven-Field Definitions](B2-01-Roles-and-Seven-Field-Definitions.md) | 02-01 | English-pipeline foundation note |
| B2-02 | [B2-02 Four-Step Workflow](B2-02-Four-Step-Workflow.md) | 02-02 | |
| B2-03 | [B2-03 Shot Breakdown and Generation Principles](B2-03-Shot-Breakdown-and-Generation-Principles.md) | 02-04 | Includes 4-12s generation-scope alignment line |
| B2-04 | [B2-04 Film Prompt Terminology Quick Reference](B2-04-Film-Prompt-Terminology-Quick-Reference.md) | 02-05 | Master terminology table (primary) |
| B2-05 | [B2-05 Prompt System Selection Guide](B2-05-Prompt-System-Selection-Guide.md) | 02-08 | Group entry decision note |
| B2-06 | [B2-06 Light Source Direction Reference Table](B2-06-Light-Source-Direction-Reference-Table.md) | 01-01 | Light-source mood/shadow focus (secondary) |
| B2-07 | [B2-07 Top-Lighting Prompt Reference Table](B2-07-Top-Lighting-Prompt-Reference-Table.md) | 01-02 | |
| B2-08 | [B2-08 Top-Lighting Prompt Fill-in Templates](B2-08-Top-Lighting-Prompt-Fill-in-Templates.md) | 01-03 | |
| B2-09 | [B2-09 Cinematic Image Prompt Skill](B2-09-Cinematic-Image-Prompt-Skill.md) | 05-01 | Master cinematic parameter table (single source of truth); disclaimer examples |
| B2-10 | [B2-10 Action Director Prompt Skill](B2-10-Action-Director-Prompt-Skill.md) | 05-02 | Includes model-generation calibration notes |
| B2-11 | [B2-11 General Coding Prompt Template Library](B2-11-General-Coding-Prompt-Template-Library.md) | 07-16 | |
| B2-12 | [B2-12 Codex and Claude Code Practical Prompts](B2-12-Codex-and-Claude-Code-Practical-Prompts.md) | 07-17 | Independent media sources attributed |
| B2-13 | [B2-13 Agent System Prompt and Skill Development Templates](B2-13-Agent-System-Prompt-and-Skill-Development-Templates.md) | 07-18 | Revised to match Anthropic Skills specification |
| B2-14 | [B2-14 Film Aesthetics AI Translation Rules](B2-14-Film-Aesthetics-AI-Translation-Rules.md) | 11-08 | Platform traits pending live API testing |
| B2-15 | [B2-15 Reusable Prompt Expression Library](B2-15-Reusable-Prompt-Expression-Library.md) | 11-09 | |
| B2-16 | [B2-16 AI Film Color Translation](B2-16-AI-Film-Color-Translation.md) | 12-14 | Detailed tables reference A1 *Genre x Scene Color System* |
| B2-17 | [B2-17 Color Prompt Anti-Pattern Cases](B2-17-Color-Prompt-Anti-Pattern-Cases.md) | 12-15 | **Mandatory release gate note** |
| B2-18 | [B2-18 Classic Film Breakdown Library](B2-18-Classic-Film-Breakdown-Library.md) | 11-07 | See A3 *Film Breakdown and Technique Distillation* for methodology |
| B2-19 | [B2-19 Ten-Segment Video Prompt Architecture](B2-19-Ten-Segment-Video-Prompt-Architecture.md) | New | **Retired**; must not be used as a video output contract starting 2026-07-30 |

## Intra-Group Division of Responsibilities
- **Terminology Primary/Secondary**: B2-04 is the master film prompt terminology reference table; B2-06 specializes in the mood, scene, and shadow dimensions of light-source direction.
- **Parameter Master Table**: The Camera/Style fields in B1 storyboarding templates and B3 image templates use B2-09 as their single source of truth rather than maintaining separate sets.
- **Translation Trio**: B2-14 governs rules -> B2-15 provides ready-to-use templates -> B2-17 handles pre-output QC (with B2-16 dedicated to color translation).
- Among the 15 light-source positions, only top lighting currently has drill-down notes (B2-07/08); the remaining positions are pending—logged in the `00-Overview` *Verification and Errata Ledger* for expansion as needed.

## Cross-Group Connections
- Storyboard document format -> **B1-Storyboarding** *Clip and Shot Output Format*
- Platform-specific phrasing for Dreamina / cross-platform tools -> **B3-Platform-Practice** (the canonical platform-native pipeline reference lives there; keep the two pipelines separate)
- Theoretical basis for shot language / color -> **A1-Cinematography**; genre / director style -> **A2-Directing**; script side -> **A3-Screenwriting**
- General text prompting mechanisms (CoT, etc.) -> **C2-AI-Concepts** L3 Prompt Engineering
