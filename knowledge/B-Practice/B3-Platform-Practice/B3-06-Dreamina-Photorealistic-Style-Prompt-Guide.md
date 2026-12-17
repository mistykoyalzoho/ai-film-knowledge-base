# Dreamina Photorealistic Style Prompt Guide
> Purpose (Photorealistic Style): Photorealism keyword bank, lighting rules, real control settings, and post-production finishing.
> ✅ Verified & Corrected (2026-07-05): Fabricated numeric parameters in Section 3 (`dynamic_focus`, `style_strength`, etc.) have been removed; the reliable core of this note is its English photorealism keyword bank and lighting rules.

---

## 1. Photorealism Keyword Bank

### 1.1 Skin Texture Keywords

Core keyword combinations for achieving believable skin rendering:

**Baseline Skin Description**:
```
natural skin texture, visible pores, subtle skin imperfections,
skin micro-details, realistic skin tone, natural skin undertones
```

**Advanced Skin Qualities**:
```
# Youthful skin (smooth yet detailed)
smooth yet detailed skin, subtle peach fuzz, natural glow,
visible skin grain, delicate pore texture

# Mature skin (natural signs of age)
fine laugh lines around eyes, natural skin texture with slight wrinkles,
subtle age spots, realistic skin porosity, natural facial asymmetry

# Specific skin conditions
morning dew on skin, slight perspiration glistening, goosebumps,
wind-blown flushed cheeks, sun-kissed skin with natural tan lines
```

**Skin Keywords to Avoid** (these trigger a plastic look):
```
# Avoid
perfect skin, flawless skin, smooth as porcelain, plastic skin,
airbrushed skin, retouched skin, CGI skin
```

### 1.2 Lighting Keywords

**Baseline Lighting Terms**:
```
natural lighting, soft lighting, hard lighting, ambient light,
directional light, diffuse light, specular highlights, subsurface scattering
```

**Advanced Lighting Keywords**:
```
# Volumetric light
volumetric lighting, god rays, light shafts through window,
atmospheric haze with light scattering, Tyndall effect

# Reflection & refraction
caustic light patterns, reflective wet surfaces, light bouncing off walls,
subsurface scattering on skin, iridescent reflections

# Shadow detail
soft gradient shadows, contact shadows, ambient occlusion,
deep natural shadows, dappled shadow patterns through foliage
```

### 1.3 Material Texture Keywords

Photorealistic descriptors across surface categories:

**Metal**:
```
brushed metal texture, polished chrome reflection, oxidized copper surface,
tarnished silver, brushed aluminum, cast iron with natural patina
```

**Fabrics**:
```
visible fabric weave, linen texture, silk sheen and draping,
wool knit pattern, cotton wrinkles, leather grain texture
```

**Food**:
```
steam rising from hot food, glistening sauce, crispy golden crust,
fresh salad with water droplets, melted cheese pull, flaky pastry layers
```

**Natural Surfaces**:
```
rough bark texture, wet stone surface with puddles,
dry cracked earth, mossy rocks, weathered wood grain, sandy texture
```

### 1.4 Environmental Atmosphere Keywords

```
# Interior atmosphere
lived-in space, natural clutter, warm ambient light, dust particles in light beam,
cozy interior with personal items, books on shelf, coffee mug on table

# Exterior atmosphere
natural haze at golden hour, lens fog from breath in cold,
rain droplets on lens, natural wind movement on leaves,
atmospheric perspective with distant haze
```

### 1.5 Lens & Film Stock Keywords

```
# Photographic rendering
shallow depth of field, bokeh, lens flare, chromatic aberration,
anamorphic lens distortion, vignette, film grain

# Film emulation
Kodak Portra 400 film look, Fuji Velvia saturation, Ilford HP5 black and white,
Cinestill 800T tungsten film, natural film grain texture, slight halation around highlights

# 35mm photographic feel
shot on 35mm film, Leica Summilux 50mm f/1.4 rendering,
natural field curvature, organic bokeh, slight barrel distortion at edges
```

---

## 2. Lighting Rules

### 2.1 Three-Point Lighting

The foundational lighting setup for photorealistic video. Structure three-point lighting in prompts as follows:

```
# Standard three-point lighting prompt template
[key light description], [fill light description], [backlight/rim light description]
```

**Key Light**: Primary light source determining overall brightness and direction.

```
# Frontal key light
soft key light from camera position, even illumination

# Side key light (classic Rembrandt lighting)
Rembrandt lighting, key light from 45 degrees camera left,
creating a triangle of light on the cheek, deep shadows on the other side

# Overhead key light
top-down key light, overhead lighting, butterfly/paramount lighting,
casting subtle shadows under nose and chin
```

**Fill Light**: Lifts shadow detail and controls contrast ratio.

```
# Weak fill (high contrast)
minimal fill light, high contrast ratio, dramatic shadow areas

# Strong fill (low contrast, soft and even)
strong fill light, low contrast, flat even lighting, beauty lighting

# Natural fill
ambient fill from window reflection, natural bounce light from white wall
```

**Back Light / Rim Light**: Illuminates the subject from behind to trace an edge contour.

```
# Natural rim light
golden rim light from behind, hair light, separating subject from background,
warm backlight creating a subtle glow around edges

# Intense rim light (high-energy look)
intense rim light from behind, dramatic backlight, strong edge highlight,
subject silhouetted slightly with bright edge outline
```

### 2.2 Natural Light Simulation

**Golden Hour**:
```
golden hour sunlight, warm amber light at 30 degree angle,
long shadows stretching across the ground, warm orange tones on skin,
soft diffused quality with visible sun flare near horizon
```

**Blue Hour**:
```
blue hour twilight, cool blue ambient light, sky gradient from deep blue to warm orange at horizon,
street lights beginning to glow, soft diffused overall illumination
```

**Overcast / Soft Light**:
```
overcast sky providing even diffused lighting, no harsh shadows,
soft flat light wrapping around the subject, muted contrast,
neutral color temperature
```

**Interior Natural Window Light**:
```
natural window light streaming from the left side,
soft diffused sunlight through sheer curtains, light falls across the room,
gentle shadows on the opposite wall
```

**Harsh Direct Sunlight**:
```
harsh direct sunlight from above, strong defined shadows,
high contrast between lit and shadow areas, specular highlights on shiny surfaces,
heat haze effect in distance
```

### 2.3 Photorealistic Scene Lighting Presets

| Scene | Lighting Setup | Prompt Example |
|------|----------|------------|
| Indoor interview | Soft three-point lighting | soft key light from upper left, gentle fill from right, subtle hair light from behind |
| Outdoor portrait | Golden hour side light | golden hour side lighting from camera left, natural warm rim light, soft shadows |
| Coffee shop | Natural window light | window light from the left, warm ambient interior light, subtle reflections |
| Night street | Neon + ambient practicals | neon blue and pink light reflecting on wet ground, street lamp warm glow from above |
| Studio | Professional studio lighting | softbox key light from 45 degrees, white reflector fill, clean gradient background |

---

## 3. Control Settings Recommendations

> (Numeric parameters previously listed in Section 3 — `dynamic_focus`, `style_strength`, `motion_physics_enhance`, `texture_detail_level` — were fabricated and do not exist in the Dreamina interface, so they have been removed. For Dreamina's actual adjustable video controls, see B3-04 *Dreamina AIGC Production Workflow Guide*: camera movement direction + 3 amplitude levels, camera speed, first/last-frame fidelity weight, duration (4-15s) / resolution / aspect ratio; for canonical multimodal reference asset specs, see B3-09.)

### 3.1 How to Actually Control Photorealism in Dreamina

Dreamina has no sliders for "dynamic focus percentage" or "stylization strength." Photorealism is achieved through **natural-language prompts + reference images**, not fake parameter sliders:

- **Reduce motion amplitude**: Choose small camera movement amplitude and slow camera speed to prevent facial distortion during motion.
- **Anchor the style**: Explicitly specify `"photorealistic photography"`, `"documentary texture"`, and `"cinematic color"` in the prompt, and upload a photorealistic style reference image via multimodal reference.
- **Photorealism keywords**: Pull directly from Section 1's photorealism keyword bank (skin texture, lighting, materials, film stock) — this is the genuinely reliable, copy-ready core of this note.
- **First/last-frame fidelity weight**: In image-to-video mode, select "Optimize" or "Ultra Optimize" to preserve the texture fidelity of the opening frame.

---

## 4. Post-Production Finishing Techniques

### 4.1 Unified Color Grading

The core rule of photorealistic post-grading is restraint — subtle calibration rather than heavy stylization.

**Baseline Grading Order**:
1. White balance correction (keep skin tones natural)
2. Exposure fine-tuning (no clipped highlights, clean detail in shadows)
3. Contrast adjustment (medium contrast works best for realism)
4. Saturation trim (slightly reduce global saturation by 5%-10% for a filmic look)
5. Skin-tone protection (isolate and preserve natural skin luminance and hue)

**Recommended LUT Setups**:
```
# Daylight exterior
Base LUT: Kodak Vision3 200T
Tweaks: Contrast +5, Color Temperature +200K (slightly warmer)

# Interior scene
Base LUT: ARRI LogC to Rec.709
Tweaks: Shadows warm +3, Highlights cool -2

# Night exterior
Base LUT: Kodak Vision3 500T
Tweaks: Lift shadows +8, Blue channel -5
```

### 4.2 Image Enhancement

**Sharpening**:
- Apply subtle sharpening only to character faces (USM: Amount 40%, Radius 0.5px)
- Keep backgrounds softly out of focus (never sharpen globally)
- Apply gentle luminance denoising after sharpening (Noise Reduction: Luminance 8-12)

**Film Grain Overlay**:
```
Recommended subtle film grain for photorealistic video:
- Grain size: 0.8-1.2px
- Grain intensity: 5%-12%
- Grain distribution: Gaussian (non-uniform)
- Apply mainly to midtones (roll off grain in highlights and deep shadows)
```

### 4.3 Audio Finishing

Audio is a major pillar of perceived realism in photorealistic video:

**Room Tone & Ambience**:
- Interior: HVAC hum, distant traffic, subtle footstep reflections
- Exterior: Wind, birdsong, distant street traffic bed
- Spatialization: Match reverb decay to the visible room size

**Foley Effects**:
- Cloth rustle (whenever characters move)
- Footsteps (matched to the exact floor material)
- Prop interactions (opening doors, setting down cups, turning pages)

---

## 5. Image-to-Video Photorealism Techniques

### 5.1 Input Reference Image Preparation

**Photorealistic Reference Image Requirements**:

| Dimension | Requirement | Reason |
|------|------|------|
| Resolution | 1280x720 minimum, 1920x1080 recommended | Preserves output sharpness |
| Style | Must be photorealistic photography | Style mismatch causes the model to drift between photo and illustration |
| Lighting | Clear light direction and shadows | Maintains consistent lighting across generated motion |
| Composition | Clear negative space in the direction of motion | Leaves room for camera and subject movement |
| Wardrobe / Props | Crisp, legible details | Details carry over more stably into generated video |

**High-Quality Photorealistic Reference Generation Prompts**:
```
# Portrait reference image
portrait photography of [subject description], [wardrobe description],
shot with Canon EOS R5, 85mm f/1.4 lens, natural lighting,
RAW photo, ultra high resolution, photorealistic,
8K, detailed skin texture, catch light in eyes

# Environment reference image
photograph of [scene description], [time of day], [weather],
shot with Sony A7R IV, wide angle 24mm lens,
golden hour, natural lighting, architectural photography,
RAW photo, 8K, extremely detailed
```

### 5.2 Image-to-Video Photorealism Setup

**Recommended Setup** (real Dreamina controls; previously listed `dynamic_focus` / `style_strength` values were fabricated):
```
Mode: Image-to-Video
First/Last-Frame Weight: Ultra Optimize (keep high for realism to lock reference texture)
Camera Amplitude: Low (minimizes facial/structural warping)
Camera Speed: Slow
Duration: 4-6 seconds
Realism Driver: English photorealism keyword bank (Section 1) + photorealistic reference upload
```

### 5.3 Prompt Writing Rules for Image-to-Video

**Relationship Between Prompt and Reference Image**:
- Describe what is **not yet in the reference image but needs to happen** (primarily motion and temporal change)
- Mention elements already visible in the reference image (wardrobe, setting, lighting) only briefly
- Focus on: physical motion, facial expression shifts, light changes, and camera movement

**Example**:

Reference image: A photorealistic photograph of a woman in a beige trench coat standing outside a cafe doorway.

Corresponding prompt:
```
she slowly turns her head to look over her shoulder with a gentle curious expression,
wind gently moves her hair and coat hem,
warm afternoon sunlight shifts slightly as clouds pass,
slow dolly in, shallow depth of field,
cinematic, natural movement, realistic
```

Note: Do not re-describe her clothing or the cafe facade (both are already fixed by the reference image); concentrate purely on action and change.

### 5.4 Common Photorealism Issues & Fixes

| Issue | Root Cause | Solution |
|------|------|----------|
| Facial distortion | Excessive camera movement amplitude | Switch to low amplitude + slow speed; simplify facial motion phrasing |
| Plastic-looking skin | Missing tactile skin texture keywords | Add `natural skin texture, visible pores`; exclude `plastic skin` |
| Unnatural motion | Overly complex action description | Simplify to one subtle human gesture paired with one camera move |
| Inconsistent lighting | Prompt lighting contradicts reference image | Match prompt light direction and color temperature to the reference image |
| Background artifacts | High camera amplitude + cluttered background | Reduce movement amplitude or use a cleaner background reference |
| Wardrobe drift | First/last-frame fidelity weight too low | Raise fidelity weight to "Ultra Optimize" |

### 5.5 Multi-Shot Continuity Checklist

**Cross-Shot Photorealism Consistency Checklist**:
```
[ ] All shots share the same base grading LUT
[ ] Same character retains identical wardrobe and hairstyle
[ ] Color temperature drift between adjacent shots stays within 200K
[ ] Camera movement direction stays coherent (left-to-left, push-to-pull)
[ ] Time of day and weather remain narratively consistent
[ ] Camera movement amplitude and speed tiers stay comparable across adjacent shots
[ ] Ambient sound bed bridges smoothly across cuts
```

---

## 6. Photorealism Prompt Quick Reference

### 6.1 Scene Quick Reference

```
# Coffee shop interior
interior of a cozy coffee shop, wooden tables, warm pendant lights,
exposed brick wall, coffee machine steam, natural light from large windows,
photographed with 35mm lens, f/2.0, warm color temperature

# City street
busy city street during golden hour, modern buildings lining both sides,
pedestrians walking, long shadows, warm directional sunlight,
slight atmospheric haze, photographed from eye level, 50mm lens

# Natural landscape
vast mountain landscape at blue hour, snow-capped peaks,
alpine meadow in foreground with wildflowers, dramatic sky gradient,
deep blue to warm orange, photographed with wide angle 16mm lens

# Modern office
modern open-plan office space, glass partitions, standing desks,
large windows with city view, cool LED lighting, minimal decor,
photographed from a low angle, 24mm wide angle
```

### 6.2 Portrait Quick Reference

```
# Business portrait
professional headshot of a man in his 30s, short neat hair, clean shaven,
wearing a navy blue tailored suit with white shirt,
Rembrandt lighting, dark grey background,
shot with 85mm f/1.8, shallow DOF, catch light in eyes

# Lifestyle portrait
candid portrait of a woman laughing naturally, messy bun hairstyle,
wearing an oversized cream sweater, sitting cross-legged on a sofa,
soft natural window light from the right, indoor plants in background,
shot with 50mm f/1.4, warm tones, film grain

# Outdoor athletic portrait
action portrait of a young man jogging in the park, athletic build,
wearing dark running gear, sweat glistening on forehead,
overcast even lighting, trees and path in background,
shot with 70-200mm at 200mm, panning motion blur on background
```
