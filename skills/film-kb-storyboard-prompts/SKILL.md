---
name: film-kb-storyboard-prompts
description: >-
  Apply Layer B1 (Storyboarding), Layer B2 (Prompt Engineering), and Layer B3
  (Platform Practice) from the pure-English AI Film Knowledge Base (43 notes)
  to format clip/shot storyboards, write seven-field cinematic and action
  prompts, pass the mandatory color prompt anti-pattern release gate, and adapt
  prompts for Dreamina/Seedance, Kling, Runway, Midjourney/SD, and Image-to-3D.
---

# Storyboard & Prompt Production Workbench (B1 + B2 + B3)

Translate only locked Layer A visual decisions into production storyboards and
generation prompts. Filling every template slot does not guarantee visual
continuity or pass acceptance — always run `B2-17` before emitting color
prompts and hand off finished drafts to `film-kb-five-gate-review` (`C1-04`).

## Step 1: Storyboard Output Formats (`B1`)

- Unified clip-level + shot-level schema (including `Reference Anchor` and `Dialogue Timing`) → [B1-03 Clip and Shot Output Format](../../knowledge/B-Practice/B1-Storyboarding/B1-03-Clip-and-Shot-Output-Format.md)
- General narrative / mood / test storyboards → [B1-01 Storyboard Prompt Templates](../../knowledge/B-Practice/B1-Storyboarding/B1-01-Storyboard-Prompt-Templates.md)
- Commercial / TVC three-act storyboards → [B1-02 E-Commerce Commercial Storyboard Template](../../knowledge/B-Practice/B1-Storyboarding/B1-02-E-Commerce-Commercial-Storyboard-Template.md)
- **Dual duration rule**: Keep **edited cut duration** (final editorial pacing, can be `<4s`) strictly separate from **single-generation duration** (typically `4–12s` for video models).

## Step 2: Prompt System & Cinematic Translation (`B2`)

1. **Select the prompt track first** — [B2-05 Prompt System Selection Guide](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-05-Prompt-System-Selection-Guide.md). Never mix the English seven-field track (`B2`/`B3-01..02`) with platform-native Seedance/Dreamina tracks (`B3-04..16`).
2. **Core structure & workflow** — [B2-01 Roles and Seven-Field Definitions](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-01-Roles-and-Seven-Field-Definitions.md), [B2-02 Four-Step Workflow](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-02-Four-Step-Workflow.md), [B2-03 Shot Breakdown and Generation Principles](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-03-Shot-Breakdown-and-Generation-Principles.md).
3. **Master parameter & terminology references**:
   - Single source of truth for camera / lens / film stock / color grade style tags → [B2-09 Cinematic Image Prompt Skill](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-09-Cinematic-Image-Prompt-Skill.md) (treat gear names as style tags, not historical production claims).
   - Fight/motion keyframe breakdown (one core action per shot, prefer side/3-4 profiles, short durations) → [B2-10 Action Director Prompt Skill](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-10-Action-Director-Prompt-Skill.md).
   - Film prompt lexicon & light direction → [B2-04 Terminology Quick Reference](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-04-Film-Prompt-Terminology-Quick-Reference.md), [B2-06 Light Source Direction](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-06-Light-Source-Direction-Reference-Table.md), [B2-07](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-07-Top-Lighting-Prompt-Reference-Table.md) / [B2-08 Top-Lighting](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-08-Top-Lighting-Prompt-Fill-in-Templates.md).
4. **Aesthetics & color translation + mandatory QC gate**:
   - [B2-14 Film Aesthetics AI Translation Rules](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-14-Film-Aesthetics-AI-Translation-Rules.md) → [B2-15 Reusable Prompt Expression Library](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-15-Reusable-Prompt-Expression-Library.md) → [B2-16 AI Film Color Translation](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-16-AI-Film-Color-Translation.md).
   - **Mandatory pre-release check**: [B2-17 Color Prompt Anti-Pattern Cases](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-17-Color-Prompt-Anti-Pattern-Cases.md).
5. **Retired architecture**: Do NOT use [B2-19 Ten-Segment Video Prompt Architecture](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-19-Ten-Segment-Video-Prompt-Architecture.md) as a video output contract.

## Step 3: Platform Execution Guides (`B3`)

Platform notes reflect dated snapshots; always verify current UI syntax,
durations, and reference limits before executing live jobs.

- **English seven-field image templates**: [B3-01 Portraits](../../knowledge/B-Practice/B3-Platform-Practice/B3-01-Portrait-Prompt-Templates.md) · [B3-02 Scenes & Cityscapes](../../knowledge/B-Practice/B3-Platform-Practice/B3-02-Scene-and-Cityscape-Prompt-Templates.md)
- **Dreamina / Seedance / Seedream**:
  - End-to-end & prompt writing: [B3-04 Production Workflow](../../knowledge/B-Practice/B3-Platform-Practice/B3-04-Dreamina-AIGC-Production-Workflow-Guide.md) · [B3-05 Prompt Handbook](../../knowledge/B-Practice/B3-Platform-Practice/B3-05-Dreamina-Prompt-Writing-Handbook.md) · [B3-06 Photorealistic Style](../../knowledge/B-Practice/B3-Platform-Practice/B3-06-Dreamina-Photorealistic-Style-Prompt-Guide.md) · [B3-12 Image Seven-Part Formula](../../knowledge/B-Practice/B3-Platform-Practice/B3-12-Dreamina-Image-Seven-Part-Formula-and-Weighting.md)
  - Canonical references: [B3-08 Multi-Character Consistency](../../knowledge/B-Practice/B3-Platform-Practice/B3-08-Seedance-Multi-Character-Scene-Consistency-Guide.md) · [B3-09 @ Syntax & Multimodal Reference](../../knowledge/B-Practice/B3-Platform-Practice/B3-09-Seedance-At-Syntax-and-Multimodal-Reference-Guide.md) · [B3-13 Camera & Lighting Glossary](../../knowledge/B-Practice/B3-Platform-Practice/B3-13-Dreamina-Camera-Movement-and-Lighting-Glossary.md) · [B3-16 General Scene Library](../../knowledge/B-Practice/B3-Platform-Practice/B3-16-Dreamina-General-Scene-Template-Library.md)
  - QA & pipeline SOPs: [B3-11 Top-Ten Failure Checklist](../../knowledge/B-Practice/B3-Platform-Practice/B3-11-Dreamina-Prompt-Top-Ten-Failure-Checklist.md) · [B3-14 AI Short Drama SOP](../../knowledge/B-Practice/B3-Platform-Practice/B3-14-AI-Short-Drama-Industrial-SOP-Checklist.md) · [B3-15 Character Asset Library](../../knowledge/B-Practice/B3-Platform-Practice/B3-15-Character-Asset-Library-and-Consistency-Workflow.md)
- **Cross-platform**: [B3-17 Kling](../../knowledge/B-Practice/B3-Platform-Practice/B3-17-Kling-Practical-Prompt-Templates.md) · [B3-18 Runway](../../knowledge/B-Practice/B3-Platform-Practice/B3-18-Runway-Practical-Prompt-Templates.md) · [B3-19 Midjourney & SD](../../knowledge/B-Practice/B3-Platform-Practice/B3-19-Midjourney-and-Stable-Diffusion-Prompt-Templates.md) · [B3-20 Image-to-3D](../../knowledge/B-Practice/B3-Platform-Practice/B3-20-Image-to-3D-Practical-Guide.md)
