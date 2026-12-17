# Color Prompt Anti-Pattern Cases
> Purpose (AI Translation): 15 common anti-patterns in writing color prompts (such as naming only a director, writing only "cinematic", failing to separate the three layers, or omitting zone allocation) paired with corrected rewrites. Consult this note for prompt quality self-checks. For general anti-patterns, see B2-14 *Film Aesthetics AI Translation Rules*.

> **This note is a mandatory release gate for color and prompt outputs — check every prompt against all 15 anti-patterns below before output; all checks must pass before release.**

> Use alongside B2-16 *AI Film Color Translation* — that note specifies "how to write", whereas this note specifies "how not to write" and why. References to "Section X" below refer to the corresponding sections of B2-16 *AI Film Color Translation*; for full scene and genre lookup tables, see A1-Cinematography *Genre x Scene Color System*.
>
> Core principle: Director names, style labels, film titles, and adjectives ("cinematic", "high-end", "atmospheric", "blockbuster look") are NOT color parameters and cannot replace the eight elements: "dominant color + secondary color + accent color + saturation + color temperature (warm/cool) + light source + lighting ratio + zone allocation".

---

## Anti-Pattern 1: Writing Only "Cinematic Color" Without Specifying a Dominant Color

- **Bad Example**: `Medium close-up, cinematic color, nice lighting and shadows`
- **Why It Fails**: "Cinematic" is not a color parameter. Black-and-white films are cinema, high-saturation Bollywood films are cinema, and desaturated realist war films are cinema — their color palettes share nothing in common. The model will simply fall back on the most overrepresented "Hollywood orange-and-teal" cliché in its training data, with unrepeatable results every time.
- **Correct Rewrite**: `Medium close-up | Dominant color: desaturated amber-orange, Secondary color: cool cyan-gray, Accent color: a single red lamp on the wall | Saturation: low overall, medium saturation on skin tones | Warm/Cool: warm foreground, cool background | Light source: single natural diffused light from a window on the right | Lighting ratio: high 8:1 contrast | Zone allocation: warm orange side light on foreground character, cool cyan on midground walls, deep near-black blue in background`
- **Corresponding Knowledge**: Section 1 "Color Storyboard Writing Rules" — the eight-element method, where dominant color is mandatory.
- **Source**: StudioBinder *How to Use Color in Film* notes that "a film color palette must be grounded in specific hues and spatial distribution, or it cannot serve the narrative." https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 2: Writing Only "Zhang Yimou Style" Without Explaining the Narrative Function of Red, Yellow, Green, and Black in a Specific Film

- **Bad Example**: `Zhang Yimou style color, bright red and bright green`
- **Why It Fails**: Color serves completely different narrative functions across Zhang Yimou's films — in *Hero* (2002), red = passion/falsehood, blue = calm/truth, green = memory/peace, and white = reality/death; in *Raise the Red Lantern* (1991), red = oppression/desire. "Bright red and bright green" is a cliché; without specifying which film and which narrative segment it serves, the model will produce cheap folk-poster coloring.
- **Correct Rewrite**: `Hero-style segmented monochrome narrative | Dominant color for this segment: saturated vermilion, Secondary color: near-black, Accent color: golden-yellow sword glint | Saturation: high | Warm/Cool: warm | Light source: side-backlit natural light + light scattered through swirling gold dust | Lighting ratio: medium-high | Zone allocation: crimson robes filling the midground, blurred deep red/black background | Narrative color function: red chapter = passion and falsehood, single hue dominating the entire chapter`
- **Corresponding Knowledge**: Genre table "Wuxia / Eastern" row (see A1-Cinematography *Genre x Scene Color System*) — culturally rooted high-saturation hues must be tied to a specific film's narrative segments rather than applied generically.
- **Source**: StudioBinder Film Color Palette Library (Zhang Yimou's *Hero* multi-color segmented case). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 3: Writing Only "Nolan Style" Without Specifying Desaturated Cool-Gray Naturalistic Lighting

- **Bad Example**: `Nolan style, cool tone, strong texture`
- **Why It Fails**: Christopher Nolan's filmography spans vastly different palettes — warm orange space in *Interstellar* (2014), cool cyan-gray sea in *Dunkirk* (2017), and mixed warm/cool in *Tenet* (2020). Writing only "Nolan style" gives the model no clear direction. What Nolan and DP Hoyte van Hoytema actually share is "low saturation, motivated natural light sources, and IMAX large-format rendering", which must be written out as explicit parameters.
- **Correct Rewrite**: `Dunkirk-style | Dominant color: cool cyan-gray, Secondary color: desaturated warm skin tones, Accent color: oil-fire orange | Saturation: ultra-low | Warm/Cool: cool base with warm pinpoints | Light source: predominantly natural daylight, overexposed sky light, practical oil-lamp flame | Lighting ratio: medium-high, crushed shadows | Zone allocation: cool cyan backlight on foreground soldiers, blown-out highlights on sea surface, pale gray-white sky | Grading simulation: desaturated naturalism, subtle bleach bypass`
- **Corresponding Knowledge**: Genre table "War Realism / Sci-Fi Dystopia" row (see A1-Cinematography *Genre x Scene Color System*) + Section 3 Grading Simulation Lexicon (desaturated naturalism).
- **Source**: Hoyte van Hoytema IMAX natural-light methodology. https://en.wikipedia.org/wiki/Hoyte_van_Hoytema

## Anti-Pattern 4: Writing Only "Cyberpunk Color" Without Specifying Neon Light-Source and Environmental Reflection Logic

- **Bad Example**: `Cyberpunk color, purple-pink neon, futuristic feel`
- **Why It Fails**: The visual core of cyberpunk is not "purple and pink", but "the spatial logic of neon acting as the sole light source across wet reflective surfaces". Providing colors without light sources and materials makes the model smear a plastic purple-pink tint over everything, destroying depth and believability.
- **Correct Rewrite**: `Cyberpunk night street | Dominant colors: magenta + cyan, Secondary color: deep near-black blue | Saturation: high (neon only; everything else low) | Warm/Cool: warm-cool contrast | Light source: neon signs as sole point light sources + specular reflections on rain-soaked pavement + atmospheric haze scattering | Lighting ratio: high, large areas of deep black negative space | Zone allocation: foreground character washed in magenta neon, midground wet street reflecting cyan, background silhouettes of buildings in deep blue mist | Accent color: a single distant warm sodium-vapor light point`
- **Corresponding Knowledge**: Section 4 "Environment / Hazard / Visual Center" zone allocation + Scene table "Urban Night Neon / Rainy Wet Street" row (see A1-Cinematography *Genre x Scene Color System*).
- **Source**: StudioBinder Color Palettes (Cyberpunk lighting logic). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 5: Writing Only "Sophisticated Gray" Without Specifying Value, Saturation, and Contrast

- **Bad Example**: `Sophisticated gray tone, Morandi feel`
- **Why It Fails**: "Sophisticated gray" is a marketing buzzword that specifies neither value (light, mid, or dark gray), saturation (how far desaturated), nor contrast (high-key low-contrast vs. low-key high-contrast). Morandi gray specifically means "mid-value + low saturation + low contrast + hazy lift", and requires explicit directional values.
- **Correct Rewrite**: `Mid-value Morandi gray | Dominant colors: desaturated dusty pink / sage green / slate blue, Secondary color: warm white | Saturation: reduced overall to 20-30% | Warm/Cool: neutral-to-slightly-warm | Light source: soft slightly overexposed diffusion with no harsh directionality | Lighting ratio: low contrast around 2:1, lifted milky shadows | Zone allocation: low-saturation gray tones across all zones, subtle highlight bloom | Grading simulation: low contrast, lifted shadows, light atmospheric haze`
- **Corresponding Knowledge**: Section 2 "Saturation / Contrast" effective keyword reference table.
- **Source**: StudioBinder Color Palettes (desaturated Morandi/pastel examples). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 6: Conflating Production Design, Cinematography Lighting, and Post-Production Color Grading

- **Bad Example**: `Want that blue-and-orange cinematic frame` (without distinguishing whether the orange and blue come from production design/wardrobe/props, lighting fixtures, or post-production color grading)
- **Why It Fails**: Film color is produced by three independent departments — the production designer controls the inherent colors of sets, wardrobe, and props (locked before shooting); the cinematographer controls light-source color temperatures and lighting ratios (locked on set); and the colorist controls final hue shifts and saturation (locked in post). Mixing all three makes errors impossible to diagnose and results impossible to reproduce.
- **Correct Rewrite**: Write across three explicit layers — `[Production Design Layer] Warm orange wardrobe, cool cyan-gray walls (inherent colors locked) | [Cinematography Layer] 3200K warm key light + 5600K cool window fill, 4:1 lighting ratio (light-source motivation locked) | [Color Grading Layer] Shadows pushed toward teal, highlights pushed toward amber, skin tones protected, moderate overall saturation (final color shift locked)`
- **Corresponding Knowledge**: See A1-Cinematography notes *Production Design Color System*, *Cinematographer Lighting Methods*, and *Post-Production Color Grading Logic* — each layer has its own distinct responsibility.
- **Source**: StudioBinder breakdown of the three-stage division of labor in film color. https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 7: Failing to Separate Character Zones from Background Zones

- **Bad Example**: `Overall cool blue tone, character in the frame`
- **Why It Fails**: Without zone separation, the model tints the character's skin cool blue as well, making the subject look cyanotic, unnatural, or eerie. In cinema, character skin tones almost always need to be isolated and protected from the background palette.
- **Correct Rewrite**: `[Background] Desaturated deep cool blue unified by haze | [Character] Warm medium-high saturation skin tones protected by a 3200K key light, creating warm-cool separation against the background | Explicit zone allocation: cool background, warm character, cool blue rim light tracing character edges`
- **Corresponding Knowledge**: Section 4 Zone Allocation + Section 5 "Skin Tone Handling (skin tone protected)".
- **Source**: StudioBinder Denis Villeneuve color analysis (separating warm character skin tones from cool environments). https://www.studiobinder.com/blog/movie-color-palette-denis-villeneuve/

## Anti-Pattern 8: Writing Only "Wong Kar-wai Style" Without Specifying Neon Red/Green and Warm Tungsten Light

- **Bad Example**: `Wong Kar-wai style, retro warm tone`
- **Why It Fails**: The signature color look of Wong Kar-wai and DP Christopher Doyle is "neon red/green + warm tungsten practicals + slow-shutter motion blur" (*In the Mood for Love*, 2000; *Chungking Express*, 1994), not a generic "retro warm tone". Without neon red/green and warm slow-shutter lighting, the model generates an ordinary warm-yellow nostalgia shot.
- **Correct Rewrite**: `In the Mood for Love-style | Dominant color: saturated cheongsam prints (alternating red/green/blue patterns), Secondary color: warm amber corridor light, Accent color: neon green/red window spill | Saturation: high on wardrobe, medium on environment | Warm/Cool: warm base with cool neon accents | Light source: warm tungsten corridor key light + neon green/red window fill + slow-shutter motion blur | Lighting ratio: medium, soft shadows | Zone allocation: high-saturation cheongsam in foreground, warm amber corridor in midground, out-of-focus neon bokeh in background`
- **Corresponding Knowledge**: Scene table "Nostalgic Memory Segment" row + Genre table "Romantic Art-House" row (see A1-Cinematography *Genre x Scene Color System*); A1-Cinematography *Production Design Color System* (William Chang entry).
- **Source**: *In the Mood for Love* production design and color. https://en.wikipedia.org/wiki/In_the_Mood_for_Love

## Anti-Pattern 9: Mechanically Applying Color Psychology ("Red = Passion" Does Not Fit Every Context)

- **Bad Example**: `Red represents passion, so use red across the frame to highlight passion`
- **Why It Fails**: Color psychology indicates tendencies, not fixed equations. Red means passion/falsehood in *Hero*, blood/terror in *The Shining*, oppression in *Raise the Red Lantern*, and warning/hazard in a firefighting scene. Mechanically applying "red = passion" clashes directly with the story.
- **Correct Rewrite**: `Narrative function of red in this segment = warning/danger (not passion) | Dominant color: warning red, Secondary color: cool dark gray, Accent color: flashing red beacon | Saturation: ultra-high on red, low on everything else | Warm/Cool: cool base with red focal point | Light source: flashing red beacon as sole point light source | Zone allocation: red concentrated strictly on the hazard source, cool dark negative space everywhere else | Narrative color function: danger alert`
- **Corresponding Knowledge**: Section 1 "Narrative Color Function" field + Genre table "Horror / Thriller" row (see A1-Cinematography *Genre x Scene Color System*).
- **Source**: StudioBinder color psychology guide ("context takes precedence over fixed meanings"). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 10: Writing Only "Blockbuster Look" Without Specifying Color Structure

- **Bad Example**: `Hollywood blockbuster look, awe-inspiring color`
- **Why It Fails**: The visual basis of a "blockbuster look" is "complementary separation between orange skin tones and teal shadows + high contrast + wide-angle depth", not an emotional adjective like "awe-inspiring". Without structural parameters, the model cannot achieve blockbuster color and instead outputs messy oversaturation.
- **Correct Rewrite**: `Hollywood commercial blockbuster grade | Dominant color: warm orange (skin tones / highlights), Secondary color: steel teal (shadows / environment), Accent color: metallic specular highlights | Saturation: medium overall, elevated on skin tones | Warm/Cool: complementary warm skin vs. cool shadows | Light source: multi-light hard key + cool blue ambient fill | Lighting ratio: medium-high with teal-tinted shadows | Zone allocation: warm orange skin on character, steel teal background and shadows, strong depth separation | Grading simulation: Hollywood orange-teal trend`
- **Corresponding Knowledge**: Genre table "Commercial Action" row (see A1-Cinematography *Genre x Scene Color System*) + A1-Cinematography *Post-Production Color Grading Logic* (orange-and-teal grading trend entry).
- **Source**: The Guardian *How Hollywood Fell in Love with Orange and Teal* (Stefan Sonnenfeld / Company 3). https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood

## Anti-Pattern 11: Failing to Explain How Color Serves the Story

- **Bad Example**: `Use blue in the frame so it looks melancholic` (specifies mood only, not narrative function)
- **Why It Fails**: Color unanchored to a plot beat is mere decoration. Professional storyboarding requires specifying "at which plot beat, from whose subjective perspective, and serving which dramatic turn" the color operates; otherwise neither a colorist nor an AI model can align with the director's intent.
- **Correct Rewrite**: `This shot marks the turning point where the protagonist learns the truth | Dominant color: cool cyan (shifting from warm orange in the preceding beat), Secondary color: dark crimson (symbolizing the uncovered secret), Accent color: a beam of cool white light through the window | Narrative color function: warm-to-cool reversal signals cognitive shock, where cool cyan = icy reality, dark crimson = dangerous truth, and cool white beam = clarity`
- **Corresponding Knowledge**: Section 1 mandatory "Narrative Color Function" field + Section 5 "Psychological Shift Color".
- **Source**: StudioBinder Color Palettes ("color in service of narrative" principle). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 12: Naming Only a Director Without Specifying Concrete Color Parameters

- **Bad Example**: `Denis Villeneuve style` / `Tarkovsky style` / `Kubrick style`
- **Why It Fails**: A director's name is a stylistic entry point, not a parameter set. Across Villeneuve's own films, *Dune* uses warm desert sand-orange + cool blue shadows, *Blade Runner 2049* uses orange smog + magenta neon, and *Arrival* uses muted transitional gray-green — three radically different palettes. Given only a name, the model can only guess.
- **Correct Rewrite**: `Denis Villeneuve Dune-style | Dominant color: blazing warm sand-orange, Secondary color: cool blue sky and shadows, Accent color: dark character silhouettes | Saturation: medium overall, high on sand tones | Warm/Cool: extreme contrast between warm sand and cool sky | Light source: hard overhead sun + diffused skylight | Lighting ratio: high with short deep shadows | Zone allocation: warm sand below the horizon, cool blue above the horizon, dark figures anchoring the midground`
- **Corresponding Knowledge**: Genre table "Sci-Fi Dystopia" row (see A1-Cinematography *Genre x Scene Color System*) + A1-Cinematography *Cinematographer Lighting Methods* (Greig Fraser entry).
- **Source**: StudioBinder Denis Villeneuve Color Profile. https://www.studiobinder.com/blog/movie-color-palette-denis-villeneuve/

## Anti-Pattern 13: Failing to Differentiate Color Allocation Across Foreground, Midground, and Background

- **Bad Example**: `Cool blue-green tone across the whole frame` (same color across all three depth planes)
- **Why It Fails**: Cinematic depth relies on hue and value differences across foreground, midground, and background to build spatial separation. Using the exact same tone on all three planes flattens the frame into a sticker-like cutout with zero depth.
- **Correct Rewrite**: `[Foreground] Warm, low-saturation dark tones (character silhouette) | [Midground] Cool cyan, medium saturation (trees in mist) | [Background] Cool blue, low-saturation near-black (distant mountains) | Value steps down across all three planes while hue shifts from warm -> cool -> deep cool to establish depth`
- **Corresponding Knowledge**: Section 4 Seven-Zone Allocation + Section 1 mandatory "Zone Allocation".
- **Source**: StudioBinder Color Palettes ("building depth through tonal and color gradation"). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

## Anti-Pattern 14: Generalizing a Single Film Case into a Universal Genre Rule

- **Bad Example**: `Blade Runner 2049 uses orange smog, so all sci-fi films should use orange smog`
- **Why It Fails**: A single film's palette is a product of its specific worldbuilding (post-nuclear yellow sand + holographic neon), not a universal law for the genre. Sci-fi spans cool cyan (*2001: A Space Odyssey*), orange smog (*Blade Runner 2049*), rust orange (*Dune*), and sterile cool white (*Alien*). Treating one case as a universal rule leads to visual homogenization.
- **Correct Rewrite**: `Worldbuilding premise for this film = post-nuclear yellow-sand shroud + residual holographic neon, hence dominant orange smog + magenta neon; this is a single-case premise, not a universal sci-fi rule. For another sci-fi setting, define an independent palette (e.g., cool white functional lighting inside a spacecraft)`
- **Corresponding Knowledge**: Every row in the genre table cites reference films (see A1-Cinematography *Genre x Scene Color System*), emphasizing that "a single case != a universal rule".
- **Source**: StudioBinder Denis Villeneuve Color Profile (BR2049 as a worldbuilding-specific palette). https://www.studiobinder.com/blog/movie-color-palette-denis-villeneuve/

## Anti-Pattern 15: Writing Only "Atmospheric" Without Specifying Light Sources and Color Temperature

- **Bad Example**: `Atmospheric night scene, moody vibe`
- **Why It Fails**: "Atmospheric" specifies neither light source nor color temperature, leaving the model unaware whether the light comes from the moon, a streetlamp, or fire, or whether the temperature is cool or warm. Atmosphere is jointly defined by "light source type + color temperature + lighting ratio + haze"; without light sources and color temperature, no controlled atmosphere exists.
- **Correct Rewrite**: `Night-fog atmosphere | Light source: single distant 2700K sodium-vapor lamp + 7000K cool blue moonlight diffusion | Color temperature: warm-cool split between warm sodium pinpoint and cool blue base | Lighting ratio: high, large dark areas with the sodium lamp as the sole warm point | Haze: thin cool blue mist unifying light scatter | Zone allocation: nearby character backlit by cool blue moonlight, distant warm sodium lamp as visual anchor | Saturation: low overall, high only at the warm sodium pinpoint`
- **Corresponding Knowledge**: Section 1 mandatory "Light Source + Lighting Ratio" + Scene table "Forest Night Fog / Subway Tunnel" row (see A1-Cinematography *Genre x Scene Color System*).
- **Source**: StudioBinder Color Palettes ("atmosphere is defined by light source and color temperature"). https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

---

## Anti-Pattern Category Quick Reference

| Anti-Pattern Category | Case Numbers | One-Line Root Cause |
|-----------------------|--------------|---------------------|
| Substituting Adjectives for Parameters | 1, 5, 10, 15 | "Cinematic", "sophisticated gray", "blockbuster look", and "atmospheric" are not color parameters |
| Substituting Names for Parameters | 2, 3, 8, 12 | Director style names must be unpacked into the concrete eight color elements |
| Substituting Clichés for Systems | 4, 9 | Cyberpunk != purple-pink, red != passion; light sources and narrative context are required |
| Conflating Color-Creation Layers | 6 | Production design, cinematography, and color grading must be written as three separate layers |
| Missing Zone / Depth Separation | 7, 13 | Character vs. background and foreground/midground/background must be zoned separately |
| Missing Narrative Anchoring | 11 | Color must serve a specific plot beat |
| Mistaking a Single Case for a Rule | 14 | A single film's palette cannot be generalized into a genre law |

> Reliability Rating: ✅ All anti-pattern attributions are grounded in StudioBinder color methodology and the Villeneuve color profile | Specific film color functions in Cases 2, 8, 12, and 14 are ✅ verified.
