# Seedance Multi-Character Scene Consistency Guide
> Purpose (for multi-character video): Multi-character spatial locking, shot/reverse-shot primary-secondary hierarchy, physical contact avoidance, progressive batch generation, and audio anchors.

---

## 1. Lock Spatial Positions

The biggest hidden risk in multi-character shots is not facial distortion, but losing control over **blocking positions and eyeline directions**.

Specify positions shot by shot and eliminate vague descriptions:

- Incorrect: A man and a woman sit in a cafe talking
- Correct: The man is positioned on the left side of the frame and the woman is on the right side, seated face-to-face; the man is slightly taller, and they hold direct eye contact with each other

**Follow the 180-degree rule of filmmaking**: The character on the left always looks toward the right, and the character on the right always looks toward the left, keeping each character's perspective locked.

## 2. Divide Primary and Secondary Focus

AI models struggle to handle two equally prominent characters with balanced quality at the same time. Assign one core focal character per shot:

- Shot 1: Character A is the visual focus, while Character B is placed at the edge of the frame and blurred (out of focus)
- Shot 2: Shift focus to Character B, while Character A is de-emphasized into the background
- Wide shot: Keep both characters in frame, with the focal character positioned slightly closer to the camera to hold visual dominance

Use shot scale to distinguish primary from secondary subjects: use a close-up / medium close-up for the focal character, and a medium shot / long shot for the secondary character.

**Recommendation**: Rarely use standard two-shots at equal framing; rely primarily on alternating single shots (shot/reverse-shot), and close the sequence with a wide shot.

## 3. Minimize Direct Physical Contact

Actions such as hugging, handshaking, and intimate face-to-face contact easily cause mesh clipping, limb deformation, and fused facial features. Core approach: **Avoid shooting direct physical contact; convey the interaction through camera framing and implication (negative space / restraint).**

| Original Scene | Optimized Solution |
|----------------|--------------------|
| Two people hugging | One person raises an arm and steps forward, stopping the moment before contact; cut to a long shot showing the embrace through silhouette |
| Two people shaking hands | Close-up of two hands slowly approaching without making contact, then cut immediately to the next shot |
| Intimate gaze and kiss | Faces slowly draw closer, then transition out with a soft blur |

## 4. Progressive Batch Generation Method

Generating multiple characters together in a single pass is the most common beginner trap. Taking three characters A, B, and C as an example:

1. Phase 1: Generate shots with only A and B in frame, iterating until both characters' features are completely locked.
2. Phase 2: Create shots with B and C in frame, using the already-established B as the reference anchor to calibrate C.
3. Phase 3: Pair A and C on screen, relying on two mature characters cross-referencing each other to maintain consistency.
4. Phase 4: Finally, generate three-character group shots once all character appearances are locked.

Core principle: Gradually reduce the model's computational load by introducing only one new variable per step.

## 5. Audio Anchors (Audio-Visual Sync)

| Key Point | Method |
|-----------|--------|
| Differentiate vocal timbre | Assign distinct voice profiles to each character; even characters of the same gender should differ in pitch and vocal texture |
| Match stereo soundstage | Pan the character on the left side of the frame toward the left channel, and the character on the right toward the right channel |
| Maintain consistent ambience | Keep ambient sound consistent throughout the same scene to avoid background noise suddenly appearing or dropping out after a cut |
| Add micro-detail SFX | Add subtle breathing, clothing rustle, and fine movement sound effects where appropriate |
