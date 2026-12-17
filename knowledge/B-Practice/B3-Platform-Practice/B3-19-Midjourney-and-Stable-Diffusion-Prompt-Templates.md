# Midjourney and Stable Diffusion Practical Prompt Templates
> Purpose (Copy & Paste): Copy the matching prompt directly by scene type when generating images in Midjourney or Stable Diffusion; includes Midjourney general formulas, photorealistic portraits, art styles, parameter quick-reference, and Stable Diffusion quality tags and formula templates.
> Platform parameters and version snapshot as of 2026-07; defer to the official UI for current settings.
> Version Note (verified online 2026-07): Midjourney's current default version is **--v 8.1** (since 2026-06); **--niji 7** (anime, released 2026-01) is the actual latest version. Most examples in this knowledge note are written with `--v 7`, **and you can replace the example parameter with --v 8.1**.

---

## Part 1: Midjourney

## 1. Midjourney General Formulas

> You can replace `--v 7` in the examples below with the current default `--v 8.1`.

### Photorealistic Portrait Formula
```
[Age/Gender] [Physical Features] wearing [Outfit], [Action/Expression], standing in [Scene], [Lighting], [Composition], portrait photography, ultra-detailed, 8K --ar 4:5 --v 7
```

Filled Example - Corporate Headshot:
```
a young professional woman with neat ponytail wearing a navy blazer, confident smile, standing in modern office with soft window light, medium shot, corporate photography, ultra-detailed, 8K --ar 4:5 --v 7
```

Filled Example - Editorial Fashion Shoot:
```
a fashion model with dramatic makeup wearing avant-garde red dress, walking on rainy street at night, cinematic lighting, full body shot, fashion photography, 8K --ar 2:3 --v 7 --stylize 300
```

### Landscape Formula
```
[Primary Landscape/Terrain] at [Time of Day], [Foreground] with [Details], [Background], [Lighting], [Style] landscape, ultra-detailed, 8K --ar 16:9 --v 7
```

Filled Example - Sunset Mountain Range:
```
majestic mountain range at golden hour, colorful clouds in sky, misty valleys below, dramatic lighting, ultra-detailed landscape photography, 8K --ar 16:9 --v 7
```

Filled Example - Cyberpunk City:
```
futuristic cyberpunk city at night, neon signs reflecting on wet streets, flying cars between skyscrapers, atmospheric fog, cinematic perspective, ultra-detailed --ar 16:9 --v 7
```

### Product Photography Formula
```
product shot of [Product Name], [Material/Color], placed on [Surface], [Lighting], clean background, commercial product photography, ultra-detailed, 8K, sharp focus --ar [Aspect Ratio] --v 7
```

Filled Example - Minimalist Product:
```
product shot of a minimalist ceramic coffee mug, matte white finish, placed on wooden table with coffee beans, soft studio lighting, clean beige background, commercial photography, ultra-detailed --ar 1:1 --v 7
```

Filled Example - Luxury Goods:
```
luxury watch product photography, gold and leather texture, floating on dark reflective surface, dramatic side lighting, high contrast, macro shot, commercial advertising style, 8K --ar 4:5 --v 7 --stylize 200
```

### Anime Character Formula
```
[Character Description] anime style, [Action], [Scene], dramatic lighting, vibrant colors --ar 2:3 --niji 7
```

Filled Example:
```
anime warrior character with flowing hair, dynamic action pose, detailed armor, dramatic lighting, vibrant colors, full body shot, ultra-detailed --ar 2:3 --niji 7
```

### First-Person FPS Perspective
```
A photo from first person POV | while [action] through a [place] at [time] | showing hands like a FPS videogame | from the angle --ar 16:9 --style raw
```

### Cartoon Portrait
```
isolated [subject], full body, colored, cartoon portrait, bold rounded outlines, animated gifs --style raw
```

---

## 2. Midjourney Photorealistic Character Practical Templates

### Dreamlike Girl in the Forest
```
A 14 year old beautiful Chinese girl playing happily in the forest, a giant Pikachu, smiling, big eyes, princess hair, wearing a Western princess dress, lively, night, dreamlike scenes, fireflies, butterflies, dandelions, flowers and plants, colorful lights, surreal imagination, photo quality, movie lighting effects --ar 3:4 --s 600
```

### Sunlit Woman in a Meadow
```
A charming 30 year old American female, soft wavy blonde hair, crystal clear blue eyes, fair skin. She wears a light blue summer dress with floral patterns, standing in a sunny meadow, tall grass swaying gently in the breeze, a gentle smile on her face, sunlight casting a soft glow on her skin. The background is a distant mountain range and a clear blue sky with a few white clouds. Ultra detailed, photorealistic.
```

### Motorcycle at Desert Sunset
```
A 30 year old American model, long straight black hair, dark brown eyes, olive skin. She wears a stylish black leather jacket and jeans, sitting casually on a motorcycle, background is a desert highway at sunset. The sun hangs low, casting a golden glow over the scene. Every strand of hair and texture of the leather is clearly visible. Photorealistic, cinematic lighting, full body shot.
```

### Close-Up by a Rainy Window
```
A realistic close-up portrait depicting a 30 year old American female, freckled face, short red hair, piercing green eyes. She wears a cozy cream-colored sweater, holding a cup of coffee, sitting by a large window with raindrops on the glass. Background softly blurred, showing a rainy cityscape. Ultra detailed, capturing every small freckle and strand of hair.
```

### Autumn Street in New York
```
A 30 year old American female, medium-length brown hair, lightly tanned skin, hazel eyes. She stands confidently on a busy New York City street, wearing a stylish trench coat and boots, surrounded by orange and red falling autumn leaves. The city skyline is visible in the distance, soft sunlight filtering through skyscrapers. Photorealistic, ultra detailed.
```

---

## 3. Midjourney Art Style Templates

### Artist-Inspired Scenes
```
A futuristic cityscape in the style of Syd Mead
```
```
A steampunk airship in the style of Jules Verne
```
```
A whimsical forest scene in the style of Tim Burton
```
```
A surreal underwater world in the style of Salvador Dali
```
```
A magical, dreamlike world in the style of Hayao Miyazaki
```
```
A futuristic, dystopian world in the style of Blade Runner
```
```
A snowy mountain landscape with a hidden castle, in the style of Hayao Miyazaki
```
```
A cityscape with towering, interconnected treehouses, in the style of Studio Ghibli
```

### Pop Art
```
A pop art illustration of a hamburger made of pearls, diamonds, and gold
```
```
A vibrant abstract expressionist painting of the Nike swoosh logo, with bold strokes of color and movement
```

---

## 4. Midjourney Parameter Quick Reference

| Parameter | Function | Common Values |
|---|---|---|
| `--ar` | Aspect ratio | 16:9 / 9:16 / 1:1 / 4:5 / 3:4 |
| `--v` | Version | 8.1 (current default, since 2026-06) / 7 / 6.1 / niji 7 (anime) |
| `--stylize / --s` | Stylization strength | 100-250 moderate / 250-500 strongly artistic |
| `--chaos / --c` | Variation level | 0 stable / 50-80 exploratory |
| `--no` | Exclude elements | `--no text, watermark` |
| `--style raw` | Reduce Midjourney's default beautification | Good for cartoon / photorealistic styles |

---

## Part 2: Stable Diffusion

## 5. Stable Diffusion General Quality Tags

### Positive Quality Prefix
```
masterpiece, best quality, high resolution, 8k, ultra-detailed
```

### Negative Prompt (Full Version)
```
((nsfw)),sketches,(worst quality:2),(low quality:2),(normal quality:2),lowers,normal quality,((monochrome)),((grayscale)),facing away,looking away,text,error,extra digit,fewer digits,cropped,jpeg art|acts,signature,watermark,username,blurry,skin spots,acnes,skin blemishes,bad anatomy,fat,bad feet,cropped,poorly drawn hands,poorly drawn faces,mutation,deformed,tilted head,bad anatomy,bad hands,extra fingers,fewer digits,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,bad body,bad proportions,gross proportions,text,error,missing fingers,missing arms,missing legs,extra digit,extra arms,extra leg,extra foot,missing fingers
```

### Negative Prompt (Compact Version)
```
nsfw, lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, jpeg artifacts, signature, watermark, blurry, deformed
```

---

## 6. Stable Diffusion High-Key Photography Formula

```
High-key photography portrait of a [Subject/description], wearing [attire], in a [location], [pose], high exposure, soft-focus lens, bright ambient lighting, subtle shadows, high-key color palette
```

Filled Example - Gallery Girl:
```
High-key photography portrait of a young beautiful Chinese girl, wearing a flowing silk gown, in a minimalist art gallery, standing serenely eye level angle, high exposure, soft-focus lens, bright ambient lighting, subtle shadows, high-key color palette
```

Filled Example - Rooftop Bar:
```
High-key photography portrait of a super beautiful Chinese girl, wearing a shimmering sequin dress, in a chic rooftop bar, laughing, low angle, high exposure, soft-focus lens, bright ambient lighting, subtle shadows, high-key color palette
```

Filled Example - Cheongsam Fitting Room:
```
High-key photography portrait of a fashion Chinese model, wearing a red cheongsam, in the fitting room with lots of Hanfu clothes, angled from High angle, high exposure, soft-focus lens, bright ambient lighting, subtle shadows, high-key color palette
```

Parameter Settings: Base checkpoint uses the LiblibAI "Wanxiang Ultra-Realistic" model line (documented as SD 1.5 base; verify exact model name and base checkpoint on the platform page) | Sampler: Euler a | Steps: 25 | CFG: 3 | Enable After Details face restoration

---

## 7. Stable Diffusion 3D Isometric Template

```
3D isometric cute Chinese ancient style architecture, yellow in color, warm lighting night 3d, Diorama, c4d, Unreal Engine, 8k, OC renderer, blind box, best quality, cinematic lighting, chiaroscuro, detail, solid background, clean background, artistic, award winning, light color, UHD, 3d rendering, best quality
```

Use the same negative prompt (full version) as above.

---

## 8. Stable Diffusion General Formula
```
(Subject Description), (Style) style, (Lighting), (Camera Angle), masterpiece, best quality, 8k, ultra-detailed
```
