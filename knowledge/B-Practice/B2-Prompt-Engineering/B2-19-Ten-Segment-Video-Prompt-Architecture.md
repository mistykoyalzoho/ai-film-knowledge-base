# Ten-Segment Video Prompt Architecture (Deprecated)

> Purpose (Deprecation Notice): Preserves the historical boundaries, failure causes, and replacement entry points of the ten-segment video prompt architecture to prevent legacy rules from creeping back in. Officially deprecated on 2026-07-30; it must NOT be treated as a current output contract, nor should it require 10/10 field completeness, the V3.0 six-module structure, or multiple cuts in a single generation.

## Reasons for Deprecation

Real-world failed generations proved that complete prompt fields do not give a model cross-cut spatial memory. Packing multiple camera setups, character positions, held-prop states, timed dialogue, lighting, and environmental motion into a single long prompt causes the model to retain the broad plot beat while resampling the room, characters, and props across cuts.

In particular, the legacy rule mistakenly assumed that text alone could force the following:

- Multiple hard cuts within a single generation;
- Maintaining characters' world-space positions after a cut;
- Keeping prop states (such as wooden boxes or stones) from resetting across cuts;
- Delivering dialogue naturally at specified timestamp marks;
- Automatically recomputing physically accurate light direction for every camera angle.

## Current Replacement

Video tasks are routed uniformly through the current `ai-storyboard-director` Skill:

- Simple continuous shot: `LONG_TAKE`;
- Multi-angle coverage, shot/reverse-shot, held props, or precise dialogue: `SHOT_PACKAGE`;
- Unknown platform capabilities: `PLATFORM_PENDING`;
- Failed-generation repair: fix only the failing element based on actual rendered frames.

The historical ten items may serve as an internal content reminder when genuinely useful, but they are not mandatory fields, must not dictate user-facing structure, and must not override the target platform's actual input interface.

## Anti-Contamination Statement

If any document still claims that "all video prompts must use the ten-segment / six-module format" or that "a short video can reliably complete multiple cuts within a single prompt," this deprecation notice and the current `ai-storyboard-director` Skill govern; that legacy claim is no longer enforced.
