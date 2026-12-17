# Complete Dreamina Prompt Writing Handbook
> Purpose (Prompt Engineering): Prompt formula, camera movement encyclopedia, templates, and the eight-part skeleton
> ✅ Verified & corrected (2026-07-05): Updated version to Seedance 2.0; removed fabricated `[character:]` syntax (use `@ImageN` in practice); see B3-13 for canonical camera movement phrasing.

---

## 1. Core Prompt Formula: The Eight-Element Formula

Dreamina/Seedance prompts follow the "Eight-Element Formula," where each element's position and weight in the prompt directly affect the generated output.

### 1.1 Eight-Element Definitions

| # | Element | Role | Weight |
|---|---------|------|--------|
| 1 | Subject | The central person or object in the frame | Highest |
| 2 | Action | What the subject is doing | High |
| 3 | Environment | The setting and background | Medium-High |
| 4 | Lighting | Light source type and direction | Medium-High |
| 5 | Composition | Shot scale and camera angle | Medium |
| 6 | Camera | How the camera moves | Medium |
| 7 | Atmosphere | Mood and color tone | Medium |
| 8 | Quality | Technical quality keywords | Low (high by system default) |

### 1.2 Formula Templates

**Basic Formula**:
```
[Subject] + [Action] + [Environment] + [Lighting] + [Camera] + [Atmosphere] + [Quality Keywords]
```

**Full Example**:
```
A young woman with flowing black hair (Subject)
slowly walks through a rain-soaked neon street (Action + Environment)
illuminated by soft blue and pink rim light (Lighting)
shot from a medium angle (Composition)
slow dolly forward following her (Camera)
melancholic mood, cinematic color grading (Atmosphere)
4K, cinematic, high detail, film grain (Quality)
```

**Compressed to a Single Line**:
```
A young woman with flowing black hair slowly walks through a rain-soaked neon street illuminated by soft blue and pink rim light, medium angle, slow dolly forward following her, melancholic mood, cinematic color grading, 4K, cinematic, high detail, film grain
```

### 1.3 Element Priority Principles

When prompt length is limited, retain elements according to this priority order:

**Required (cannot be omitted)**: Subject + Action + Environment
**Strongly Recommended**: Lighting + Camera
**Optional Additions**: Atmosphere + Quality + Composition

---

## 2. Camera Movement Encyclopedia

### 2.1 Basic Camera Movements (Single-Axis Motion)

| Movement | Prompt Term | Visual Effect | Best Used For |
|----------|-------------|---------------|---------------|
| Push In | push in / dolly in / zoom in | Camera moves closer to the subject, heightening focus and emotional tension | Emotional climaxes, character close-ups, revealing details |
| Pull Out | pull out / dolly out / zoom out | Camera moves away from the subject, revealing a larger environment | Opening scene establishment, closing wrap-ups, revealing full context |
| Pan Left | pan left | Camera pivots horizontally to the left | Following a subject moving left, showcasing a wide vista |
| Pan Right | pan right | Camera pivots horizontally to the right | Following a subject moving right, showcasing a wide vista |
| Tilt Up | tilt up | Camera pivots vertically upward | Moving from feet to face, or from ground level to building tops |
| Tilt Down | tilt down | Camera pivots vertically downward | Moving from sky to ground, or from face to feet |
| Track Left | track left / crab left | Camera translates horizontally to the left | Revealing lateral space, moving parallel to the subject |
| Track Right | track right / crab right | Camera translates horizontally to the right | Revealing lateral space, moving parallel to the subject |

### 2.2 Advanced Camera Movements (Compound Motion)

| Movement | Prompt Term | Visual Effect | Best Used For |
|----------|-------------|---------------|---------------|
| Orbit | orbit / arc shot | Camera rotates around the subject | 360-degree spatial reveals, product showcases, hero shots |
| Tracking | tracking shot | Camera moves along with a moving subject | Walking scenes, chase sequences, action/sports scenes |
| Crane / Boom | crane shot / boom up/down | Camera rises or descends vertically | Time/space transitions, grand scale, macro-to-micro reveals |
| Handheld | handheld / shaky cam | Simulates the subtle shake of handheld cinematography | Documentary style, tension, sense of immediacy |
| Steadicam | steadicam shot | Smooth, fluid camera movement | Long takes, moving through spaces, dreamlike sequences |
| Aerial / Drone | aerial shot / drone shot | Bird's-eye overhead shots or parallel aerial flight | Opening establishing vistas, natural landscapes, architecture |
| Slider | slider shot | Precise short-range horizontal travel | Macro showcases, product details, portraits |

### 2.3 Camera Speed Control

Ways to control camera movement speed in Dreamina prompts:

```
# Slow camera movement
slow dolly in, gentle camera movement, graceful camera motion

# Normal speed (default, can be omitted)
dolly in

# Fast camera movement
fast zoom in, rapid camera pan, swift camera movement

# Variable-speed camera movement (supported in Seedance 2.0)
ease in camera motion, camera accelerates from slow to fast
ease out camera motion, camera decelerates from fast to slow
```

### 2.4 Camera Movement Prompt Examples

```
# Slow push-in to close-up
slow dolly in to close-up, shallow depth of field, focus gradually narrows to her eyes

# Orbiting showcase
smooth 360-degree orbit around the subject, steady camera movement, maintaining equal distance

# Aerial ascent
aerial drone shot ascending from ground level, revealing the vast mountain landscape below

# Tracking walk
steadicam tracking shot following the character from behind as she walks through the corridor

# Handheld documentary
handheld camera following the subject through the crowded market, slight natural shake
```

---

## 3. Eight-Part Skeleton Template

The Eight-Part Skeleton is a structured template for Dreamina prompts that arranges elements in a fixed order to ensure completeness and consistency.

### 3.1 Skeleton Structure

```
Part 1: [Subject Description]    -- Core identity, appearance, and wardrobe of the person/object
Part 2: [Action & Expression]    -- What they are doing, facial expression, body language
Part 3: [Environment & Setting]  -- Location, background elements, weather, time of day
Part 4: [Lighting Description]   -- Light source type, direction, intensity, shadows
Part 5: [Camera Movement]        -- Camera motion, shot scale, angle
Part 6: [Color & Atmosphere]     -- Color tone, mood, stylistic descriptors
Part 7: [Technical Parameters]   -- Image quality, frame rate, format keywords
Part 8: [Negative Constraints]   -- Elements to avoid (Dreamina has no separate negative input box; append exclusions to the constraint block at the end of the main prompt)
```

### 3.2 Skeleton Application Examples

**Example: Urban Night-Scene Narrative Shot**

```
Part 1 (Subject): A young East Asian woman, 25 years old, wearing a black leather jacket and dark jeans, short bob haircut
Part 2 (Action): stands still looking at the camera with a mysterious half-smile, gently wind-blown hair
Part 3 (Environment): on a rooftop at night overlooking a futuristic city skyline, neon signs reflecting on wet surfaces
Part 4 (Lighting): dramatic blue and magenta neon rim light from behind, soft key light from camera left, deep shadows
Part 5 (Camera): medium close-up shot, slight low angle, very slow push in
Part 6 (Atmosphere): cyberpunk aesthetic, moody atmosphere, cinematic color grading with teal shadows
Part 7 (Technical): 4K, cinematic, film grain, anamorphic lens flare, shallow depth of field, 24fps look

Constraint block (appended to the end of the main prompt): cartoon, anime, illustration, painting, blurry, deformed face, extra fingers, text, watermark, low quality, pixelated
```

**Example: Product Commercial Shot**

```
Part 1 (Subject): A sleek metallic water bottle with minimalist design, silver finish with subtle brushed texture
Part 2 (Action): slowly rotates on a turntable, water droplets sliding down the surface
Part 3 (Environment): on a clean white marble surface, minimalist studio background with soft gradient
Part 4 (Lighting): soft three-point studio lighting, key light from upper left, subtle rim light separating from background
Part 5 (Camera): product shot, eye-level angle, smooth circular camera movement around the product
Part 6 (Atmosphere): premium luxury aesthetic, clean and sophisticated, high-end commercial feel
Part 7 (Technical): 8K, ultra detailed, macro photography style, sharp focus, no depth blur, commercial product photography

Constraint block (appended to the end of the main prompt): background clutter, shadows, reflections, text, logo, people, hands, messy
```

### 3.3 Quick Fill-in Worksheet

When crafting a new prompt, fill out each section in order:

```
Subject:     _________________________________
Action:      _________________________________
Environment: _________________________________
Lighting:    _________________________________
Camera:      _________________________________
Atmosphere:  _________________________________
Technical:   _________________________________
Constraints (Exclusions): ____________________
```

---

## 4. Seedance 2.0 Prompt Structure Breakdown

### 4.1 Impact of Prompt Word Order

In Seedance 2.0, the order in which elements appear in the prompt has a major impact on the generated result:

**First 1/3**: Strongest impact on image content (subject identity and core action must go here)
**Middle 1/3**: Strongest impact on style and atmosphere (lighting, environment, and color tone go here)
**Final 1/3**: Strongest impact on technical quality and camera motion (camera movement and quality keywords go here)

### 4.2 Seedance 2.0 Special Directives

**Character Control Directives**:
```
# Character consistency (Dreamina does not use bracketed character syntax)
Dreamina does not parse syntax like [character:LeadName]; asset references use @ImageN / @VideoN / @AudioN,
and character consistency relies on uploading character images via Universal Reference + natural-language descriptions.
Example: Use the woman in @Image1 as the protagonist, keeping her outfit and facial features consistent

# Specifying character age and gender (plain natural language is sufficient)
a [age] year old [gender] [ethnicity] [appearance description]
```

**Motion Control Directives**:
```
# Controlling motion direction
moving [direction] (left/right/forward/backward/upward/downward)

# Controlling motion speed
moving slowly / moving gracefully / moving rapidly

# Controlling expression changes
expression gradually changes from neutral to joyful
eyes slowly close, peaceful expression
```

**Environmental Transition Directives** (New in Seedance 2.0):
```
# Time transition
as the scene transitions from day to night
sunrise light gradually fills the scene

# Weather transition
rain starts falling, puddles forming on the ground
fog slowly rolls in, visibility decreasing
```

### 4.3 Recommended Seedance 2.0 Prompt Structure

```
[Subject - 2-3 lines]
[Action and expression change - 1-2 lines]
[Environment and time/weather - 1 line]
[Lighting - 1 line]
[Camera movement - 1 line]
[Atmosphere and color tone - 1 line]
[Quality keywords - half line]
```

**Practical Application Example**:
```
A middle-aged man in a gray suit, glasses, neat hair, tired eyes.
He sits at a wooden desk, slowly picking up a photograph, his expression softening as he looks at it.
In a dimly lit study room at night, rain visible through the window, warm amber desk lamp light.
Soft warm key light from the desk lamp, cool blue fill light from the window, deep shadows in corners.
Slow push in from medium shot to close-up, shallow depth of field blurring the room behind him.
Nostalgic warm atmosphere, muted color palette, film-like grain, emotional and intimate.
Cinematic 4K, film grain, anamorphic bokeh, shallow DOF, 24fps.
```

---

## 5. Word Order and Weight Influence

### 5.1 Word Order Rules

**Core Rule**: Words closer to the front carry higher weight.

```
Correct (subject first):
a beautiful woman walking in a forest, golden sunlight, cinematic

Wrong (subject overshadowed by environment):
golden sunlight in a forest, a beautiful woman walking, cinematic
```

**Ordering Within the Same Category**: When describing multiple attributes of the same element, order them from "most important to least important":

```
Subject attribute order: Identity > Face > Hairstyle > Build > Wardrobe > Accessories
Environment attribute order: Location > Time of Day > Weather > Foreground > Background
Lighting attribute order: Key Light > Fill Light > Rim Light > Ambient Light
```

### 5.2 Weight-Boosting Techniques

Methods to reinforce the weight of a specific element in Dreamina:

**Method 1: Front-Loading Position**
Place the element you want to emphasize at the very beginning of the prompt.

**Method 2: Keyword Repetition**
```
# Reinforce lighting effect
dramatic lighting, intense dramatic lighting, volumetric lighting rays
```

**Method 3: Adding Descriptive Detail**
```
# Low weight (brief)
red dress

# High weight (detailed)
flowing long red silk evening dress with delicate lace trim at the neckline
```

**Method 4: Using Intensity Modifiers**
```
Reinforcing modifiers:
strongly / heavily / deeply / intensely / prominently
highly detailed / extremely sharp / perfectly clear

Softening modifiers (use sparingly):
slightly / subtly / faintly / barely / gently
```

### 5.3 Weight-Balancing Strategies

Common weight-imbalance issues in practice and how to solve them:

| Issue | Cause | Solution |
|-------|-------|----------|
| Subject looks blurry or indistinct | Too much environment description | Trim environment details and move character details to the front |
| Camera movement does not take effect | Camera terms placed at the very end | Move camera terms earlier into the middle-front of the prompt |
| Style drifts off-target | Too many quality keywords | Keep only 3-4 core quality keywords |
| Action does not match intent | Action description is vague | Use more specific verbs plus directional descriptors |

---

## 6. Practical Guide to Negative Constraints

> Standard rule: Dreamina has no separate negative prompt input box. All "negative terms" are **exclusions written into the constraint block at the end of the main prompt** (phrased either as natural-language exclusions such as "no text overlays, no watermarks, no extra fingers" or as a comma-separated list of exclusion keywords). There is no standalone negative field.

### 6.1 Universal Exclusion Templates

**All-Purpose Base Exclusions** (recommended for every constraint block):
```
blurry, low quality, pixelated, distorted, deformed, ugly, bad anatomy,
extra fingers, extra limbs, missing fingers, fused fingers, mutated hands,
text, watermark, logo, signature, cropped, out of frame, worst quality,
jpeg artifacts, compression artifacts
```

**Scene-Specific Exclusion Additions**:

| Scene Type | Additional Exclusions for the Constraint Block |
|------------|------------------------------------------------|
| Character Portraits | crossed eyes, asymmetric eyes, unnatural skin tone, plastic skin, cartoon face |
| Photorealistic Video | anime, manga, illustration, painting, 3D render, CGI look, game engine |
| Product Showcase | background clutter, messy, dirty, scratched, reflections, other products |
| Natural Landscapes | buildings, people, vehicles, trash, power lines, signs |
| Interior Scenes | clutter, mess, empty walls, fluorescent lighting, cheap furniture |

### 6.2 Constraint Block Usage Principles

**Principle 1: Do not overload with too many exclusions**
- Keep it to 15-25 terms or fewer
- Too many exclusion terms degrade overall generation quality
- Prioritize excluding the most likely and most noticeable defects

**Principle 2: Exclude selectively**
- Run an initial generation using only the positive prompt
- Inspect the output to see what unwanted elements appear
- Target and exclude those specific elements in the constraint block

**Principle 3: Avoid self-contradictory exclusions**
```
Wrong (side by side in the constraint block):
blurry, soft focus (blurry and soft focus overlap and conflict)

Correct (side by side in the constraint block):
blurry, out of focus, motion blur
```

**Principle 4: List the unwanted elements directly in the constraint block rather than writing negated positive phrases**
```
Wrong (constraint block):
not blurry, not ugly, no watermark

Correct (constraint block):
blurry, ugly, watermark (comma-separated keywords), or natural-language phrasing such as "no watermark, no text overlay"
```

### 6.3 Troubleshooting Exclusions for Common Issues

| Issue Observed | Append to Constraint Block |
|----------------|----------------------------|
| Distorted facial features | deformed face, asymmetric face, crossed eyes |
| Wrong finger count | extra fingers, fused fingers, missing fingers, mutated hands |
| Disproportionate body | bad anatomy, disproportionate, extra limbs, missing limbs |
| Blurry image | blurry, out of focus, low resolution, pixelated |
| Unwanted text or watermarks | text, watermark, logo, signature, font |
| Overly AI-generated look | AI artifact, plastic skin, oversaturated, hyperreal |
| Unnatural movement | stiff movement, robotic motion, frozen pose |
| Clipping or visual glitches | artifact, glitch, distortion, morphing |
