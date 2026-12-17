# Portrait Prompt Templates
> Purpose (Template): 5 portrait style templates. Choose a style and fill in the specific details to generate a complete English prompt.
> Equipment Note: Camera, lens, and film stock models used in these examples (such as Arri Alexa, Phase One, Leica M11, Sony A7R V, and Kodak Portra) serve as prompt **style tags** to evoke corresponding tonal qualities, not equipment recommendations or actual shoot setups.

## How to Use

Choose the desired portrait style template and replace the `[ ]` placeholders with your specific details. The generated prompts can be used directly in AI image generation tools. All prompts follow the seven-field format (see *Roles and Seven-Field Definitions* in `B2-Prompt-Engineering`).

---

## Template 1: Cinematic Portrait

Best for: Film character concepts, poster characters, emotive portraits

```
[Subject: age, gender, ethnicity, hair, facial features, expression], 
[Action: pose, gaze direction, body language], 
[Environment: setting description, background details], 
[Lighting: light direction, quality, color temperature], 
[Composition: shot size, angle, depth of field], 
[Style: genre aesthetic, mood], 
[Camera/Quality: camera, lens, resolution, grading]
```

Filled Example:

```
a man in his 40s with short grey-streaked hair and a thin scar across his left eyebrow, intense brooding expression, 
standing with hands in pockets looking slightly to the left, 
narrow alley between brick buildings at dusk, steam rising from ground-level vents, 
dramatic Rembrandt lighting from the right, warm golden tones mixing with cool blue shadows, 
medium close-up, eye level, shallow depth of field, brick wall blurred behind, 
neo-noir cinematic, melancholic and gritty, 
shot on Arri Alexa 65, 85mm lens, 8K, desaturated teal-orange color grade, subtle film grain
```

Placeholder Guidelines:
- `Subject` must include age, hairstyle, facial features, and expression.
- For `Lighting`, consult the light source quick reference to select the appropriate light position (see *Light Direction Reference* in `B2-Prompt-Engineering`).
- For `Camera/Quality`, specifying an exact camera model yields better results.

---

## Template 2: Commercial Fashion Portrait

Best for: Brand endorsements, fashion editorials, social media avatars, magazine covers

```
[Subject: age, gender, ethnicity, hair style, makeup, outfit brand/designer], 
[Action: pose, expression, attitude], 
[Environment: studio or location, backdrop color/texture], 
[Lighting: studio setup, modifier type, evenness], 
[Composition: shot size, angle, framing style], 
[Style: fashion aesthetic, era/vibe], 
[Camera/Quality: camera, lens, commercial quality tags]
```

Filled Example:

```
a young East Asian woman in her mid-20s with sleek bob-cut black hair, dewy glowing skin, wearing a cream white oversized blazer and gold statement earrings, 
looking directly at camera with a confident slight smile, chin slightly raised, 
clean white seamless backdrop, subtle shadow beneath feet, 
even butterfly lighting with large softbox, soft fill from both sides, neutral white with hint of warmth, 
medium close-up, straight-on angle, centered composition, razor-sharp focus, 
high-end fashion editorial, modern minimalist luxury, 
shot on Phase One IQ4 150MP, 110mm f/2.8 Schneider lens, commercial retouched skin, 8K ultra-crisp
```

Placeholder Guidelines:
- `Subject` wardrobe and makeup should specify a distinct brand or designer aesthetic.
- For `Lighting`, prioritize butterfly lighting or soft frontal lighting for commercial portraits.
- For `Style`, do not mix incompatible eras (e.g., avoid combining retro 80s and minimalist modern in the same prompt).

---

## Template 3: Environmental Portrait

Best for: Professional profiles, lifestyle photography, narrative portraits, travel photography

```
[Subject: age, gender, appearance, clothing suited to environment], 
[Action: doing something natural to the environment, expression], 
[Environment: detailed location with specific elements and atmosphere], 
[Lighting: natural or available light description, time of day], 
[Composition: shot size, how subject relates to environment, leading lines], 
[Style: lifestyle/documentary aesthetic], 
[Camera/Quality: camera, lens, film stock or digital style]
```

Filled Example:

```
an elderly Japanese man in his 70s wearing a dark blue work apron and round spectacles, 
carefully arranging a bonsai tree on a wooden stand, focused and calm expression, 
traditional Japanese workshop interior, wooden shelves filled with ceramic pots and pruning tools, morning light streaming through paper shoji screens, 
soft natural window light from the left, warm golden morning glow, gentle shadows, 
medium shot, rule of thirds with subject on left third, workshop depth receding to the right, 
lifestyle documentary, warm nostalgic Japanese aesthetic, 
shot on Leica M11, 50mm Summilux, natural color palette, subtle film grain
```

Placeholder Guidelines:
- `Subject` clothing must match the `Environment` (e.g., an apron for a chef, a white coat for a doctor).
- `Environment` must include concrete details and props rather than generic descriptions like `a room`.
- For `Lighting`, prioritize natural or available light (`window light` / `golden hour` / `ambient`).

---

## Template 4: Low-Key Fine Art Portrait

Best for: Emotional expression, creative posters, musician promo shots, conceptual portraits

```
[Subject: appearance, distinctive features, expression conveying emotion], 
[Action: pose suggesting inner state, body tension or relaxation], 
[Environment: minimal or abstract dark background], 
[Lighting: single source dramatic lighting, strong contrast], 
[Composition: shot size, negative space usage, cropping], 
[Style: art photography aesthetic, mood descriptor], 
[Camera/Quality: camera, lens, post-processing style]
```

Filled Example:

```
a young woman with shaved head and intricate geometric tattoos on her scalp, lips slightly parted, eyes looking upward with a haunting expression, 
head tilted back, hands loosely at sides, 
pitch black background with faint smoke wisps, 
single overhead spotlight creating a cone of light, deep shadows engulfing the body, high contrast, 
close-up, centered, dark negative space surrounding the illuminated face, 
fine art portrait, dark and haunting, ethereal yet unsettling, 
shot on Sony A7R V, 85mm f/1.4 GM, high contrast black and white conversion, deep shadows crushed, 8K
```

Placeholder Guidelines:
- `Subject` features should be distinct and recognizable (tattoos, scars, unique hairstyles, etc.).
- For `Lighting`, use a single key light with no fill light to preserve strong contrast.
- Keep the `Environment` minimal or pure black so the subject remains the sole focal point.

---

## Template 5: Vintage Portrait

Best for: Retro-styled projects, nostalgia themes, period-specific recreations

```
[Subject: appearance styled to specific era, hair, makeup, outfit], 
[Action: period-appropriate pose and expression], 
[Environment: era-accurate setting or period studio backdrop], 
[Lighting: period-appropriate light quality and color], 
[Composition: shot size, era-typical framing], 
[Style: specific decade aesthetic, film stock reference], 
[Camera/Quality: vintage camera simulation or actual film stock tag]
```

Filled Example:

```
a woman in her late 20s with victory roll curls and bold red lipstick, wearing a 1940s navy blue A-line dress with white collar, 
sitting with hands clasped on lap, poised elegant smile looking at camera, 
vintage studio with draped velvet curtain backdrop in deep burgundy, ornate brass frame visible at edge, 
soft warm tungsten light with gentle butterfly shadow under nose, golden amber tones, 
medium close-up, centered formal pose, slightly low angle, 
1940s Hollywood glamour, pin-up elegance, 
Kodak Portra 400 film stock, medium format simulation, natural skin tones, warm grain
```

Placeholder Guidelines:
- All elements must stay consistent with the same era (wardrobe, hair, makeup, setting, and light color temperature).
- `Style` should specify an exact era or decade (such as `1970s`, `Victorian era`, or `1920s flapper`).
- `Camera/Quality` should use film stock tags (such as `Kodak Portra 400`, `Fuji Pro 400H`, or `Ilford HP5`) to reinforce the vintage look.
