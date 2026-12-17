# Clip and Shot Output Format

> Purpose: Defines the editing storyboard format for direct human reading and sign-off. The storyboard retains only the shot decisions that the viewer ultimately sees and no longer displays internal engineering fields. Model generation methods are determined separately by the current `ai-storyboard-director` Skill.

## 1. Core Structure

```text
Clip
→ Non-uniform timeline
→ Multiple shots within the timeline
→ Compile model generation clips by platform and complexity
```

An editing clip may contain multiple shots with different shot scales, durations, camera positions, actions, and audio; this does not mean requiring the video model to automatically execute all cuts in a single generation pass. Editing shots and model generation clips must be handled separately.

## 2. Formal Storyboard Format

```text
# <Clip ID | Title>
Total Duration: <N seconds>
Aspect Ratio: <16:9 / 9:16 / 2.39:1>

| Time | Shot Scale / Camera Position | Camera | Visuals & Action | Dialogue / Sound |
|---|---|---|---|---|
| 0–Xs | <Shot scale, angle, focal length reference> | <Static / push-in / tracking, etc.> | <Actions actually seen by the viewer> | <Original dialogue / sound> |
| X–Ys | ... | ... | ... | ... |
```

Field Descriptions:

- **Time**: The start and end timestamps of the shot within the video clip.
- **Shot Scale / Camera Position**: Shot scale, camera angle, and necessary focal length reference.
- **Camera**: Actual camera movement such as static, push-in, pull-out, truck, tracking, or pan.
- **Visuals & Action**: Actual actions of characters and objects and their outcomes.
- **Dialogue / Sound**: Original dialogue, breathing, action Foley, and ambient sound.

## 3. Time Allocation

Mechanical equal splitting is prohibited.

Duration is determined by the following factors:

- The physical time required to complete the action;
- The time required to deliver dialogue at a natural or specified emotional pacing;
- The time required for the viewer to recognize characters, space, and information;
- The time required for reactions, pauses, and action outcomes.

A 7-second clip can be structured as:

```text
0–1.4s: Long shot or medium-long shot
1.4–4.6s: Medium shot or medium close-up
4.6–7.0s: Close-up or extreme close-up
```

This is merely a multi-shot illustration, not a fixed template. The number of shots and their durations must be determined by the current event.

## 4. Content Excluded from the Formal Storyboard

The following items are removed from the human-readable storyboard:

- How to cut from the previous shot;
- Relationship to the previous shot, transition method, and editing motivation;
- First frame / mid-section / last frame;
- SEG master ledger and dependency chains;
- `exec`;
- `entry.*`, `exit.*`, `anchors.*`;
- Failure points + mitigations;
- Editable entry points;
- The 26 visible self-check items.

Necessary coverage, continuity, and completeness checks are performed internally only and must not clutter the user's reading with long checklists.

## 5. Interface Between Storyboard and Generation

Once the storyboard table is confirmed, hand it off to the current `ai-storyboard-director` Skill:

- Zero hard cuts, low-complexity continuous shot → `LONG_TAKE`;
- Multi-camera, shot-reverse-shot, cross-shot state, held props, or precise dialogue → `SHOT_PACKAGE`;
- Unknown platform or model version → `PLATFORM_PENDING`.

Each actual model invocation package must independently include the character and scene references, spatial layout, props, lighting, generation duration, and start/end states required for that shot; it must not rely on a single long global specification that the model cannot see.
