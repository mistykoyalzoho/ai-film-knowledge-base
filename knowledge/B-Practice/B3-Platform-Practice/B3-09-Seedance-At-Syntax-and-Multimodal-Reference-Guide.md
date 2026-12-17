# Seedance @ Syntax and Multimodal Reference Guide
> Purpose (using multimodal features): First/last frame mode, all-in-one reference mode, 7 uses of @ syntax, character consistency workflow, and music beat-sync.
> ✅ Verified (2026-07-05 / 07-09): The @ImageN / @VideoN / @AudioN syntax and the limits "Images <= 9 / Videos <= 3 / Audio <= 3 / Total <= 12, 4-15s" have been verified at the official documentation level; 9 images applies to the full-spec version, while Seedance 2.0 Mini is capped at 6 images. The only item pending live testing is the per-field numerical limits in the live upload UI.

---

## 1. Two Entry Modes

### First/Last Frame Mode (Beginner)
- Input: One first-frame / last-frame image + text prompt
- Typical usage: Constrain a continuous generated clip using the 9:16 first frame of the current edit shot; add a last frame only when the platform supports it and has been tested
- Best for: Single-shot action, shot-by-shot generation, and start/end state control

### All-in-One Reference Mode (Advanced)
- Input: Images (<= 9) + Videos (<= 3) + Audio (<= 3) + Text
- Note: 9 images is the full-spec limit; Seedance 2.0 Mini is capped at 6 images
- Single request total <= 12 files, total asset duration <= 15s, selectable output duration 4-15 seconds
- Unlocks: Exact replication of camera movement/action/atmosphere, video extension, scene completion, and music beat-sync

## 2. Core Usage of @ Syntax

Asset references are specified by **upload type + index**: `@ImageN` (Nth uploaded image), `@VideoN` (Nth uploaded video), and `@AudioN` (Nth uploaded audio clip). This is Dreamina's actual referencing mechanism — not custom character names. The model will not automatically guess how an asset should be used, so you must explicitly assign it with `@`:

| Use Case | Example |
|----------|---------|
| Set first frame | Use @Image1 as the first frame to establish the overall visual style |
| Reference camera movement | Follow the camera movement of @Video1, pushing in from a wide shot to a close-up |
| Specify character | Use the woman in @Image1 as the protagonist (reference the character image by upload index, not by character name) |
| Merge multiple videos | Add a scene transition between @Video1 and @Video2 |
| Extend video | Extend @Video1 by 5 seconds |
| Audio reference | Use @Audio1 as the soundtrack and align with the visual rhythm |
| Negative prompt | No text overlay, no watermark |

## 3. Advanced Multi-Character Consistency Workflow

1. First generation -> Save a screenshot of the most satisfactory shot.
2. Second generation -> Upload that screenshot as an `@` reference image.
3. Upload the screenshot as Image 1 and state explicitly in the prompt: `Use the woman in @Image1 as the protagonist, keeping her outfit and face consistent`.

## 4. Music Beat-Sync Technique

After uploading your music file, add the following to your prompt:

```
At the drum beat at X seconds in @Audio1, sync the protagonist's turning movement
```

The model will automatically align the visual action with the musical beat.

## 5. Shot-by-Shot Continuity Method

Even though the platform supports multiple assets and timing prompts, that does not mean the model can reliably preserve spatial layout and prop states across multiple hard cuts in a single generation.

When a sequence involves reverse shots, character movement, holding props, opening/closing objects, handoffs, or precise dialogue:

1. Create a target-aspect-ratio first frame for each edited shot first;
2. Bind only the character, scene, first-frame, or audio assets actually needed for the current shot;
3. Generate only one continuous shot per call;
4. An approved end frame from the previous shot may serve as the first frame or state reference for the next shot;
5. Handle hard cuts, J-cuts, L-cuts, and exact timecode in post-production.

Putting multiple shots into a single prompt may only be used for rapid exploration where the user explicitly accepts random drift; it must never be used as a formal production approach requiring spatial, prop, and dialogue continuity.

## 6. Practical Case Study: Brand Commercial

Upload mapping: Image 1 = product photo; Video 1 = camera movement reference; Audio 1 = 15-second background music.

Prompt:
```
Place the product from @Image1 at the center of the frame, follow the rotating tracking movement of @Video1,
pushing in from a top-down shot to a side close-up to create a premium feel. Sync cuts to @Audio1,
with a cool color palette and cinematic color grading.
```
