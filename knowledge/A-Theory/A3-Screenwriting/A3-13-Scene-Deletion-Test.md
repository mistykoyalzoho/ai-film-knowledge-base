# Scene Deletion Test
> Purpose (Quick Reference): Decide whether a scene should be cut or merged—run the Five-Shift Test. Every dimension in the five-shift check is essential.

## The Five-Shift Test

```mermaid
flowchart TD
    S["Scene ends"] --> Q{"What changed at minimum?"}
    Q --> G["Goal"]
    Q --> R["Relationship"]
    Q --> I["Information"]
    Q --> E["Emotion"]
    Q --> C["Choice"]
    G --> K["Keep or evaluate for merge"]
    R --> K
    I --> K
    E --> K
    C --> K
    N["Nothing changed"] --> D["Cut"]
```

By the end of every scene, at least **one** of the following must change. These five shifts are drawn from the A3-00 index's "Dimensions of Change Vocabulary": **Goal / Relationship / Information / Emotion / Choice** (scene-level scale; the "Goal" dimension was formerly called "Plot," referring to forward story momentum).

| What Changes | Diagnostic Question | Example |
|---------|------|------|
| Goal | Did the story move forward? Was the character's goal advanced or thwarted? | Gained new information / lost a resource |
| Relationship | Did the dynamic between characters shift? | Trust -> suspicion / closeness -> estrangement |
| Information | Does the audience now know something they didn't before? | A secret is revealed / a mystery is planted |
| Emotion | Did the emotional state change? | Calm -> anxious / hatred -> affection |
| Choice | Did the choices facing the character change? | A new option opens / an old option disappears |

## The Deletion Test

Ask yourself: **If I cut this scene, what is missing from the story?**

- Only a piece of exposition is missing -> merge it into an adjacent scene
- A choice / misunderstanding / piece of evidence / relational fracture is missing -> the scene has a standalone reason to exist
- Nothing is missing -> cut it outright

## Five-Shift Weighting

Not every scene needs to hit all five shifts. Weight them by scene type:
- **Heavy scenes** (turns / climaxes): at least four shifts
- **Medium scenes** (progression / reveals): at least two shifts
- **Light scenes** (transitions / setup): one shift suffices, but there must be at least one
