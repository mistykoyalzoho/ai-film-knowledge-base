# AI Film Color Translation
> Purpose (AI Translation): Rules for translating color into storyboard/image/video prompts + the Eight-Element Method + zone/character color syntax + effective vs. ineffective term comparison tables + platform adaptation. Consult this note whenever converting color knowledge into AI prompts. For general AI translation rules, see B2-14 *Film Aesthetics AI Translation Rules*; for reusable templates, see B2-15 *Reusable Prompt Expression Library*; before outputting prompts, run a self-check against the release gate in B2-17 *Color Prompt Anti-Pattern Cases*.

>
> Throughout this note, follow the Eight-Element Method: "Main Color + Secondary Color + Accent Color + Saturation + Warm/Cool + Light Source + Contrast/Lighting Ratio + Zoning". Writing only a director's name or a style label without concrete color parameters is always invalid syntax (see B2-17 *Color Prompt Anti-Pattern Cases*).

---

## I. Color Storyboard Writing Rules

The color specification in a storyboard description must be structured around the following eight elements. Missing even one element makes the look non-reproducible; missing both Light Source and Contrast/Lighting Ratio makes it impossible to determine the tonality.

### 1.1 Eight-Element Standard Structure

| Element | Meaning | Example Values | Required |
|---------|---------|----------------|----------|
| Main | The color occupying the largest area of the frame and defining the overall palette | Amber orange / steel blue / desaturated olive green | Yes |
| Secondary | The second-largest color area, forming contrast or harmony with the main color | Cool teal / ash white / dark crimson | Yes |
| Accent | A small-area color with high visual weight that guides the viewer's eye | Warning red / neon magenta / gold-leaf yellow | No (include if present) |
| Saturation | Vividness of the main and secondary colors | Low / medium / high saturation + level reference (e.g., low overall, medium-high on skin tones) | Yes |
| Warm/Cool | Overall color temperature bias and zone-by-zone warm/cool distribution | Warm tone / cool tone / warm-cool contrast (warm foreground + cool background) | Yes |
| Light Source | Where the light comes from and what kind of light it is | Single overhead source / natural diffused window light / multiple neon practicals / single warm candle point | Yes |
| Contrast/Lighting Ratio | Luminance difference between highlights and shadows | High contrast (8:1 or higher) / medium contrast (4:1) / low contrast (2:1) | Yes |
| Zoning | Which colors occupy the foreground, midground, and background | Desaturated warm orange foreground, saturated cool teal midground, deep blue near-black background | Yes |

### 1.2 Standard Template for Storyboard Color Description

> [Shot #] Shot Scale / Camera Angle | Main: __, Secondary: __, Accent: __ | Saturation: __ | Warm/Cool: __ | Light Source: __ | Contrast Ratio: __ | Zoning: Foreground __, Midground __, Background __ | Color Narrative Function: __

### 1.3 Standard Examples (Use as Revision Benchmark)

- Example A (Passing): "Medium Close-Up / Eye-Level | Main: desaturated amber orange, Secondary: cool teal-gray, Accent: a single red lamp on the wall | Saturation: low overall, medium saturation on skin tones | Warm/Cool: warm foreground, cool background | Light Source: single natural diffused light from a window on the right | Contrast Ratio: high contrast, approx. 8:1 | Zoning: warm orange sidelight on foreground subject, cool teal midground wall, deep blue near-black background | Color Narrative Function: opposition between warm memory and cold reality"
- Example B (Failing): "Medium close-up, cinematic color, Zhang Yimou style" — missing all eight elements, impossible to reproduce; classified as an anti-pattern case.

---

## II. Color Image Prompt Writing (Effective vs. Ineffective Terms)

AI image models (Midjourney / SD / Dreamina / Kling Image) suffer from heavy boilerplate around "hue / saturation / contrast / warm-cool / color temperature / color grade style". The tables below provide actionable effective terms organized by color dimension.

### 2.1 Hue

| Ineffective Phrasing | Why It Fails | Effective Phrasing (Actionable) |
|----------------------|--------------|---------------------------------|
| Cinematic color tone | Every film has a color tone; gives no direction | Single dominant color + secondary color: `dominant amber orange with cool teal shadows` |
| Sophisticated palette | "Sophisticated" carries no color meaning | Muted complementary colors: `muted complementary palette, desaturated teal and burnt orange` |
| Textured colors | Specifies no concrete hue | `monochromatic steel blue with 10% warm amber accent` |

### 2.2 Saturation

| Ineffective Phrasing | Why It Fails | Effective Phrasing |
|----------------------|--------------|--------------------|
| Rich colors | Gives no saturation direction | `low saturation overall, high saturation only on skin tone` |
| Vivid and pretty | Non-technical phrasing | `heavily desaturated, nearly monochrome, only accent red is vivid` |
| High-end gray | Does not specify luminance or contrast | `desaturated mid-gray palette, low contrast, crushed blacks` |

### 2.3 Contrast

| Ineffective Phrasing | Why It Fails | Effective Phrasing |
|----------------------|--------------|--------------------|
| Great depth / layered | Does not specify highlight-to-shadow relationship | `high lighting contrast 8:1, deep shadows, bright key light` |
| Blockbuster contrast | No numeric or visual reference | `bleach bypass look: high contrast, retained silver, low saturation` |
| Strong visual impact | No lighting or shadow parameters | `strong chiaroscuro, single source hard light, deep negative fill` |

### 2.4 Warm/Cool

| Ineffective Phrasing | Why It Fails | Effective Phrasing |
|----------------------|--------------|--------------------|
| Cold atmosphere | Does not specify spatial zoning | `warm foreground subject under tungsten key, cool blue ambient background` |
| Cozy and warm | No Kelvin temperature value | `3200K warm key light vs 5600K cool fill, split tone` |
| Warm-cool contrast | No intensity or placement | `warm/cool split grade, shadows pushed teal, highlights pushed amber` |

### 2.5 Color Temperature

| Ineffective Phrasing | Why It Fails | Effective Phrasing |
|----------------------|--------------|--------------------|
| Looks like dusk | Gives no color temperature or sun angle | `golden hour 2800K, low angle warm directional sun, long warm shadows` |
| Looks like night | Night scenes have many different color temperatures | `moonlit night, 7000K cool blue ambient, single 2200K sodium street lamp` |
| Indoor lighting | Too many conflicting interior light types | `interior practical lighting, 2700K incandescent bulbs mixed with daylight window spill` |

### 2.6 Grade Style

| Ineffective Phrasing | Why It Fails | Effective Phrasing |
|----------------------|--------------|--------------------|
| Christopher Nolan style | A style name does not equal parameters | `cool desaturated naturalistic grade, low saturation, teal-amber split, filmic halation` |
| Wes Anderson colors | Must specify pastel palette + symmetry | `pastel symmetrical palette, high key even lighting, muted pink/mustard/cyan, flat contrast` |
| Cyberpunk colors | Must specify light-source spatial logic | `neon-lit wet street, magenta and cyan practical neon as only sources, deep shadows, haze, reflective surfaces` |

> Note: For the color-grade dimension, never write only a director's name or film title. You must break it down into "color temperature + saturation + contrast + main/secondary/accent colors + light source"; otherwise the model will fall back to its cheapest cliché (for example, "cyberpunk" automatically triggers plastic purple-pink neon).

---

## III. Color Video Prompt Writing (Additional Video Dimensions)

Beyond the eight image elements, video prompts must add two dynamic dimensions: "color over time" and "lighting shift". AI video models (Dreamina Video / Kling / Runway / Veo) parse static color descriptions well, but dynamic color transitions require explicit time anchors.

### 3.1 Three Additional Video Dimensions

| Dimension | Meaning | Writing Requirement |
|-----------|---------|---------------------|
| Color Over Time | How the frame's palette shifts across the shot's duration | Use "0s -> Ns" anchors + start/end hues, e.g., "0-4s transitions gradually from warm amber to cool teal as sunset fades into night" |
| Lighting Shift | How light source intensity, direction, or color temperature changes within the shot | Specify source displacement and Kelvin shift, e.g., "light source drops from high 3200K sunset to low-angle 2700K streetlamp with decreasing intensity" |
| Grade Emulation | How a specific film stock or lab grading process behaves in motion | State process name + dynamic behavior, e.g., "bleach bypass, high contrast, low saturation, subtle film grain shimmer following motion" |

### 3.2 Video Color Prompt Template

> [Duration] __s | Base Eight Elements (see Section I) | Color Timeline: 0s __ color -> __s __ color -> __s __ color | Lighting Shift: __ light source moves from __ to __, color temp shifts from __K to __K, intensity __ | Grade Emulation: __ process, dynamic behavior: __

### 3.3 Video Color Prompt Examples

- Passing Example: "8s | Main color cool teal, secondary warm amber, accent neon magenta | Low saturation, high contrast | Warm/cool contrast | Light source: multiple street neon practicals + moving car headlights | High contrast ratio | Zoning: cool teal backlight on foreground subject, wet street reflections in midground, magenta neon in background | Color timeline: 0s cool teal night scene -> 4s car headlights sweep warm amber highlights across frame -> 8s returns to cool teal | Lighting shift: moving point source sweeps left to right, color temperature 4000K -> 2800K -> 4000K, intensity rises then falls | Grade emulation: bleach bypass, high contrast, low saturation, film grain subtly shimmers with motion"
- Failing Example: "8s, cyberpunk style, flickering neon" — no color timeline, no lighting shift trajectory, no grading process; the model can only generate random cliché purple-pink frames.

### 3.4 Video-Specific Color Grade Emulation Lexicon

| Process / Style | Video Prompt Description |
|-----------------|--------------------------|
| Bleach Bypass (Silver Retention) | `retained silver, muted colors, rich blacks, increased grain, high contrast, slightly desaturated skin` |
| ENR (Technicolor Silver-Retention Variant) | `ENR look, deep blacks, slightly lifted grain, controlled desaturation, warm shadow bias` |
| Orange & Teal (Hollywood Blockbuster Look) | `orange skin tones against teal shadows, complementary grade, commercial blockbuster look` |
| Fuji Film Emulation | `Fuji film emulation, vibrant skin tones, slightly green-cyan shadows, warm midtones` |
| Kodak Film Emulation | `Kodak film emulation, warm amber highlights, neutral skin, soft rolloff` |
| Agfa Film Emulation (Cyan Shift) | `Agfa emulation, cyan-infused midtones, cooler overall cast` |

---

## IV. Zone-Based Color Prompt Writing

Narrative cinema frames must specify color by spatial zone; otherwise the model washes the entire image in a single tint. Below are prompt templates for the seven major zones (plus focal point).

### 4.1 Foreground

> The foreground typically carries "near-field emotional color and character color".
> Template: `foreground: [subject/prop], lit by [light source], [color temperature], [saturation], [luminance/value], occupying lower 1/3 of frame`

### 4.2 Midground

> The midground carries "environmental narrative color and spatial transition".
> Template: `midground: [environment elements], [main color], [saturation], [focus/sharpness], atmospheric [fog/smoke/dust] of [color]`

### 4.3 Background

> The background carries "atmospheric tone-setting color and depth cues".
> Template: `background: [distant elements], receding [hue] gradient into [dark tone], low saturation, [cool/warm] atmospheric haze`

### 4.4 Subject

> Template: `subject: [wardrobe color], skin tone [hue/saturation treatment], lit by [key light] from [direction], [fill light] fill, [contrast ratio]`

### 4.5 Environment

> Template: `environment: [setting type], [main and secondary colors], [light source type + color temp], [reflective surfaces], [tonal unity]`

### 4.6 Props

> Props often act as carriers for the accent color.
> Template: `prop: [object], [accent color], [higher saturation than environment], placed at [frame position] as visual anchor`

### 4.7 Hazard / Threat

> Template: `hazard element: [hazard source], [warning red / high-saturation toxic green / sickly yellow], high saturation, flickering/strobe [frequency], contrast against [cool dark background]`

### 4.8 Focal Point

> Template: `focal point: [subject], highest [contrast/saturation/luminance] in frame, rim light [color temperature], surrounded by [low-saturation negative space]`

### 4.9 Zone Allocation Quick Reference (Master Zone Table)

| Zone | Color Role | Key Prompt Anchors |
|------|------------|--------------------|
| Foreground | Near-field emotion | `foreground, lower third, key light, foreground color` |
| Midground | Spatial transition | `midground, atmospheric, mid color` |
| Background | Atmosphere & depth | `background, receding, haze, deep color` |
| Subject | Emotion & identity | `subject, skin tone, wardrobe color` |
| Environment | Unifying palette | `environment, ambient, dominant color` |
| Props | Accent anchor | `prop, accent color, high saturation` |
| Hazard | Warning tension | `hazard, warning color, flickering` |
| Focal Point | Eye guidance | `focal point, highest contrast, rim light` |

---

## V. Character Color Prompt Writing

Character color is not a single hue, but five stacked layers: "wardrobe color + skin tone treatment + faction color + identity color + psychological shift color".

### 5.1 Wardrobe Color

> Template: `wardrobe: [main color] [material], [saturation], [contrast relationship with environment], [value/brightness], [seasonal/period hue reference]`
> Example: `wardrobe: deep crimson wool coat, medium saturation, high contrast against gray environment, dark value, 1960s palette`

### 5.2 Skin Tone Treatment

> Skin tone is the color audiences are most sensitive to; it must be protected separately so the overall color grade does not contaminate it.
> Template: `skin tone: [hue bias], [saturation], protected from [overall grade tint], lit by [key light temp], [highlight/shadow skin tone separation]`
> Example: `skin tone: warm undertone with neutral highlight, medium-high saturation, protected from teal shadows, lit by 3200K key`

### 5.3 Faction Color

> Used to distinguish opposing sides or group affiliations.
> Template: `faction color: [Faction A = color 1], [Faction B = color 2], [contrast = complementary / equal-value different hue], applied to [wardrobe/banners/light spill]`

### 5.4 Identity Color

> Marks a character's role, profession, or social class.
> Template: `identity color: [role] = [hue + saturation], [material], [contrast with environment], historically referenced from [era/profession reference]`

### 5.5 Psychological Color Shift

> Signals a character's internal shift through gradual changes in wardrobe color or ambient light color.
> Template: `psychological shift: at [story beat] wardrobe/light shifts from [color 1 + saturation] to [color 2 + saturation], [warm/cool direction], indicating [psychological state]`

### 5.6 Five-Layer Character Color Quick Reference

| Layer | Role | Core Anchor Terms |
|-------|------|-------------------|
| Wardrobe Color | Styling & era | `wardrobe, fabric, saturation, contrast to env` |
| Skin Tone Treatment | Realism & emotion | `skin tone, undertone, protected, key light temp` |
| Faction Color | Group affiliation | `faction color, complementary, applied to` |
| Identity Color | Profession & class | `identity color, historically referenced` |
| Psychological Color Shift | Emotional arc | `psychological shift, from X to Y, indicating` |

---

## VI. Scene & Genre Color Quick Reference (Guide)

For the full lookup tables covering 25 scene color types (modern city / rain-slicked night street / snowfield / desert / forest / palace / hospital / ruins / spacecraft cabin / underwater, etc.) and 15 film genres (film noir / dystopian sci-fi / cyberpunk / war realism / horror / romantic drama / wuxia / post-apocalyptic wasteland, etc.), refer to A1-Cinematography *Genre x Scene Color System*; this note does not duplicate those full tables.

How to use: pull the seven fields ("Main Color / Secondary Color / Light Source / Color Temp / Saturation / Warm-Cool / Zoning") for your target scene or genre from the master tables, and plug them into the Eight-Element Template in Section I.

### Eight-Element Fill-In Example (Using "Documentary Realism")

> Master Table Entry: Documentary Realism | Main Color: Natural colors | Secondary Color: — | Light Source Profile: Pure natural light | Saturation: Medium | Contrast: Medium | Grading Bias: Neutral faithful reproduction | Reference Film: *Free Solo* (2018)

Plugged into the Eight-Element Template:

> "Wide Shot / Eye-Level | Main: natural ochre-gray of rock face, Secondary: clear sky pale blue | Saturation: medium, no stylized color shift | Warm/Cool: neutral-warm (direct sunlight side) | Light Source: pure natural sunlight, no fill | Contrast Ratio: medium (approx. 4:1, natural contrast between sunlit and shadowed rock faces) | Zoning: climber's skin tone and gear in foreground as the sole warm accent, ochre-gray rock wall in midground, atmospheric-perspective pale blue valley in background | Color Narrative Function: neutral reproduction emphasizes objectivity, reality, and danger"

---

## VII. Platform Adaptation (Dreamina / Kling / Midjourney / SD)

> ⚠️ Note: Platform parsing behaviors in this section are empirical summaries that change across model updates and require live API testing for calibration.

Different models vary sharply in how they parse color prompts and what syntax they favor. The same color specification should be rewritten per platform.

### 7.1 Dreamina (ByteDance)

- Color prompt behavior: Responds strongly to descriptive natural-language color phrases and "mood adjectives", but parses exact Kelvin color temperature numbers (such as `3200K`) poorly; strong at overall atmosphere, weaker at spatial zone separation.
- Recommended syntax: Lead with descriptive Main Color + Secondary Color + mood + light source type, then reinforce with concise English hue terms (in native-language phrasing if working in the Chinese domestic interface). Avoid stacking raw numeric values.
- Example: `warm amber orange dominant tone, cool teal shadows, low-saturation nostalgic mood, single natural diffused light from window, high contrast ratio, warm foreground subject, deep blue near-black background`

### 7.2 Kling (Kuaishou)

- Color prompt behavior: Video model with strong support for "color over time" and "lighting shift"; technical grading process terms (such as `bleach bypass`) should be expanded into visual effect descriptions.
- Recommended syntax: Use the Section III video template with explicit "0s -> Ns" color timelines and light-source motion paths; expand grading process terms into descriptive effect phrases.
- Example: `0-4s warm orange gradually shifts to cool teal, light source drops from overhead sunset to side streetlamp, color temperature shifts 4000K -> 2800K, high contrast low saturation silver-retention look`

### 7.3 Midjourney

- Color prompt behavior: Absorbs English color and cinematography terminology very effectively; associates "director name + year" with visual styles but easily turns cliché; offers strong parameter control (`--stylize` / `--chaos`).
- Recommended syntax: Write primarily with the English Eight-Element structure; never use a style name alone—always specify main/secondary/accent colors + light source + contrast ratio; pair with `--ar` to match composition proportions to your zoning layout.
- Example: `dominant muted amber, cool teal shadows, single window natural key light, high contrast 8:1, warm subject cool background, low saturation, film still, --ar 16:9 --stylize 250`

### 7.4 Stable Diffusion (SD / SDXL)

- Color prompt behavior: Weak on long natural-language prose; relies on tag-based keywords and weights `(term:1.3)`; color grading looks are typically driven by LoRAs or Embeddings rather than pure text prompts alone.
- Recommended syntax: Split the eight elements into comma-separated weighted tags; trigger grading processes via dedicated LoRAs or trigger words (e.g., `bleach bypass, retained silver`).
- Example: `(muted amber:1.3), (cool teal shadows:1.2), single window light, high contrast, low saturation, warm foreground, (cool deep blue background:1.2), film grain, bleach bypass`

### 7.5 Platform Adaptation Quick Comparison

| Platform | Language Preference | Kelvin Values | Spatial Zoning | Grading Process Terms | Dynamic Color | Recommended Usage |
|----------|---------------------|---------------|----------------|-----------------------|---------------|-------------------|
| Dreamina | Descriptive natural language | Weak | Weak | Expand to effect | Medium | 8 elements + mood phrasing |
| Kling | Natural language (bilingual-friendly) | Medium | Medium | Expand to effect | Strong | Video template + timeline |
| Midjourney | English prose/terms | Strong | Medium | Partial support | — | English 8 elements + params |
| SD/SDXL | Tag-based | Medium | Strong (weighted) | Requires LoRA | — | Weighted tags + LoRA |

---

## Sources & Citations

- StudioBinder, *How to Use Color in Film — 50 Examples of Movie Color Palettes*: https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/
- StudioBinder, *Movie Color Palette — Denis Villeneuve*: https://www.studiobinder.com/blog/movie-color-palette-denis-villeneuve/
- Denis Villeneuve's *Dune* and *Blade Runner 2049* color methodology (DPs: Greig Fraser / Roger Deakins) — see A1-Cinematography *Cinematographer Lighting & Shadow Methods*
- Bleach Bypass / ENR / *Moonlight* three-act color grading workflow — see A1-Cinematography *Post-Production Color Grading Logic*

> Confidence Rating: ✅ Core method verified | ⚠️ Some parameters are engineering heuristics requiring fine-tuning per model | ❓ Platform dynamic-color parsing changes across version updates; live testing recommended.
