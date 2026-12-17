# Cinematic Image Prompt Skill
> Purpose (Skill): Fixed-format parameters for cinematic image prompts; drop them directly into your prompt to generate film-grade visuals.
> Note: The camera/film combinations in this note are prompt style tags rather than historical/technical specifications (for example, the Arriflex 416 is actually a Super 16mm camera that does not take 35mm film, and a "35mm TV news camera" does not exist). Copying them verbatim works fine for image generation, but exercise caution if citing them as factual knowledge.
> Role: This note serves as the master reference table for cinematic parameters — the Camera/Style fields in B1 storyboard templates and B3 image templates treat this note as the single source of truth.

## How to Use

Choose the parameter combinations you need and place them into the corresponding slots of the seven-field structure. The core of a cinematic prompt lies in: specific camera/lens hardware + lighting description + color grading control + texture tags. Simply adding the word `cinematic` is never enough.

---

## Fixed Cinematic Parameter Tables

### Camera & Film Stock Parameters (For the Camera Field)

Choose a gear combination based on the "cinematic era" look you want:

#### Modern Digital Cinema Cameras
```
shot on Arri Alexa 65, Panavision Ultra Vista anamorphic lens, 8K, cinematic color grading
```
Effect: Flagship cinema look, accurate color rendition, widescreen presence; suitable for all modern film styles

```
shot on RED V-Raptor XL, Cooke S7/i Full Frame Plus lens, 8K, REDWideGamutRGB color space
```
Effect: High dynamic range; ideal for high-contrast, night, and cyberpunk scenes

```
shot on Sony Venice 2, Zeiss Supreme Prime lens, 8K, dual native ISO, S-Cinetone color
```
Effect: Excellent skin-tone reproduction; ideal for character-driven cinematic scenes

#### Classic Film Stock Emulation
```
shot on 35mm Kodak Vision3 500T film stock, Arriflex 416 camera, tungsten balanced, warm grain
```
Effect: Classic motion-picture film texture with warm-toned grain; ideal for 1970s-1990s nostalgic styles

```
shot on 16mm Kodak Vision3 250D film stock, Bolex camera, daylight balanced, heavy grain
```
Effect: Coarse-grain indie cinema feel; ideal for documentary, low-budget, or arthouse styles

```
shot on 65mm IMAX film stock, Panavision System 65 camera, ultra-wide format, immense detail
```
Effect: Ultra-large-format immersion; ideal for epics, nature, and space scenes

#### Vintage TV / Archival Broadcast Emulation
```
shot on 35mm TV news camera, vintage 1970s broadcast lens, CCD sensor look, interlaced scan lines, warm faded color
```
Effect: 1970s-1980s television news texture; ideal for retro, nostalgic, or mockumentary styles

---

### Lens Parameters (For the Camera Field)

Choose a lens based on the visual characteristics you want:

| Lens Type | Visual Effect | Prompt Parameter Syntax |
|-----------|---------------|-------------------------|
| Anamorphic | Classic widescreen cinema look, horizontal streak flares | `anamorphic lens, 2.39:1 aspect ratio, horizontal lens flare` |
| Spherical | Realistic, distortion-free, crisp and sharp | `spherical lens, sharp focus, no distortion` |
| Telephoto Compression | Spatial compression, enlarged and pulled-in background | `200mm telephoto lens, compressed perspective, thin depth of field` |
| Wide-Angle Perspective | Deep spatial depth, exaggerated perspective | `18mm wide-angle lens, deep perspective, barrel distortion at edges` |
| Macro Lens | Extreme detail, razor-thin depth of field | `100mm macro lens, extreme close-up, paper-thin depth of field` |
| Vintage Uncoated Lens | Lens flare/chromatic aberration/vignetting/soft edges | `vintage uncoated lens, heavy vignetting, chromatic aberration, soft corners` |

---

### Color Grade Parameters (For the Style Field)

Color grading is the soul of a cinematic look. Choose a palette combination based on the mood you want:

#### Teal & Orange (The Most Classic Cinema Color Grade)
```
teal and orange color grade, skin tones warm orange, shadows cool teal, complementary contrast
```
Best for: action films, adventure films, Hollywood blockbusters

#### Desaturated Cold
```
desaturated color grade, cool blue-grey tones, muted greens, low saturation, cold atmosphere
```
Best for: sci-fi, thrillers, war films, dystopian stories

#### Warm Golden
```
warm golden color grade, honey-toned highlights, amber shadows, rich warm palette
```
Best for: nostalgia films, romance, westerns, family dramas

#### Bleach Bypass
```
bleach bypass look, high contrast desaturated, crushed blacks, metallic sheen on highlights
```
Best for: war films (such as *Saving Private Ryan*), gritty realistic contemporary dramas

#### Cross-Processed
```
cross-processed color shift, green shadows, yellow highlights, unnatural color cast, nostalgic
```
Best for: indie films, music videos, experimental art cinema

#### Day for Night
```
day-for-night look, deep blue cast over daylight scene, darkened exposure, moonlit illusion
```
Best for: night-scene emulation, low-budget night shoots, suspense films

---

### Texture Tags (For the Camera Field)

A cinematic image must have physical texture and must not look "too clean":

```
film grain, subtle noise texture, natural skin texture, visible pores, micro-contrast, cinematic sharpness, slight halation on highlights
```

Adjust according to style:
- Realistic cinema: keep `film grain` + `natural skin texture` + `micro-contrast`
- Dreamy / romantic: remove grain, add `soft glow` + `halation`
- Raw / gritty expressive: increase grain, add `heavy noise` + `soft focus areas`

---

## Complete Cinematic Prompt Assembly Examples

### Example 1: Modern Action Film

```
a muscular man in tactical gear sprinting through a narrow alley, 
leaping over a concrete barrier, intense determined expression, 
rain-soaked urban alley at night, concrete walls with graffiti, fire escape stairs, puddles splashing, 
harsh rim lighting from overhead neon signs in blue and orange, wet reflective surfaces, 
medium wide shot, tracking shot following alongside, shallow depth of field, 
teal and orange color grade, high contrast gritty action, 
shot on Arri Alexa 65, Panavision anamorphic lens, 8K, film grain, cinematic sharpness
```

### Example 2: 1970s Nostalgic Road Movie

```
a woman in a floral maxi dress standing at a desert gas station, 
looking back over her shoulder with a wistful expression, wind blowing her hair, 
vast American Southwest desert, a single retro gas pump, faded sign, dusty road stretching to horizon, 
warm golden hour sunlight from behind, long shadows, dust particles floating in air, 
medium full shot, eye level, 2.39:1 aspect ratio framing, 
warm golden color grade, 1970s road movie aesthetic, 
shot on 35mm Kodak Vision3 500T, vintage anamorphic lens, warm grain, slight vignetting
```

### Example 3: Sci-Fi Suspense

```
an astronaut floating alone inside a dark spacecraft corridor, 
reaching toward a flickering control panel, face half illuminated by screen glow, 
interior of abandoned space station, floating debris, emergency lights pulsing red, 
cold blue light from distant window contrasting with warm amber control panel glow, single source lighting, 
medium shot, slow dolly backward, wide angle perspective showing corridor depth, 
desaturated cold sci-fi tone, deep shadows, sterile metallic atmosphere, 
shot on Sony Venice 2, 18mm wide-angle, 8K, subtle blue shift, film grain, micro-contrast
```

---

## Cinematic Prompt Pitfalls to Avoid

| Common Mistake | Correct Approach |
|----------------|------------------|
| Writing only `cinematic` | Specify concrete camera + lens + color grade |
| Mixing multiple styles at once | Choose only one dominant cinematic style |
| Forgetting light direction | Always specify a clear light source direction and quality |
| Image looks too clean (no grain) | Add `film grain` or texture appropriate to the style |
| No depth-of-field control | Explicitly specify `shallow` or `deep depth of field` |
| Missing lens or shot scale | Include at least one `shot size` and one camera parameter |
