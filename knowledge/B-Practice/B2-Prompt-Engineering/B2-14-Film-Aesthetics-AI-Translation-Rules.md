# Film Aesthetics to AI Prompt Translation Rules
> Purpose (Rules): Defines how film aesthetics knowledge translates into AI storyboards, image prompts, and video prompts, along with effective vs. ineffective terms and negative examples. Consult these rules before writing prompts, and check the negative examples afterward. Division of scope with B2-15 *Reusable Prompt Expression Library*: this note covers translation rules; B2-15 provides ready-to-use templates.

---

## 1. Core Principle: From "Adjectives" to "Parameters"

### Problem Diagnosis

The most common mistake in AI generation is describing a shot with vague adjectives:

| ❌ Ineffective Expression | Why It Fails | ✅ Effective Expression | Why It Works |
|--------------------------|--------------|------------------------|--------------|
| "cinematic" | Any frame can be called "cinematic" | Shot on Arri Alexa, 2.39:1 anamorphic widescreen, desaturated color grade | Specifies concrete camera system, aspect ratio, and color strategy |
| "atmospheric" | Points to no actionable parameter | Low-key lighting, 45-degree side light, shadows covering 60% of the frame | Specifies lighting ratio, light position, and shadow coverage |
| "high-end look" | Purely subjective judgment; unexecutable | 50mm prime lens, f/2.8 shallow depth of field, centered subject, negative space occupying the left third | Specifies focal length, aperture, composition, and spatial allocation |
| "full of story" | AI cannot interpret abstract "story" | Dolly in from wide shot to medium close-up over 3 seconds as the character's back gradually comes into sharp focus | Specifies camera direction, start/end shot scales, duration, and action |
| "epic scale" | Cannot be converted into visual parameters | 24mm wide-angle, low-angle upward tilt, figure occupying 1/8 of the frame, backlit silhouette | Specifies focal length, camera height/angle, subject-to-frame ratio, and light direction |

### Ironclad Translation Rules

1. **Every aesthetic decision must map to actionable parameters**: focal length, aperture, camera height, angle, light position, lighting ratio, color temperature, saturation, and aspect ratio.
2. **Camera movement must specify direction + speed + start/end**: push/pull/pan/track + fast/slow/steady + from shot scale X to shot scale Y.
3. **Emotion must be expressed indirectly through technical parameters**: instead of writing "lonely," write "figure occupies 1/8 of the frame, surrounded by expansive negative space, cool blue palette, shallow depth of field blurring the background."
4. **Reference examples must be shot-specific**: instead of writing "Nolan style," write "IMAX 70mm film texture, wide-angle low angle, human figure dwarfed inside monumental space, referencing the beach sequence in *Dunkirk*."

---

## 2. Storyboard Translation Rules

### Standard Storyboard Description Structure

```text
[Shot #] Shot 1
[Shot Scale] Medium Close-Up (MCU)
[Camera Position] Eye-level, shoulder height
[Focal Length] 50mm
[Camera Movement] Static
[Lighting] 45-degree side light, low-key lighting, shadows occupying the right 60% of the frame
[Color] Low saturation, cool blue palette, warm skin tones preserved
[Composition] Subject on the right third, negative space on the left
[Action] The character slowly raises their head, shifting gaze from the floor toward the window
[Emotional Intent] Shifting from oppression toward a glimmer of hope
[Duration] 4s
```

### Storyboard Writing Rules

| Dimension | Rule | Example |
|-----------|------|---------|
| Shot Scale | Use standard terminology and include the English abbreviation | Extreme Wide Shot (EWS) / Medium Close-Up (MCU) / Extreme Close-Up (ECU) |
| Camera Position | Specify angle + height + relationship to subject | 15-degree upward tilt, low camera height (knee level), over-the-shoulder |
| Focal Length | Specify exact mm value + lens type | 24mm wide-angle / 85mm telephoto / 50mm standard |
| Camera Movement | Specify movement type + direction + speed + start/end | Dolly in, steady pace, from medium shot to close-up, 3s |
| Lighting | Specify light position + light quality + lighting ratio + tonality | 45-degree front-side light, hard light, 8:1 lighting ratio, low-key |
| Color | Specify dominant hue + saturation + contrast | Warm amber-orange dominant hue, high saturation, high contrast |
| Composition | Specify compositional rule + subject placement + spatial allocation | Rule of thirds, subject on the right third, negative space on the left |
| Emotion | Express indirectly through technical parameters rather than naming the emotion directly | (Do not write "lonely") Figure occupies 1/8 of the frame, cool blue tone, shallow depth of field |

---

## 3. Image Prompt Translation Rules

### Standard Image Prompt Structure

```text
[Subject Description], [Shot Scale], [Camera Position & Angle], [Focal Length], [Lighting], [Color], [Composition], [Style Reference], [Technical Parameters]
```

### Effective vs. Ineffective Terms

#### Shot Scale

| ✅ Effective Terms | ❌ Ineffective Terms |
|-------------------|---------------------|
| extreme wide shot, EWS | big scene, grand view |
| close-up, CU | zoom in, detail view |
| medium shot, MS | normal shot, regular framing |
| bird's-eye view | top view, looking down |
| low angle shot | from below, upward angle |
| Dutch angle | tilted, askew |

#### Lighting

| ✅ Effective Terms | ❌ Ineffective Terms |
|-------------------|---------------------|
| low-key lighting, chiaroscuro | dramatic lighting, moody light |
| golden hour, magic hour | beautiful sunset light |
| practical lighting, in-scene light source | natural looking light |
| rim light, backlight | glowing edges, halo effect |
| Rembrandt lighting, triangle light | artistic portrait light |
| hard light, deep shadows | contrasty, dark and light |

#### Color

| ✅ Effective Terms | ❌ Ineffective Terms |
|-------------------|---------------------|
| teal and orange color grade | vibrant colors, pop of color |
| desaturated, low saturation | muted tones, subtle colors |
| monochromatic blue palette | blue theme, blue atmosphere |
| complementary color contrast | colorful, vivid |
| bleach bypass, high contrast low saturation | film look, vintage feel |

#### Camera Movement (For Video)

| ✅ Effective Terms | ❌ Ineffective Terms |
|-------------------|---------------------|
| dolly in, slow push in | moving forward, coming closer |
| tracking shot, lateral movement | following shot, side movement |
| whip pan | fast turn, quick swipe |
| dolly zoom, Vertigo effect | weird zoom, disorienting effect |
| Steadicam, smooth tracking | smooth shot, steady movement |
| handheld, documentary style | shaky cam, raw footage |

### Effective Style References

```text
# Effective: cite a specific DP/film + concrete technical traits
"in the style of Roger Deakins, practical lighting, Arri Alexa"
"cinematography by Greig Fraser, desert landscape, IMAX"
"Blade Runner 2049 color palette, orange dust haze"

# Ineffective: cite vague concepts
"cinematic style"
"Hollywood look"
"award-winning cinematography"
```

---

## 4. Video Prompt Translation Rules

### Additional Dimensions for Video Prompts

Image prompts only need to describe a static frame, whereas video prompts must also specify:

| Dimension | Rule | Example |
|-----------|------|---------|
| Camera Trajectory | Start position -> end position + motion path | Steady dolly in from wide shot to medium close-up, camera moving straight along the Z-axis |
| Movement Speed | Steady / accelerating / decelerating + approximate duration | Steady push-in, 4 seconds, from medium shot to close-up |
| Subject Motion | What the subject does + direction + speed | Character walks slowly from right to left across the frame with heavy footsteps |
| Focus Shift | If racking focus, specify from what to what | Focus racks from the hands in the foreground to the character's face in the background |
| Time Effects | If using slow motion or time-lapse, specify multiplier | Shot at 120fps, played back at 1/4-speed slow motion |
| Transition | If a transition occurs, specify the type | Whip pan transition: rapid pan to the right cutting into the next shot |

### Standard Video Prompt Structure

```text
[Camera Movement], [Subject Action], [Shot Scale Change], [Lighting], [Color], [Composition], [Duration], [Style Reference]
```

### Platform Adaptation Guidelines

> ⚠️ Platform characteristics reflect empirical observations as of 2026-07; they evolve with version updates and remain subject to real-API calibration.

| Platform | Characteristics | Prompting Advice |
|----------|-----------------|------------------|
| Dreamina / Seedance | Bilingual-friendly with strong recognition of camera-movement keywords | Use explicit camera movement terms (dolly in, pull back, lateral track, orbit) paired with precise lighting descriptors |
| Kling | Bilingual support with strong camera-movement comprehension | Describe camera motion in detail, specifying start/end shot scales and movement speed |
| Runway Gen-3 | English-first, strong camera-movement comprehension | Use standard English cinematography movement terms and specify explicit camera movement |
| Midjourney (Image) | English-first, strong stylization | Use English terminology specifying lens, light, color, and composition |
| Stable Diffusion (Image) | English, highly parameterized | Use English terms with attention weights and specify concrete technical parameters |

---

## 5. Checklist for Avoiding the "Fake Cinematic" Look

### What Is the "Fake Cinematic" Look?

The most common failure mode in AI generation: the image looks "like a movie still" at first glance, but falls apart under professional scrutiny — lighting has no motivated source, composition has no motivation, and color has no narrative rationale.

### Checklist

| Check Item | Passing Standard | Failing Sign |
|------------|------------------|--------------|
| Light Source Credibility | The light source is visible or motivated within the frame (window, lamp, screen) or justified by style | Light comes from an arbitrary direction with no physical basis |
| Shot Scale Motivation | Shot scale choice has narrative justification (emotional buildup -> close-up) | Random shot-scale cuts with no emotional progression |
| Composition Motivation | Subject placement reflects compositional intent (power dynamics -> off-center framing) | Defaulting to dead-center framing without considering spatial relationships |
| Color Storytelling | Color choices serve an emotional or narrative purpose (alienation -> cool blue) | Slapping on an arbitrary filter unrelated to mood or story |
| Camera Movement Motivation | Camera movement has narrative intent (encroaching tension -> dolly in) | Moving the camera just "for motion's sake" |
| Depth of Field Control | Depth of field has narrative intent (isolation -> shallow DOF) | Everything rendered in shallow DOF or everything in deep focus indiscriminately |
| Figure-to-Frame Ratio | The character's scale within the frame serves a narrative purpose | Ignoring the spatial relationship between character and environment |

---

## 6. Negative Error Case Library

### Error 1: Piling Up Adjectives

```text
❌ "Cinematic frame, super atmospheric, high-end lighting, storytelling composition, epic scene"

✅ "24mm wide-angle lens, low-angle upward tilt 15 degrees, centered figure occupying 1/8 of the frame,
   massive industrial architecture in the background, backlit silhouette rim light, out-of-focus foreground pipes,
   low-saturation cool blue palette, 2.39:1 widescreen aspect ratio"
```

### Error 2: Citing Vague Styles

```text
❌ "Nolan style, blockbuster feel"

✅ "IMAX 70mm film texture, wide-angle low angle, figure dwarfed within monumental space,
   naturalistic lighting bias, austere low-saturation palette, referencing the beach sequence in Dunkirk"
```

### Error 3: Vague Camera Movement Descriptions

```text
❌ "Camera moves slowly, sense of motion"

✅ "Dolly in, steady pace, pushing from medium shot to medium close-up over 3 seconds,
   camera tracking straight along the Z-axis, focus locked on the character's face"
```

### Error 4: Unexecutable Color Descriptions

```text
❌ "Very emotional colors, warm-cool contrast"

✅ "Subject retains warm skin tones (approx. 3200K), background pushed toward cyan-blue (approx. 5600K),
   overall low saturation (-30%), high contrast, referencing a teal-and-orange grade"
```

### Error 5: Unmotivated Lighting Without a Source

```text
❌ "Side light illuminates the character, very dramatic"

✅ "Side light originating from a window on the left side of the frame, hard light, approx. 4:1 lighting ratio,
   left half of the character's face illuminated and right half in shadow, shadows covering the right 50% of the frame"
```

### Error 6: Ignoring Shot-Scale Motivation

```text
❌ "Start with a wide shot, then cut to a close-up"

✅ "Shot 1: Extreme wide shot establishing the environment, figure occupying 1/10 of the frame, 4s
   Shot 2: Medium shot establishing the relationship between character and surroundings, 2s
   Shot 3: Medium close-up observing subtle shifts in expression, cutting in after emotional buildup
   Shot 4: Close-up capturing the micro-expression at the decisive moment, 2s"
```

### Error 7: Video Prompt Missing Camera Movement

```text
❌ "A girl standing in the rain, city neon lights, cyberpunk style"

✅ "Handheld tracking shot following behind a girl walking down a rain-soaked street at night, medium shot,
   neon signs providing backlit rim light, wet pavement reflecting colorful light, low-saturation cyan-blue dominant palette,
   4 seconds duration, subtle handheld shake for immediacy"
```

---

## 7. Aesthetics-to-Prompt Mapping Table

| Aesthetic Concept | Storyboard Keywords | Image Prompt Keywords | Video Prompt Keywords |
|-------------------|---------------------|-----------------------|-----------------------|
| Low-Angle Upward Tilt | 15-degree upward tilt, low camera position (knee height) | low angle shot, worm's-eye view | low angle, camera tilted up 15° |
| High-Angle Downward Tilt | 30-degree downward tilt, high camera position (overhead) | high angle shot, bird's-eye view | high angle, overhead crane down |
| Dutch Angle | 10-degree roll, Dutch angle | Dutch angle, canted shot | Dutch tilt, camera rolled 10° |
| Telephoto Compression | 200mm telephoto, spatial compression | 200mm telephoto, compressed perspective | telephoto lens, compressed background |
| Wide-Angle Exaggeration | 24mm wide-angle, exaggerated perspective | 24mm wide-angle, exaggerated perspective | wide-angle lens, spatial distortion |
| Shallow Depth of Field | f/1.4, shallow depth of field, blurred background | shallow depth of field, f/1.4, bokeh | shallow DOF, blurred background |
| Deep Focus | f/11, deep focus, foreground and background sharp | deep focus, f/11, deep depth of field | deep focus, everything in focus |
| Dolly In / Push In | Dolly in, steady pace, MS -> CU | (Not applicable to still images) | dolly in, slow push, medium to close-up |
| Dolly Out / Pull Back | Dolly out, steady pace, CU -> WS | (Not applicable to still images) | dolly out, pull back, close-up to wide |
| Dolly Zoom | Dolly zoom, spatial distortion | (Not applicable to still images) | dolly zoom, Vertigo effect |
| Steadicam | Steadicam follow, smooth tracking | (Not applicable to still images) | Steadicam tracking, smooth follow |
| Handheld | Handheld, subtle shake | handheld, documentary feel | handheld camera, subtle shake |
| Low-Key Lighting | Low-key lighting, 8:1 lighting ratio | low-key lighting, high contrast | low-key lighting, deep shadows |
| High-Key Lighting | High-key lighting, 1:1 lighting ratio | high-key lighting, bright even | high-key lighting, minimal shadows |
| Backlight | Backlight, rim light | backlight, rim light, silhouette | backlight, rim lighting |
| Practical Lighting | Practical light source, in-frame fixtures | practical lighting, in-scene source | practical lights, source lighting |
| Natural Light | Natural light, golden hour | natural light, golden hour | natural lighting, magic hour |
| Teal and Orange Contrast | Teal and orange color grade | teal and orange color grade | teal and orange, complementary colors |
| Low Saturation | Low saturation, desaturated | desaturated, low saturation | desaturated palette, muted colors |
| Monochromatic Palette | Monochromatic, green hue | monochromatic green palette | monochromatic, single color scheme |
| Rule of Thirds | Rule of thirds, subject on right third | rule of thirds, subject right third | rule of thirds composition |
| Symmetrical Composition | Central symmetry | symmetrical composition, centered | symmetrical framing |
| Frame Within a Frame | Frame within a frame, doorway framing | frame within frame, doorway framing | frame within frame composition |
| Negative Space | Negative space, expansive emptiness | negative space, minimal subject | negative space, vast emptiness |
| Foreground Occlusion | Foreground occlusion, layered depth | foreground occlusion, layered depth | foreground element, layered composition |
