# Prompt System Selection Guide

> Purpose (Decision Note): Choose the right entry point among still-image prompts, continuous video, per-shot invocation packages, and platform-pending plans. Updated 2026-07-30; video no longer follows a fixed "10-part / 6-module" template and is routed first by the current `ai-storyboard-director` Skill based on platform and execution mode.

## Decision Table

| What I Am Doing | Current Entry Point |
|---|---|
| Image prompts (standard structured workflow) | B2-01 Seven-Field framework, adapted to the target image model |
| Dreamina / Seedream image generation | Platform-specific image rules in B3 |
| Video storyboard design | Human-readable five-column table in `ai-storyboard-director` |
| Single-shot video production | `LONG_TAKE` gate in `ai-storyboard-director` |
| Multi-camera, reverse-shot, prop-handling, or exact-dialogue video | `SHOT_PACKAGE` gate in `ai-storyboard-director` |
| Video with unknown platform or model version | `PLATFORM_PENDING` gate in `ai-storyboard-director` |
| Repairing existing failed clips | Inspect actual rendered frames first, then fix only the failing stage |

## Video Rule Precedence

`Explicit current user requirements > User-confirmed edited shots and story > Verified hard constraints of the target platform > Current ai-storyboard-director Skill > Other knowledge notes`

Other notes only supply terminology, lighting, color, and verified platform capabilities; they must not override the video execution mode or force user-visible formats.

## Three Decision Principles

1. **Separate image and video workflows**: Still-image prompt fields cannot be reused directly as a video production contract.
2. **Platform first, format second**: Confirm the platform, version, asset slots, start/end frames, audio, and duration limits before compiling each model invocation package.
3. **Generation architecture comes first**: Multiple cuts, cross-shot state continuity, and exact dialogue must no longer be stuffed into one long prompt; leave cuts to editing and state continuity to start/end frames and per-shot invocation packages.

## Deprecated Practices

As of 2026-07-30, B2-19's 10-part 10/10 info checklist, the V3.0 six-module template, and automatic multi-cut sequences inside a single short clip are no longer mandatory standards. Their flaw was not missing fields, but mistaking cross-cut memory that models cannot execute reliably for something text alone could guarantee.

After writing video prompts, the check is no longer "are all fields filled in?", but rather:

- Has the target platform been confirmed?
- Was the right generation mode selected?
- Is each model invocation independently executable?
- Does dialogue fit realistic speaking pace and audio waveform timing?
- Does the rendered video pass acceptance checks for character, space, props, lighting, and environment?
