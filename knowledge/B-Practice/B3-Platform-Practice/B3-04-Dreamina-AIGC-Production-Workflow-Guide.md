# Complete Dreamina AIGC Production Workflow Guide
> Purpose (Workflow): Production pipeline, asset library setup, 2.5D asset-driven workflow, and reference parameters from strong productions
> ✅ Verified & corrected (2026-07-05): Original parameters such as "dynamic_focus/motion_physics_enhance" were fabricated and have been replaced with Dreamina's actual parameters; version corrected to Seedance 2.0 (there is no 2.5). Figures such as "60% efficiency gain from asset-driven workflows" remain without independent verification.

---

## 1. Six Stages of the End-to-End Production Workflow

### Stage 1: Concept Development

**Goal**: Define the video's theme, target audience, and visual style.

Execution checklist:
- Confirm the video's purpose (brand commercial, product showcase, narrative short film, social media content)
- Lock the visual style direction (photorealistic / animation / illustration / hybrid)
- Gather 3-5 benchmark reference works and annotate screenshots of key frames
- Write a creative brief under 200 words containing: a one-sentence logline, target emotion, and core visual description

### Stage 2: Storyboard Design

**Goal**: Break the concept down into an executable sequence of shots.

Storyboard script template:
```
Shot ID | Duration | Visual Description                   | Camera Movement | Character Action         | Scene Environment  | Generation Mode
L01     | 3s       | Female lead walks down rainy street  | Slow push-in    | Walking, turns to glance | Neon city          | Text-to-Video
L02     | 4s       | Close-up: raindrops land on her palm | Static macro    | Hand held open upward    | Blurred background | Image-to-Video
L03     | 2s       | Wide shot: city skyline              | Aerial rise     | None                     | Dusk sky           | Text-to-Video
```

Key rules:
- Recommended single-shot duration is 2-5 seconds; narrative shots should not exceed 5 seconds
- Every shot must explicitly specify camera movement and character action
- Plan transitions between adjacent shots (consistent motion direction, unified color tone)

### Stage 3: Asset Preparation

**Goal**: Build a reusable library of character, scene, and prop assets.

See the "Asset Library Setup" section of this guide for details.

### Stage 4: Prompt Writing

**Goal**: Write a precise English prompt for each storyboard shot.

Writing workflow:
1. Draft a complete plain-language visual description (covering subject, action, environment, lighting, and mood)
2. Refine the description into structured English prompt phrasing and add technical parameter terminology
3. Arrange the prompt following the eight-part skeleton (see B3-05 *Dreamina Prompt Writing Handbook*)
4. Add camera movement directives and motion control parameters
5. Check negative constraints (written into the constraint segment of the main prompt)

### Stage 5: Batch Generation and Selection

**Goal**: Efficiently generate multiple candidate takes and select the strongest result.

Operating procedure:
- Generate at least 4 versions per shot, adjusting different parameter combinations
- Prioritize Image-to-Video mode (higher controllability)
- Tag results immediately after generation: assign an A/B/C/D rating and log the parameters used
- Retain all candidate clips and do not delete them (they can be combined or reused later)

Selection criteria:
| Dimension | Weight | Description |
|-----------|--------|-------------|
| Visual Quality | 30% | Sharpness, detail richness, absence of artifacts |
| Motion Plausibility | 25% | Natural character movement, physically accurate dynamics |
| Style Consistency | 20% | Visual continuity with preceding and following shots |
| Emotional Expression | 15% | Whether the shot conveys the target mood |
| Technical Parameters | 10% | Whether camera movement amplitude/speed fits, first/last frames stay stable, and camera motion is smooth |

### Stage 6: Post-Production and Delivery

**Goal**: Unify color grading, mix audio, and export the final cut.

Post-production workflow:
1. Export all shot clips (at highest quality)
2. Arrange the clips on the timeline in your editing software
3. Add transitions between shots (recommended: 70% hard cuts, 20% dissolves, 10% other)
4. Apply unified color grading (recommended LUTs: Kodak 2383 / Arri Look Library)
5. Add BGM and sound effects
6. Export the final master video

---

## 2. Asset Library Setup

### 2.1 Character Consistency Management

Core challenge: The hardest part of AIGC video production is maintaining consistency for the same character across different shots.

Solutions:

**Option A: Character Reference Image Method**
- Generate high-quality character portrait/costume reference stills using Midjourney or Dreamina Image-to-Image
- Fixed parameters: same Seed value, identical character description segment in the prompt
- Save at least 3 character reference images from different angles (front, side profile, back)

Character profile card template:
```
Character Name: Urban Female Lead
Reference Path: /AssetLibrary/Characters/Protagonist/
Keyword Combination:
A young East Asian woman, 26 years old, shoulder-length wavy black hair,
almond eyes, natural makeup, slim figure, wearing a beige trench coat
Fixed Parameters: Locked Seed value, style_reference parameter enabled
```

**Option B: Dreamina Character Consistency Feature**
- Use the "Character Consistency" feature on the Dreamina platform
- After uploading a character reference image, the system automatically extracts facial features
- Reference that character ID in subsequent generations to maintain facial consistency
- Note: Clothing and hairstyle still need to be specified in the prompt

**Option C: Seed Locking Method**
- Find a satisfactory character generation result
- Record that result's Seed value
- Use the same Seed in subsequent generations while making minor adjustments to the scene description
- Best suited for: Multi-angle shooting within the same scene

### 2.2 Scene Asset Management

Scene asset taxonomy:
```
/AssetLibrary/
  /Scenes/
    /Urban/
      neon_street_night_v1.png
      cafe_interior_day.png
      rooftop_dusk.png
    /Nature/
      forest_trail_morning_mist.png
      coastal_cliff_sunset.png
    /Interior/
      studio_minimalist.png
      bedroom_warm_light.png
  /Props/
    smartphone_front.png
    coffee_cup_closeup.png
  /Atmosphere/
    rain_effect_asset.mp4
    particle_light_effects.mp4
```

Scene asset library rules:
- Provide at least 1 reference image + its corresponding prompt log for each scene
- Scene image requirements: resolution of 1920x1080 or higher, no text watermarks
- Scene prompt templates must include: environment type, time of day, weather, color tone, and composition

### 2.3 Prop Asset Management

Prop asset creation methods:
- Simple props: Generate directly via Text-to-Image using `isolated on white background, product photography style`
- Complex props: Use Dreamina Image-to-Image and upload a sketch or reference image
- Brand-specific props: Upload real photographs and use Image-to-Image to maintain visual consistency

Prop asset naming convention:
`PropName_Angle_LightingCondition_Version.ext`

---

## 3. Image-to-Video / Image-to-Image Best Practices

### 3.1 Image-to-Video

**Optimal Input Image Requirements**:
- Resolution: 1280x720 or 1920x1080
- Composition: Position the subject slightly off-center left/right (leaving room for camera movement), avoiding cramped full-frame compositions
- Content: The still image should already suggest a clear motion tendency (subject orientation, gaze direction)
- Style: Fully aligned with the target video style

**Recommended Parameter Configuration** (Dreamina video's actual adjustable controls; no fabricated parameters such as `dynamic_focus`):
```
Generation Mode: Image-to-Video
Camera Movement Direction: Up / Down / Left / Right / Rotate / Zoom (select as needed)
Camera Movement Amplitude: Three levels (Small / Medium / Large)
Camera Speed: Slow / Normal / Fast
First/Last Frame Weight: Optimize / Ultra Optimize
Duration: 4-15 seconds selectable
Resolution / Aspect Ratio: Per platform requirements (16:9 / 9:16 / 1:1)
```

**Image-to-Video Prompt Structure**:
```
[Subject Action Description], [Camera Movement], [Ambient Lighting Change], motion smooth, cinematic
```

Example:
```
A young woman slowly turns her head and smiles gently, slow push-in camera,
soft golden hour lighting gradually intensifies, motion smooth, cinematic 4K
```

### 3.2 Image-to-Image

**Core Use Cases**:
- Scene variation generation (same location across different times of day)
- Character wardrobe changes (keeping facial appearance unchanged)
- Style transfer (photorealistic to illustration, etc.)

**Best Practices**:
- Set the reference image weight to 0.6-0.8 (too high yields too little change; too low loses reference adherence)
- Explicitly state in the prompt which elements to preserve and which to modify
- When used for character consistency: preserve the facial description while changing the environment and wardrobe descriptions

---

## 4. 2.5D Asset-Driven Method

### 4.1 What Is 2.5D Asset-Driven Production

2.5D asset-driven production is a hybrid workflow: it uses 2.5D-style assets (dimensional visuals positioned between flat 2D graphics and full 3D renders) as input, combined with Dreamina's video generation capabilities, to rapidly produce high-quality videos.

Applicable scenarios:
- Brand promotional videos (requiring a unified visual identity system)
- Product showcase videos (requiring accurate product presentation)
- Batch social media content production

### 4.2 Preparing 2.5D Assets

**Asset Sources**:
- 3D rendering software exports (isometric scenes rendered in Blender/C4D)
- 2.5D-style images generated directly by Dreamina/Seedance
- Purchased 2.5D illustration asset packs
- 3D asset marketplaces (Sketchfab, TurboSquid)

**Asset Requirements**:
- Isometric view or slight perspective angle
- Unified color system and consistent lighting direction
- PNG format with a transparent background
- Layered delivery (background layer, subject layer, and foreground layer separated)

### 4.3 2.5D Asset-Driven Generation Workflow

```
Step 1: Render 2.5D scene keyframes in Blender/C4D
Step 2: Export as a PNG sequence (preserving the transparent alpha channel)
Step 3: Use Image-to-Video mode in Dreamina
Step 4: Emphasize the 2.5D style in the prompt:
        isometric 3D style, soft studio lighting, clay render,
        pastel color palette, smooth camera orbit
Step 5: Batch-generate versions with different angles and camera movements
Step 6: Post-production compositing (overlay animated typography and particle effects)
```

**Efficiency Gain Data** (claimed by the source article; not independently verified):
- Pure Text-to-Video: requires an average of 8-12 generations per shot to obtain a satisfactory result
- 2.5D asset-driven: requires an average of only 3-5 generations per shot
- Overall production efficiency increases by roughly 60%

---

## 5. Reference Parameters from Strong Productions

### 5.1 Dreamina Video's Actual Adjustable Controls

Dreamina's video interface has no numeric slider such as "dynamic focus." The actual adjustable controls are as follows (the previously listed `dynamic_focus 72%-85%` was fabricated and has been removed):

- **Camera Movement Direction**: Up / Down / Left / Right / Rotate / Zoom
- **Camera Movement Amplitude**: Three levels (Small / Medium / Large)
- **Camera Speed**: Slow / Normal / Fast
- **First/Last Frame Weight**: Optimize / Ultra Optimize
- **Duration**: 4-15 seconds selectable
- **Resolution / Aspect Ratio**: Chosen according to platform requirements

**Core takeaway**: For subtle close-up micro-expressions, choose small camera movement amplitude + slow speed; for action scenes, choose large camera movement amplitude; for landscapes or products, choose slow rotation or zoom. No "focus percentage" parameter exists.

### 5.2 LUT Color Grading Reference

**Recommended LUT Schemes**:

| Style | LUT Name | Best-Fit Scenarios | Tonal Characteristics |
|-------|----------|--------------------|-----------------------|
| Cinematic | Kodak 2383 | Narrative shorts, brand films | Warm shift, orange-leaning highlights, green-leaning shadows |
| Commercial Polish | Arri Look Library | Commercial advertisements | Neutral-to-warm, accurate skin-tone reproduction |
| Clean Japanese Aesthetic | Fuji Eterna 250D | Lifestyle, vlogs | Low contrast, cyan-green tone, soft rendering |
| Cyberpunk | Teal & Orange | Urban, tech themes | High contrast, complementary blue-orange palette |
| Vintage Film | Kodak Vision3 500T | Nostalgic narratives, arthouse films | Film grain, warm cast, soft highlights |

### 5.3 Style Direction

Dreamina has no numeric `style_strength` parameter (previously cited numbers were fabricated). Style is controlled through natural-language descriptions in the prompt (such as "photorealistic photography," "Japanese illustration," or "cinematic texture"), and can be combined with uploading a style reference image via All-in-One Reference.

### 5.4 Other Actual Key Parameters

```
Aspect Ratio:
  Landscape (16:9): Suitable for narrative short films, brand films, and BGM videos
  Portrait (9:16): Suitable for Douyin / TikTok, Xiaohongshu (RedNote), and Reels
  Square (1:1): Suitable for Instagram posts

Generation Duration:
  4-15 seconds selectable (shorter durations offer the most stable quality; longer durations make motion consistency harder to maintain)

Camera Movement Amplitude: Three levels (Small / Medium / Large), paired with Camera Speed (Slow / Normal / Fast)
  -- Dreamina has no numeric camera_motion_intensity parameter (previously cited numbers were fabricated)
```

---

## 6. New Features in Seedance 2.0

### 6.1 Core Upgrades

Seedance 2.0 (released 2026-02-07) is the video generation model on the Dreamina platform, delivering major improvements over the previous generation.

> Calibration note: Official public information confirms only three items: **2K resolution, approximately 30% faster generation speed, and multimodal input**. Any specific figures below beyond those three are vendor claims and have not been independently verified.

**Resolution Upgrades**
- Supports native 2048x1152 (2K) output
- Direct 1080p generation for Text-to-Video
- Improved upscaling magnification ("up to 4x with super-resolution" is a vendor claim, not independently verified)

**Motion Consistency Improvements**
- Character movement adheres more closely to physical laws
- Independent movement for each character in multi-character scenes
- Improved hand and facial detail ("80% reduction in finger-fusion issues" is a vendor claim, not independently verified)

**New Camera Movement Directives**
- Supports compound camera moves: `dolly in + tilt up` (push-in combined with tilt-up)
- Supports speed curves: `slow to fast` / `ease in ease out`
- Supports target tracking: `tracking shot following the subject`

**Enhanced Character Consistency**
- Supports maintaining consistency across multiple characters simultaneously
- Character reference image cap ("5 images" is a vendor claim, not independently verified; see B3-09 for the canonical All-in-One Reference asset cap specification)
- Improved cross-shot wardrobe consistency

### 6.2 Dreamina Video's Actual Adjustable Controls (No "Proprietary Parameter" Code)

Dreamina's interface has no editable parameters such as `character_consistency`, `motion_physics_enhance`, `texture_detail_level`, `dynamic_focus`, `camera_motion_intensity`, or `style_strength` (all were fabricated and have been removed). The only actual adjustable controls are:

```
Camera Movement Direction: Up / Down / Left / Right / Rotate / Zoom
Camera Movement Amplitude: Three levels (Small / Medium / Large)
Camera Speed: Slow / Normal / Fast
First/Last Frame Weight: Optimize / Ultra Optimize
Duration: 4-15 seconds
Resolution / Aspect Ratio: As needed
```

Character consistency is achieved through **uploading character images via All-in-One Reference** (`@ImageN` reference) + natural-language descriptions, not by checking a parameter toggle.

### 6.3 Seedance 2.0 Usage Precautions

- When trying a new camera movement combination for the first time, test the effect with a short prompt first
- The longer the duration, the harder it is to preserve motion consistency; prioritize keeping complex actions within shorter durations
- Character consistency works best on front-facing angles; steep side profiles and rear views still show drift
