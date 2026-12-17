# Post-Production Color Grading Logic

> Purpose (Archive): 13 post-production color grading knowledge points (DI pipeline / Bleach Bypass / ENR / ACES / LUT / skin-tone protection / shadow color cast / warm-cool shift / film texture / genre color grading). Invoke when distinguishing post-production color grading from production design color or cinematography lighting color. This note serves as the repository-wide calibration source for color grading craft. (formerly 12-10)

> Boundary Statement: This guide governs only "post-shoot final hue shifts, saturation, and contrast control." It does not cover production design local/inherent colors (governed by *Production Design Color System Master Table*, formerly 12-09) or cinematographic light sources (governed by *Cinematography Lighting & Shadow Methods Master Table*, formerly 12-08). For conflating all three layers, see *Negative Examples of Color Prompt Errors* (formerly 12-15), Error 6.
> Verified Key Facts: Bleach bypass was invented by Kazuo Miyagawa for *Her Brother* (1960); ENR is a Technicolor silver-retention variant; *Moonlight* colorist Alex Bickel and DP James Laxton; three-part film stock emulation of Fuji / Agfa / modified Kodak.

> [!visual-note] Item-by-Item Visual Boundaries
> The illustrations below prioritize before/after or multi-version comparisons of the same original scene to explain each craft technique. All images are original visual illustrations, not live-action stills, optical lab tests, or software UI captures.

---

## 1. Digital Intermediate (DI) Pipeline

- **One-Sentence Definition**: The complete workflow of scanning motion picture film (or ingesting digital camera footage) into digital files for color grading before outputting back to film or a digital master.
- **Core Principle**: Digitally inserts an "intermediate" color space between the original camera negative and final release, freeing color grading from photochemical lab limitations and enabling arbitrary per-pixel adjustments to hue, saturation, and contrast.
- **Technical Workflow**: Film scan / digital camera footage → unify into a working color space (e.g., ACES / Log) → primary color correction (overall balance) → secondary color grading (localized / selective regions) → conform → output DCP / film master.
- **Visual Effect**: Achieves precision color control impossible in the photochemical era, with controllable color consistency across release prints.

![Post-Production Color Grading Logic: 1. Digital Intermediate (DI) Pipeline (01-digital-intermediate, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/01-digital-intermediate.jpg)

- **Emotional Function**: No direct emotion on its own; serves as the carrier platform for all other grading techniques.
- **Applicable Scenarios**: All modern feature film grading; projects requiring consistent color across multi-territory distribution.
- **Inapplicable Scenarios**: Purely photochemical film-print retro projects; live broadcasts with zero post-production budget.
- **Real-World Case**: *O Brother, Where Art Thou?* (2000, dir. Coen Brothers, DP Roger Deakins, colorists at Cinesite) — the first feature film in history to undergo a full digital intermediate grade, desaturating lush late-summer green fields into dry golden yellow.
- **Source Link**: https://en.wikipedia.org/wiki/Digital_intermediate
- **Credibility Rating**: ✅ Verified
- **AI Image Prompt Translation**: `digital intermediate graded look, dry golden summer fields, color-graded film still` (DI itself is a pipeline, so prompts must specify the concrete grading direction)
- **AI Video Prompt Translation**: `full DI color grade applied, consistent grade across all shots, [specific color grading direction]`
- **Searchable Keywords**: digital intermediate, DI, O Brother Where Art Thou color, Cinesite, primary color correction, conform
- **Common Mistakes**: Equating DI with a "grading style" — DI is a pipeline, not a look, and must always be paired with a concrete grading direction.
- **Open Questions**: Literature varies slightly on the "full-pipeline" boundary (full scan vs. selected shots) of the first all-DI feature; Wikipedia serves as the baseline reference.

## 2. Bleach Bypass (Skip Bleach / Silver Retention)

- **One-Sentence Definition**: Partially or completely skipping the final bleaching step during color film processing to retain metallic silver alongside color dyes, producing a desaturated, high-contrast image rich in black grain.
- **Core Principle**: Normal processing removes the metallic silver that forms the image, leaving only dyes; skipping the bleach leaves a black-and-white silver image superimposed on top of the three-color dye layers, effectively "a B&W negative overlaid on a color negative."
- **Technical Workflow**: Color negative processing → (partially) omit bleaching → retain silver → complete processing. Often paired with one stop of underexposure to intensify the effect. Can be applied to the original negative, interpositive, internegative, or release print — typically applied at the internegative stage for safety.
- **Visual Effect**: Lower saturation, higher contrast, deeper blacks, more prominent grain, and reduced dynamic range.

![Post-Production Color Grading Logic: 2. Bleach Bypass (Skip Bleach / Silver Retention) (02-bleach-bypass, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/02-bleach-bypass.jpg)

- **Emotional Function**: Gritty, documentary-like, oppressive, bleak, apocalyptic, and brutal in war contexts.
- **Applicable Scenarios**: War, post-apocalyptic, crime, realism, and dystopian stories.
- **Inapplicable Scenarios**: Lighthearted romance, children's fairy tales, commercials requiring vibrant product colors, and beauty spots requiring accurate skin tones.
- **Real-World Case**: Kon Ichikawa's *Her Brother* (*Ototo*, 1960, DP Kazuo Miyagawa) — the first use of bleach bypass, invented by Miyagawa after being inspired by Oswald Morris's dye-transfer work on *Moby Dick* (1956). Roger Deakins used it across all release prints of *Nineteen Eighty-Four* (1984); *Saving Private Ryan* (1998, DP Janusz Kaminski) used Technicolor's ENR silver-retention process (approx. 70%, a controlled silver retention with an effect close to bleach bypass though not a full skip-bleach) to forge a wartime documentary feel.
- **Source Link**: https://en.wikipedia.org/wiki/Bleach_bypass
- **Credibility Rating**: ✅ Verified (Miyagawa's 1960 invention, Deakins's *Nineteen Eighty-Four*, and Kaminski's *Saving Private Ryan* are all confirmed via Wikipedia)
- **AI Image Prompt Translation**: `bleach bypass, retained silver, muted desaturated colors, rich deep blacks, high contrast, increased film grain, slightly underexposed`
- **AI Video Prompt Translation**: `bleach bypass look throughout, retained silver, muted colors with rich blacks, high contrast, grain shimmer on motion, desaturated skin`
- **Searchable Keywords**: bleach bypass, skip bleach, silver retention, retained silver, Kazuo Miyagawa, Her Brother
- **Common Mistakes**: Writing only "vintage film look" without specifying "retained silver, desaturated, high contrast"; applying bleach bypass to fairy-tale scenes that require vivid colors.
- **Open Questions**: Documentation on whether Kazuo Miyagawa's original 1960 process was a full skip or partial retention remains limited.

## 3. ENR Process

- **One-Sentence Definition**: A silver-retention process variant developed by Technicolor's Rome lab that allows partial bleaching for fine control over the degree of retained silver.
- **Core Principle**: Unlike full bleach bypass which skips bleaching entirely, ENR introduces controlled silver redeposition during the bleaching stage, allowing cinematographers to dial in silver-retention strength rather than an all-or-nothing result.
- **Technical Workflow**: Dedicated Technicolor lab processing → apply ENR at the internegative or release print stage → parameterize by silver-retention percentage → output.
- **Visual Effect**: Deeper, heavier blacks, slightly warm shadow bias, controlled grain, and gentler desaturation (more restrained than pure bleach bypass).

![Post-Production Color Grading Logic: 3. ENR Process (03-enr-process, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/03-enr-process.jpg)

- **Emotional Function**: Heavy, epic, dramatic, and the solemnity of a dark epic.
- **Applicable Scenarios**: Epics, war films, crime/gangster dramas, and serious dramas requiring weighty texture.
- **Inapplicable Scenarios**: Light comedies, bright high-key looks, and modern commercial comedies requiring airy, high-saturation visuals.
- **Real-World Case**: Vittorio Storaro frequently used ENR — including *Apocalypse Now* (1979) and *Reds* (1981); ENR is confirmed by Wikipedia as a Technicolor silver-retention variant with Storaro as its best-known practitioner.
- **Source Link**: https://en.wikipedia.org/wiki/Bleach_bypass
- **Credibility Rating**: ✅ Verified (ENR as a Technicolor silver-retention variant confirmed via Wikipedia; Storaro's practitioner role ✅)
- **AI Image Prompt Translation**: `ENR Technicolor silver retention, deep rich blacks, slightly warm shadow bias, controlled grain, moderately desaturated, heavy dramatic`
- **AI Video Prompt Translation**: `ENR look, deep blacks with warm shadow bias, controlled grain, moderately desaturated, sustained dramatic weight`
- **Searchable Keywords**: ENR, Technicolor Rome, silver retention, Storaro, Ernesto Novelli Righi
- **Common Mistakes**: Conflating ENR with pure bleach bypass — ENR is a parameterized, controllable variant whose effect is more restrained than pure bleach bypass.
- **Open Questions**: Sources vary on the exact expansion of the acronym ENR (commonly attributed to Ernesto Novelli Righi) and its exact year of invention (circa the 1980s).

## 4. ACES Color Encoding System

- **One-Sentence Definition**: A device-independent color encoding and interchange standard developed by the Academy of Motion Picture Arts and Sciences (AMPAS) to unify color representation across different cameras and displays.
- **Core Principle**: Uses scene-referred linear ACES2065-1 as a unified intermediate color space; any input (camera Log) enters via an IDT (Input Device Transform) and any output leaves via an ODT (Output Device Transform), guaranteeing cross-device color consistency.
- **Technical Workflow**: Camera Log → IDT input transform → ACES working space → color grading → RRT (Reference Rendering Transform) → ODT output transform → target display.
- **Visual Effect**: Imparts no specific aesthetic style of its own; provides a baseline of color fidelity and consistency on top of which any creative LUT can be layered.

![Post-Production Color Grading Logic: 4. ACES Color Encoding System (04-aces, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/04-aces.jpg)

- **Emotional Function**: None; it is an engineering baseline.
- **Applicable Scenarios**: Multi-camera mixed shoots, VFX-to-live-action compositing, multi-site collaborative grading, and simultaneous HDR/SDR deliverables.
- **Inapplicable Scenarios**: Single-camera live broadcasts with no post-production, or projects pursuing non-standard photochemical film print workflows.
- **Real-World Case**: Developed by AMPAS and widely adopted across modern Hollywood productions; major features such as *Blade Runner 2049* and *1917* utilize ACES workflows (specific project details subject to production reports).
- **Source Link**: https://en.wikipedia.org/wiki/Academy_Color_Encoding_System
- **Credibility Rating**: ✅ Verified (AMPAS development and architecture ✅; specific film adoption ⚠️ pending verification against production reports)
- **AI Image Prompt Translation**: `ACES color managed grade, scene-referred linear, accurate wide gamut` (must be paired with a specific creative direction)
- **AI Video Prompt Translation**: `ACES pipeline, consistent color across shots, [specific creative LUT overlay]`
- **Searchable Keywords**: ACES, ACES2065-1, IDT, ODT, RRT, AMPAS, color management
- **Common Mistakes**: Treating ACES as a "color grading style" — it is a color management and interchange standard that generates no look by itself.
- **Open Questions**: The impact of IDT accuracy variations across different camera manufacturers on final color requires empirical testing.

## 5. DaVinci Resolve Color Grading Workflow

- **One-Sentence Definition**: A node-based professional color grading workflow built on Blackmagic DaVinci Resolve, one of the de facto industry standards.
- **Core Principle**: Adjustments are layered through a node tree — primary nodes handle overall balance, secondary nodes target specific regions or isolated elements, and serial/parallel/layer nodes are combined before final output.
- **Technical Pipeline**: Media import -> conform -> color space transform -> primary color correction (color temperature / contrast / saturation) -> secondary color grading (windows / tracking / qualifiers) -> node management -> render output.
- **Visual Effect**: Capable of achieving any grading direction, spanning everything from photorealistic correction to heavy stylization.

![Post-Production Color Grading Logic: 5. DaVinci Resolve Color Grading Workflow (05-davinci-workflow, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/05-davinci-workflow.jpg)

- **Emotional Function**: None; this is a tool-based workflow.
- **Applicable Scenarios**: Professional film and television grading, feature films, episodic series, commercials.
- **Inapplicable Scenarios**: Instant mobile grading, simple preset filters for non-professional users.
- **Real-World Cases**: Widely used in film and television post-production worldwide as one of the industry's dominant grading systems; colorists on most productions work in either Resolve or Baselight.
- **Source Link**: https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/
- **Confidence Rating**: ⚠️ Partially Verified (Workflow ✅; whether specific films used Resolve must be verified against production reports)
- **AI Image Prompt Translation**: `Resolve-style node grade: primary balance + secondary qualifier on [region], [grading direction]` (describe the grading intent rather than the tool)
- **AI Video Prompt Translation**: `multi-node graded look: global [primary direction] + isolated [region] qualifier [secondary direction]`
- **Searchable Keywords**: DaVinci Resolve, node tree, primary, secondary, qualifier, power window, primary color correction, secondary color grading
- **Common Pitfalls**: Writing "graded in DaVinci" in a prompt — tool names mean nothing to AI image/video models; describe the resulting look instead.
- **Open Questions**: The impact of node order on cumulative color shifts is difficult to map precisely in AI reproduction.

## 6. 3D LUT Preview Emulation

- **One-Sentence Definition**: Using a three-dimensional lookup table (3D LUT) to bake the mapping of a color space or film photochemical process into a file that can be applied for live preview.
- **Core Principle**: A 3D LUT samples RGB input-to-output mappings across a three-dimensional grid, capturing cross-channel hue interactions (such as how reds affect skin tones) that 1D LUTs cannot express; it is commonly used for film emulation or display transforms.
- **Technical Pipeline**: Generate or acquire LUT (measured / manufacturer / creative) -> load into camera / monitor / grading software -> preview emulation -> make on-set or grading decisions accordingly.
- **Visual Effect**: Lets the crew see the target grading direction directly on set, helping cinematography and production design stay aligned.

![Post-Production Color Grading Logic: 6. 3D LUT Preview Emulation (06-3d-lut-preview, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/06-3d-lut-preview.jpg)

- **Emotional Function**: None; this is a preview tool.
- **Applicable Scenarios**: On-set monitoring emulation, transferring grading looks, cross-software color consistency.
- **Inapplicable Scenarios**: Applying a LUT directly to high-dynamic-range linear footage before proper color space conversion causes severe distortion.
- **Real-World Cases**: Film emulation LUTs (Kodak/Fuji) are widely used for on-set monitoring; productions such as *Dunkirk* used LUTs on set to preview the final cool/warm neutral palette (specific LUTs are proprietary assets).
- **Source Link**: https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/
- **Confidence Rating**: ⚠️ Partially Verified (3D LUT principles ✅; proprietary film-specific LUTs are non-public assets)
- **AI Image Prompt Translation**: `film emulation LUT applied: [Kodak/Fuji/bleach bypass] look, [grading direction]`
- **AI Video Prompt Translation**: `consistent LUT emulation across shots, [film process] look sustained`
- **Searchable Keywords**: 3D LUT, lookup table, film emulation, LUT, monitoring LUT
- **Common Pitfalls**: Treating a LUT as a universal one-click filter — LUTs are built for specific color spaces, and mismatching them produces unwanted color casts.
- **Open Questions**: Color-fidelity differences across LUT generation methods from different vendors.

## 7. Skin Tone Protection Strategy

- **One-Sentence Definition**: Isolating and protecting character skin tones during an overall grade so they are not contaminated or distorted by environmental grading (such as pushing the image toward teal or orange).
- **Core Principle**: Human skin tones sit along a specific angle on the vectorscope (the skin tone line); using a qualifier or matte to isolate skin regions allows separate adjustments to keep skin within a natural range while the rest of the frame takes the full grade.
- **Technical Pipeline**: Locate skin tones on vectorscope -> select skin with HSL/hue qualifier -> track mask -> fine-tune skin hue and saturation separately -> apply environmental grade to the remaining frame.
- **Visual Effect**: The surrounding environment can be pushed to extreme warm or cool temperatures while skin tones remain natural and believable.

![Post-Production Color Grading Logic: 7. Skin Tone Protection Strategy (07-skin-tone-protection, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/07-skin-tone-protection.jpg)

- **Emotional Function**: Preserves the audience's emotional connection to characters (distorted skin tones trigger viewer discomfort).
- **Applicable Scenarios**: Heavily stylized grades (teal and orange, neon, bleach bypass), beauty commercials, any character-driven shot.
- **Inapplicable Scenarios**: Horror or sci-fi where characters are intentionally meant to look sickly or alienated (in which case skin contamination is used deliberately).
- **Real-World Cases**: Virtually all commercial Hollywood films in the teal-and-orange era use skin tone protection so warm orange skin coexists with cyan shadows; in *Gone Girl*, skin tones are protected and kept natural within a cold cyan environment (handled via internal color-team workflows).
- **Source Link**: https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- **Confidence Rating**: ⚠️ Partially Verified (Skin tone protection principles ✅; film-specific internal workflows are industry practice and non-public)
- **AI Image Prompt Translation**: `skin tone protected from teal shadows, natural warm undertone skin, teal environment, isolated skin`
- **AI Video Prompt Translation**: `skin tone consistently protected across shots, natural skin vs stylized environment, tracked skin isolation`
- **Searchable Keywords**: skin tone protection, skin tone qualifier, vector scope skin line, skin tone isolation, skin line
- **Common Pitfalls**: Pushing the whole frame into teal and orange without isolating skin, leaving actors looking overly orange or sickly green-cyan.
- **Open Questions**: Challenges in applying a single unified protection workflow given slight vectorscope angle variations across different skin tones.

## 8. Shadow Tint Control

- **One-Sentence Definition**: Specifically controlling the hue shift in the shadow/dark areas of the frame so shadows carry a deliberate cool or warm bias without shifting the entire image.
- **Core Principle**: Color temperature and hue are adjusted independently in the shadows/lift zone — commonly pushing shadows toward cyan/blue (cool shadows) or amber (warm shadows) to create warm-cool separation against the highlights.
- **Technical Pipeline**: Isolate shadows in grading software -> shift color temperature in the lift zone -> monitor waveform scopes to prevent clipping or bleed -> establish warm-cool separation against highlights.
- **Visual Effect**: Cool cyan shadows (common in teal-and-orange grades) or warm amber shadows, adding depth and mood.

![Post-Production Color Grading Logic: 8. Shadow Tint Control (08-shadow-tint, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/08-shadow-tint.jpg)

- **Emotional Function**: Cool shadows = alienation / suspense / iciness; warm shadows = nostalgia / intimacy / candlelight.
- **Applicable Scenarios**: Commercial teal-and-orange grades, suspenseful low-key looks, warm nostalgic darks.
- **Inapplicable Scenarios**: Evenly lit high-key scenes (virtually no shadows to tint), strictly naturalistic documentary work.
- **Real-World Cases**: Pushing shadows toward teal/cyan is standard across the teal-and-orange trend; *Blade Runner 2049* exhibits magenta/orange tints in specific shadow areas (executed in internal DI workflows).
- **Source Link**: https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- **Confidence Rating**: ⚠️ Partially Verified (Shadow tint principles ✅; film-specific parameters are non-public)
- **AI Image Prompt Translation**: `shadows pushed teal/cyan, deep cool dark areas, warm highlights, split tone`
- **AI Video Prompt Translation**: `consistent teal shadows across shots, warm highlights, split grade sustained`
- **Searchable Keywords**: shadows tint, lift, split tone, shadow color shift, teal shadows
- **Common Pitfalls**: Pushing shadow tint too aggressively, which stains shadow noise with muddy color and destroys tonal detail.
- **Open Questions**: Variations in how shadow tints render across different display targets (cinema projection vs. mobile screens).

## 9. Highlight Tint Control

- **One-Sentence Definition**: Specifically controlling the hue shift in the highlight/bright areas of the frame so brights carry a deliberate warm or cool bias.
- **Core Principle**: Color temperature and hue are adjusted independently in the highlights/gain zone — commonly pushing highlights toward warm orange (teal-and-orange) or cool white to create separation against the shadows.
- **Technical Pipeline**: Isolate highlights -> shift color temperature in the gain zone -> monitor scopes so highlights do not clip out of gamut -> establish warm-cool separation against shadows.
- **Visual Effect**: Warm orange highlights (skin/practical light) or cool white highlights (daylight), accentuating perceived light quality and mood.

![Post-Production Color Grading Logic: 9. Highlight Tint Control (09-highlight-tint, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/09-highlight-tint.jpg)

- **Emotional Function**: Warm highlights = warmth / nostalgia / golden glow; cool highlights = chill / clinical sterility / futurism.
- **Applicable Scenarios**: Teal-and-orange grades, golden-hour nostalgia, clinical cool-white sci-fi.
- **Inapplicable Scenarios**: Product or medical documentary work requiring exact neutral white balance.
- **Real-World Cases**: Highlight push toward orange in teal-and-orange commercial grading; warm golden-hour highlights in nostalgic sequences (such as segments of *The Tree of Life*, DP Lubezki).
- **Source Link**: https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- **Confidence Rating**: ⚠️ Partially Verified (Highlight tint principles ✅; film-specific parameters are non-public)
- **AI Image Prompt Translation**: `highlights pushed warm amber, golden highlights, cool shadows, split tone`
- **AI Video Prompt Translation**: `warm amber highlights sustained, cool shadows, split grade consistency`
- **Searchable Keywords**: highlights tint, gain, split tone, highlight color shift, amber highlights
- **Common Pitfalls**: Pushing highlight tint too far, causing whites to look dingy/yellowed and clipping highlight detail.
- **Open Questions**: How expanded highlight gamuts in HDR affect the visibility of subtle highlight tinting.

## 10. Split Tone Color Grading (Warm/Cool Separation)

- **One-Sentence Definition**: A global color grading strategy that pushes highlights and shadows toward opposing color temperatures (warm highlights + cool shadows, or vice versa) to establish warm/cool separation.
- **Core Principle**: Based on split toning, applying complementary color temperatures to the bright and dark ends creates visual tension and dimensionality; it is the underlying logic of the teal-and-orange look.
- **Technical Workflow**: Separate highlights and shadows -> push highlights warm (orange) and shadows cool (teal) -> adjust positive/negative intensity at both ends -> protect skin tones -> fine-tune overall saturation.
- **Visual Effect**: Warm subjects/light against cool environments/shadows, delivering dimensionality and commercial polish.

![Post-Production Color Grading Logic: 10. Split Tone Color Grading (Warm/Cool Separation) (10-split-tone, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/10-split-tone.jpg)

- **Emotional Function**: Contrast tension, commercial blockbuster texture, making characters pop from the environment.
- **Applicable Scenarios**: Commercial action, advertising, and projects needing a "blockbuster" feel.
- **Inapplicable Scenarios**: Monochromatic mood-driven films (e.g., pure cool melancholy), gritty realism, and vintage monochrome.
- **Real-World Case**: The foundational method behind Hollywood's teal-and-orange wave; Stefan Sonnenfeld (Company 3) applied split-tone grading across numerous commercial blockbusters.
- **Source Link**: https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- **Credibility Rating**: ✅ Verified (split toning is the underlying logic of teal-and-orange; Sonnenfeld/Company 3 reported by *The Guardian*)
- **AI Image Prompt Translation**: `split tone grade, warm amber highlights + cool teal shadows, orange skin vs teal environment, commercial blockbuster`
- **AI Video Prompt Translation**: `split grade sustained across shots, warm highlights cool shadows, orange-teal commercial look`
- **Searchable Keywords**: split tone, split grade, teal and orange, warm-cool separation, dual-tone split
- **Common Mistakes**: Overusing warm/cool separation so every film looks like the same blockbuster and loses auteur identity; failing to protect skin tones, turning faces bright orange.
- **Open Questions**: Audience aesthetic fatigue threshold for excessive teal-and-orange grading.

## 11. Film Stock Emulation (Kodak vs. Fuji)

- **One-Sentence Definition**: Emulating the distinct color characteristics of Kodak and Fujifilm film stocks on digital footage to restore specific hue biases and filmic texture.
- **Core Principle**: Kodak stocks (such as Kodak Vision3) favor warm amber highlights, neutral skin tones, and gentle rolloff; Fuji stocks favor livelier skin tones, slightly cyan-green shadows, and warm midtones. Emulation recreates these tendencies via LUTs or grading nodes.
- **Technical Workflow**: Select target film stock -> load corresponding emulation LUT -> fine-tune hue/saturation matching -> add grain and halation to restore film texture.
- **Visual Effect**: Kodak = warm, nostalgic, soft; Fuji = vibrant with a cyan-green bias.

![Post-Production Color Grading Logic: 11. Film Stock Emulation (Kodak vs. Fuji) (11-kodak-vs-fuji, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/11-kodak-vs-fuji.jpg)

- **Emotional Function**: Kodak = nostalgia/warmth/classic; Fuji = vibrancy/East Asian sensibility/freshness.
- **Applicable Scenarios**: Nostalgic dramas, period pieces, and digitally shot projects requiring film texture.
- **Inapplicable Scenarios**: Ultra-modern sterile sci-fi and commercials requiring absolute digital cleanliness.
- **Real-World Case**: Act III of *Moonlight* used a modified Kodak emulation (see Knowledge Point 13); many contemporary features use Kodak/Fuji LUTs to emulate filmic texture.
- **Source Link**: https://en.wikipedia.org/wiki/Moonlight_(2016_film)
- **Credibility Rating**: ⚠️ Partially Verified (*Moonlight*'s Kodak emulation is ✅; Kodak/Fuji characteristic biases reflect industry consensus, while exact parameters vary by stock model)
- **AI Image Prompt Translation**: `Kodak film emulation, warm amber highlights, neutral skin, soft tonal rolloff, fine grain` / `Fuji film emulation, vibrant skin tones, slightly cyan-green shadows, warm midtones`
- **AI Video Prompt Translation**: `sustained Kodak/Fuji emulation, [above traits] consistent, gentle grain on motion`
- **Searchable Keywords**: film emulation, Kodak Vision3, Fujifilm, film grain, film stock simulation
- **Common Mistakes**: Treating all "film looks" as identical - Kodak and Fuji have distinct hue biases, and mixing them breaks continuity; adding grain alone without hue emulation does not count as film emulation.
- **Open Questions**: Color-matching accuracy between various emulation LUTs and real film varies widely by vendor.

## 12. Orange & Teal Color Grading Trend (Orange & Teal Hollywood Trend)

- **One-Sentence Definition**: The widespread 21st-century Hollywood blockbuster grading trend pairing "orange skin + teal shadows" in complementary contrast, often criticized for homogenization.
- **Core Principle**: Orange and teal are complementary colors; pushing skin tones (to which the human eye is most sensitive) toward orange makes characters pop, while pushing shadows/environments toward teal establishes contrast, creating a dimensional "warm subject, cool environment" commercial look.
- **Technical Workflow**: Push shadows to teal -> push highlights/skin tones to orange -> protect skin tones -> set medium-high overall saturation -> boost contrast.
- **Visual Effect**: Orange skin against teal environments, strong contrast, and a commercial blockbuster look.

![Post-Production Color Grading Logic: 12. Orange & Teal Color Grading Trend (Orange & Teal Hollywood Trend) (12-orange-teal, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/12-orange-teal.jpg)

- **Emotional Function**: Commercial tension, subject prominence, and instant visual readability.
- **Applicable Scenarios**: Commercial action, superhero films, advertising, and content needing immediate eye-catching appeal.
- **Inapplicable Scenarios**: Auteur arthouse cinema, realistic documentaries, monochromatic mood pieces, and projects requiring a distinct visual identity.
- **Real-World Case**: Stefan Sonnenfeld (Company 3) applied teal-and-orange grading to countless Hollywood blockbusters, criticized in a *The Guardian* feature for homogenizing Hollywood color; prominently seen in franchises like *Transformers*.
- **Source Link**: https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- **Credibility Rating**: ✅ Verified (Sonnenfeld/Company 3, the orange-and-teal trend, and *The Guardian* coverage are all confirmed)
- **AI Image Prompt Translation**: `orange and teal Hollywood grade, orange skin tones, teal shadows, complementary commercial blockbuster look`
- **AI Video Prompt Translation**: `consistent orange-teal grade, orange skin vs teal environment, commercial blockbuster sustained`
- **Searchable Keywords**: orange and teal, Stefan Sonnenfeld, Company 3, Hollywood color grading, teal-orange look
- **Common Mistakes**: Overusing it until every project looks like the same blockbuster; neglecting skin-tone protection so faces look tangerine; ignoring that the trend has already drawn criticism for visual sameness.
- **Open Questions**: Whether the orange-and-teal trend in the 2020s has been partially displaced by newer movements such as desaturated naturalism.

## 13. Three-Chapter Film Stock Color Emulation

- **One-Sentence Definition**: A color grading strategy that assigns three different film stock emulations to three narrative chapters, using color texture to demarcate stages of a character's life.
- **Core Principle**: Different film stocks (Kodak/Fuji/Agfa) carry distinct hue biases; assigning each to one of three narrative chapters turns color texture itself into a structural marker, allowing the audience to sense shifts in time and psychological stage through changes in film stock feel.
- **Technical Workflow**: Segment by narrative chapters -> select target film stock per chapter -> load Kodak/Fuji/Agfa emulations respectively -> fine-tune so the three chapters remain distinct yet cohesive -> handle inter-chapter transitions.
- **Visual Effect**: Three chapters with unmistakably distinct palettes (e.g., Fuji vibrant skin / Agfa cyan shift / modified warm Kodak) that still belong to the same film.

![Post-Production Color Grading Logic: 13. Three-Chapter Film Stock Color Emulation (13-three-chapter-emulation, original teaching illustration)](../../../docs/assets/examples/photorealistic/color-grading/13-three-chapter-emulation.jpg)

- **Emotional Function**: Encoding growth, time, and psychological transformation through color texture to structure the emotional arc.
- **Applicable Scenarios**: Coming-of-age narratives with multi-period time jumps and structured dramas that divide acts by color.
- **Inapplicable Scenarios**: Single linear narratives and projects requiring a strictly uniform color palette.
- **Real-World Case**: *Moonlight* (2016, directed by Barry Jenkins, DP James Laxton, colorist Alex Bickel) - the three chapters emulate respectively: Chapter 1 Fuji (enhancing the actors' skin tones), Chapter 2 Agfa (adding cyan to the image), and Chapter 3 modified Kodak.
- **Source Link**: https://en.wikipedia.org/wiki/Moonlight_(2016_film)
- **Credibility Rating**: ✅ Verified (three-chapter Fuji/Agfa/modified Kodak emulation, colorist Alex Bickel, and DP James Laxton are all confirmed via Wikipedia)
- **AI Image Prompt Translation**: `[chapter film stock] emulation, [Fuji vibrant skin / Agfa cyan / Kodak warm modified], chapter-specific film stock look`
- **AI Video Prompt Translation**: `three-chapter film stock emulation: ch1 Fuji vibrant skin, ch2 Agfa cyan midtones, ch3 modified Kodak warm; sustained per chapter`
- **Searchable Keywords**: film stock emulation, triptych color, Moonlight color grade, Alex Bickel, James Laxton, three-chapter color grading
- **Common Mistakes**: Making the three chapters so disparate that the film loses unity; changing only hue without emulating film texture, losing the structural meaning of "film stock character."
- **Open Questions**: The exact modification parameters for Chapter 3's "modified Kodak" remain internal production details not specified in public sources.

---

## Quick Reference Table

| # | Knowledge Point | One-Sentence Core | Typical Emotion | Credibility |
|---|-----------------|-------------------|-----------------|-------------|
| 1 | Digital Intermediate (DI) | End-to-end digital color grading platform | (Workflow) | ✅ |
| 2 | Bleach Bypass | Silver retention, low saturation, high contrast, rich blacks | Gritty / War / Apocalyptic | ✅ |
| 3 | ENR | Technicolor's controllable silver-retention variant | Heavy / Epic | ✅ |
| 4 | ACES | Device-independent color interchange standard | (Engineering Baseline) | ✅ |
| 5 | DaVinci Workflow | Node-based professional color grading pipeline | (Tool) | ⚠️ |
| 6 | 3D LUT Preview | 3D mapping to bake in color emulation | (Preview) | ⚠️ |
| 7 | Skin Tone Protection | Isolating skin tones from environmental color cast | Preserving Emotional Connection | ⚠️ |
| 8 | Shadow Tint Control | Independent hue shift in the shadow range | Cool Shadows: Alienation / Warm Shadows: Intimacy | ⚠️ |
| 9 | Highlight Tint Control | Independent hue shift in the highlight range | Warm Highlights: Nostalgia / Cool Highlights: Futuristic | ⚠️ |
| 10 | Split Tone | Complementary warm/cool color temperature separation across highlights and shadows | Commercial Tension | ✅ |
| 11 | Film Emulation (Kodak/Fuji) | Emulating film stock hue biases | Kodak: Nostalgic / Fuji: Vibrant | ⚠️ |
| 12 | Orange & Teal Trend | Complementary orange-skin, teal-shadow commercial grade | Commercial Blockbuster | ✅ |
| 13 | Three-Chapter Film Emulation | Assigning multiple film stocks to narrative chapters | Structured Growth Arc | ✅ |

---

## Sources Summary

- Wikipedia Digital Intermediate: https://en.wikipedia.org/wiki/Digital_intermediate
- Wikipedia Bleach Bypass (covering ENR, Kazuo Miyagawa's *Her Brother* (1960), Roger Deakins' *Nineteen Eighty-Four* (*1984*), and Janusz Kamiński's *Saving Private Ryan*): https://en.wikipedia.org/wiki/Bleach_bypass
- Wikipedia ACES: https://en.wikipedia.org/wiki/Academy_Color_Encoding_System
- *The Guardian* on the Orange-and-Teal Hollywood Grading Trend (Stefan Sonnenfeld / Company 3): https://www.theguardian.com/film/2010/aug/26/colour-grading-orange-teal-hollywood
- Wikipedia *Moonlight* (2016) (three-chapter Fuji/Agfa/modified Kodak, colorist Alex Bickel, DP James Laxton): https://en.wikipedia.org/wiki/Moonlight_(2016_film)
- StudioBinder Color Palettes (synthesis of DaVinci / LUT / skin tone / shadow and highlight color shifts): https://www.studiobinder.com/blog/how-to-use-color-in-film-50-examples-of-movie-color-palettes/

> Credibility Rating Overview: Core facts for Knowledge Points 1-4, 10, 12, and 13 are ✅ Verified (confirmed by Wikipedia / *The Guardian*); for 5-9 and 11, the principles and methods are ✅ Verified while specific in-house film grading parameters are ⚠️ Partially Verified (proprietary post-production workflows are undisclosed). All AI prompt translations are engineering syntheses based on public methodologies and should be fine-tuned through empirical testing on specific models.
