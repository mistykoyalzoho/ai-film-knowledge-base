# Storyboard Prompt Templates
> Purpose (Templates): 3 storyboard format templates (standard narrative short film, mood/atmosphere piece, and quick test). Select one and fill in the content to output a complete storyboard document.
> Equipment Note: Camera, lens, and film stock models referenced in the examples of this knowledge note (such as Arri Alexa, Leica M11, Sony A7S III, RED V-Raptor, etc.) are **style tags** for prompts used to evoke corresponding tonal and textural qualities; they are not equipment recommendations and do not represent actual production gear configurations.

## How to Use

Select the appropriate storyboard format template and fill in the specific content following the clip-level and shot-level format (see `B1-03 Clip and Shot Output Format`). All shot prompts must follow the seven-field format (see `B2-Prompt-Engineering`, "Role and Seven-Field Definition").

> **Duration Convention**: The "2-5 seconds per shot" specification in these templates applies to **single-clip direct generation** on platforms such as Dreamina/Kling; if handed off downstream to `ai-storyboard-director` (AG-CLIP production drafts), select shot durations within the **4-12s generation range** without going below the 4s floor, and trim shots whose final-cut pacing is <4s at the editing stage.

---

## Template 1: Standard Narrative Short Film Storyboard (3-5 Clips / 8-15 Shots)

Use cases: Narrative short films, brand story films, concept videos, product storytelling

Structural specifications:
- Total duration: 30-90 seconds
- Number of clips: 3-5
- Shots per clip: 2-4
- Duration per shot: 2-5 seconds (direct generation convention; 4-12s when connected to AG-CLIP)

```
## Project: [Project Name]
**Total Duration**: [Xs]
**Overall Mood**: [2-3 mood keywords]
**Visual Tone**: [One-sentence description of visual style]

---

### Clip 1: [Clip Title]
**Narrative Goal**: [Establish setting / introduce character / set up conflict]
**Suggested Duration**: [Xs]
**Overall Mood**: [Mood keywords]

#### Shot 1.1: [Shot Title]
**Shot Scale**: [Shot scale term]
**Camera Movement**: [Camera movement]
**Prompt**:
[Seven-field prompt]
**Duration**: [Xs]
**Audio Suggestion**: [SFX / music]

#### Shot 1.2: [Shot Title]
**Shot Scale**: [Shot scale term]
**Camera Movement**: [Camera movement]
**Prompt**:
[Seven-field prompt]
**Duration**: [Xs]
**Audio Suggestion**: [SFX / music]

---

### Clip 2: [Clip Title]
**Narrative Goal**: [Develop plot / deepen character / advance conflict]
**Suggested Duration**: [Xs]
**Overall Mood**: [Mood keywords]

(Continue adding shots in this format...)

---

### Clip 3: [Clip Title]
**Narrative Goal**: [Climax / turning point / ending]
**Suggested Duration**: [Xs]
**Overall Mood**: [Mood keywords]

(Continue adding shots...)
```

Complete filled-in example (first two clips):

```
## Project: Midnight Bookstore
**Total Duration**: 45s
**Overall Mood**: Warm, mysterious, comforting
**Visual Tone**: Warm-toned cinematic look with a nostalgic bookstore atmosphere

---

### Clip 1: Opening - An Empty Bookstore
**Narrative Goal**: Establish the quiet atmosphere of a late-night bookstore and showcase environmental details
**Suggested Duration**: 10s
**Overall Mood**: Quiet, mysterious

#### Shot 1.1: Bookstore Exterior
**Shot Scale**: wide shot
**Camera Movement**: slow dolly forward
**Prompt**:
a small vintage bookstore on a quiet cobblestone street at night, warm golden light glowing through dusty windows, a hand-painted sign reading "Books", a streetlamp casting a pool of light on the pavement, wet cobblestones reflecting warm interior light, wide shot slow dolly forward, cozy mysterious atmosphere, shot on Arri Alexa anamorphic 8K warm color grade
**Duration**: 4s
**Audio Suggestion**: Distant rain + dog barking + quiet ambient room tone

#### Shot 1.2: Pushing the Door Open
**Shot Scale**: medium close-up
**Camera Movement**: follow behind
**Prompt**:
a hand pushing open an old wooden door with brass handle, warm amber light spilling out from inside, dust motes floating in the light, medium close-up of hand and door, shallow depth of field, intimate vintage cinematic, shot on Leica M11 35mm 8K
**Duration**: 3s
**Audio Suggestion**: Creaking wooden door + wind chime

#### Shot 1.3: Bookstore Interior Wide
**Shot Scale**: wide shot
**Camera Movement**: slow pan left to right
**Prompt**:
interior of a crowded vintage bookstore, floor-to-ceiling wooden shelves packed with old books, a ladder leaning against a tall shelf, warm amber pendant lights, a reading nook with armchair and side table, scattered open books, cozy warm lighting from pendant lamps, wide shot slow pan, nostalgic literary atmosphere, shot on Arri Alexa 24mm 8K film grain
**Duration**: 3s
**Audio Suggestion**: Pages turning + faint crackling fireplace

---

### Clip 2: Encounter - The Bookstore Owner
**Narrative Goal**: Introduce the bookstore owner character and establish his personality
**Suggested Duration**: 15s
**Overall Mood**: Warm, welcoming

#### Shot 2.1: Owner Portrait
**Shot Scale**: medium close-up
**Camera Movement**: static, slight push-in
**Prompt**:
an elderly man in his 60s with round glasses and a grey beard, wearing a worn cardigan, sitting behind a wooden counter with stacked books, gentle knowing smile, warm amber reading lamp from above, soft butterfly lighting on face, medium close-up shallow depth of field, character study cinematic, shot on Arri Alexa 85mm 8K
**Duration**: 4s
**Audio Suggestion**: Warm piano melody fading in

#### Shot 2.2: Tidying the Bookshelf
**Shot Scale**: medium shot
**Camera Movement**: static, eye level
**Prompt**:
the elderly bookstore owner reaching up to place a book on a high shelf, standing on a wooden stepladder, wearing a cardigan with elbow patches, surrounded by towering bookshelves, warm directional window light from the right casting long shadows, medium shot rule of thirds, cozy documentary style, shot on Leica M11 50mm 8K natural grain
**Duration**: 5s
**Audio Suggestion**: Books sliding against shelves + soft humming

(Subsequent clips continue...)
```

---

## Template 2: Pure Mood & Atmosphere Short Film Storyboard (2-3 Clips / 4-8 Shots)

Use cases: Atmosphere showcases, music-driven videos, emotional release pieces, concept tests

Structural specifications:
- Total duration: 15-30 seconds
- Number of clips: 2-3
- Shots per clip: 2-3
- Emphasizes visual rhythm and emotional progression, with narrative secondary

Differences from Template 1:
- Does not require a complete narrative logic chain
- Emotional shifts matter more than plot progression
- More experimental transitions can be used between shots
- Audio suggestions lean more toward pure music and ambient soundscapes

```
## Mood Project: [Project Name]
**Total Duration**: [Xs]
**Emotional Arc**: [Opening Mood] -> [Developing Mood] -> [Closing Mood]
**Dominant Color Palette**: [Primary color tone]

---

### Clip 1: [Emotional Stage Title]
**Emotional Goal**: [What this clip should make the audience feel]
**Suggested Duration**: [Xs]

#### Shot 1.1: [Visual Description]
**Shot Scale**: [Shot scale]
**Camera Movement**: [Camera movement]
**Prompt**:
[Seven-field prompt]
**Duration**: [Xs]
**Audio Suggestion**: [Music / ambient sound description]

(Continue expanding...)
```

Filled-in example (emotional pacing):

```
## Mood Project: City Pulse
**Total Duration**: 20s
**Emotional Arc**: Stillness -> Acceleration -> Release
**Dominant Color Palette**: Blue-hour night tones + neon highlights

---

### Clip 1: Stillness
**Emotional Goal**: The final moment of calm before the city falls asleep
**Suggested Duration**: 7s

#### Shot 1.1: Empty Intersection
**Shot Scale**: wide shot
**Camera Movement**: static, time-lapse feel
**Prompt**:
empty city intersection at blue hour, tall buildings silhouetted against deep blue-purple sky, a single traffic light changing from yellow to red, empty crosswalk with no pedestrians, streetlights just beginning to flicker on, wide shot static symmetrical composition, melancholic urban cinematic, shot on Sony A7S III 16mm 8K cool blue tones
**Duration**: 4s
**Audio Suggestion**: Distant low-frequency hum + occasional muffled sound of a passing car

#### Shot 1.2: Shopfront Reflection
**Shot Scale**: close-up
**Camera Movement**: slow dolly sideways
**Prompt**:
rain droplets on a glass window reflecting blurred neon signs in pink and blue, behind the glass a dimly lit coffee shop interior with empty chairs, close-up shallow depth of field, bokeh reflections, moody rainy night aesthetic, shot on Arri Alexa 85mm f/1.4 8K anamorphic flare
**Duration**: 3s
**Audio Suggestion**: Raindrops tapping against glass + faint jazz drifting from inside the shop

---

### Clip 2: Acceleration
**Emotional Goal**: The city wakes from slumber and the tempo picks up
**Suggested Duration**: 6s

#### Shot 2.1: Neon Street
**Shot Scale**: medium wide shot
**Camera Movement**: fast tracking shot
**Prompt**:
narrow neon-lit street at night, signs in multiple languages glowing intensely, a figure walking briskly through the frame, steam venting from underground, wet pavement reflecting every color, rapid tracking shot following the figure, cyberpunk energy building, shot on RED V-Raptor 25mm 8K high saturation
**Duration**: 3s
**Audio Suggestion**: Electronic beat rising in intensity + accelerating echoes of footsteps

(Continue expanding...)
```

---

## Template 3: Quick Test Storyboard (1-2 Clips / 3-5 Shots)

Use cases: Proof of concept, style testing, rapid prototyping, client direction sign-off

Structural specifications:
- Total duration: 10-15 seconds
- Number of clips: 1-2
- Includes only the most essential shots without aiming for completeness
- Focuses on validating visual style and emotional direction

```
## Quick Test: [Test Target]
**Validation Goal**: [Which direction / style / color tone is being validated]
**Reference Mood**: [Mood keywords]

---

### Clip 1: Core Visuals
**Test Focus**: [What this clip primarily validates]

#### Shot 1.1: [Key Frame]
**Shot Scale**: [Shot scale]
**Camera Movement**: [Camera movement]
**Prompt**:
[Seven-field prompt]
**Duration**: [Xs]
**Audio Suggestion**: [SFX]

#### Shot 1.2: [Comparison Shot]
**Shot Scale**: [Shot scale]
**Camera Movement**: [Camera movement]
**Prompt**:
[Seven-field prompt]
**Duration**: [Xs]
**Audio Suggestion**: [SFX]
```

This template is ideal for testing whether the style direction is right with 3-5 shots before investing substantial time in a full storyboard. Once the test passes, expand it into a complete storyboard using Template 1 or Template 2.
