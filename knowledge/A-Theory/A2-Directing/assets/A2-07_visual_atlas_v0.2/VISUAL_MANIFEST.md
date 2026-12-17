# A2-07 Film Style / Genre Visual Atlas Asset Manifest v0.2

> Purpose: Records the 8 original visual atlas assets adopted by A2-07, caption boundaries, final prompts, and QA conclusions. The 2026-08-03 repository-wide audit confirmed that all 8 images are embedded in the main body of A2-07; this manifest is supporting evidence, not a standalone knowledge note.

## Overall Boundaries

- 8 original PNGs in total, uniform dimensions `1672 × 941`, horizontal four-panel layout, with no in-panel titles, logos, brands, watermarks, or film/TV IP characters.
- Panel labels and captions belong in the Markdown body text, not baked into the images.
- These images demonstrate **observable final-frame mechanisms**, not reverse-engineered proof of the actual production pipeline. For example, "appears consistent with PBR material and lighting behavior" does not mean it has been verified as produced by a real PBR 3D software pipeline.
- All colloquial popular styles have been translated into general mechanisms such as sky, lighting, composition, materials, form, space, and motion traces; prompts do not name or imitate any living creators.
- Assets 06 and 07 each underwent one targeted revision; all other images passed on the first round. All final images have been visually inspected in full.

---

## 01 | Production Appearances Entry

- **Filename**: [01_production_appearances.png](../../../../../docs/assets/examples/style-atlas/01_production_appearances.png)
- **Four-Panel Labels (Left -> Right)**: Digital 2D Cel-Style Flat Color | Photorealistic / Realistic 3D Appearance | 3D Cel Shading | Clay Stop-Motion Material Feel
- **Recommended Section**: Medium and production appearance entry; suitable as the atlas opener.

![VISUAL_MANIFEST: 01 | Production Appearances Entry (01_production_appearances, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/01_production_appearances.png)

- **Published Image Status**: The original image is published and embedded back into the main body of A2-07; see the filename link above.
- **Observable Differences**: Panel 1 relies on crisp linework, flat color fills, and hard-edged two-tone shadows; Panel 2 builds photorealism through wet concrete, fabric roughness, metallic reflections, and natural contact shadows; Panel 3 preserves 3D geometry while compressing lighting into limited tonal bands with added outlines; Panel 4 exhibits fingerprints, hand-sculpted forms, miniature depth of field, and physical surface contact.
- **Judgment Boundary**: Panel 2 can be safely labeled as a "photorealistic / realistic 3D appearance candidate." A single generated image cannot prove that real PBR material nodes, energy conservation, or a specific 3D rendering pipeline were used; if the main note uses the term "PBR," the caption should state "presents a PBR-style material and lighting appearance," rather than passing off a visual result as process evidence.
- **QA**: Passed. The four panels, character, standing pose, bicycle, parcel, camera position, and weather remain largely stable; no readable text, logos, IP, obvious anatomical issues, or cross-panel bleed. No revision needed.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape teaching comparison image for a Markdown film-style knowledge card
Primary request: Create one original four-panel comparison board showing the exact same cinematic scene in four different production appearances. The scene is a young adult bicycle courier in an ochre raincoat, standing beside a red cargo bicycle under a simple concrete bus shelter, one hand holding the bicycle handlebar and the other checking a small blank parcel. A puddle, one bench, and a distant apartment block remain in exactly the same positions in every panel.
Panel structure: four equal vertical panels in one wide landscape image, subtle clean dividers, no labels.
Critical invariant: same person identity, same body pose, same clothing design and colors, same bicycle, same parcel, same camera height, same 35mm-equivalent framing, same object placement, same overcast lighting direction. Change only the production appearance.
Panel 1 appearance: digitally hand-drawn 2D animation with cel-style flat color, clean ink outline, two-tone hard-edged shadows, painted flat background.
Panel 2 appearance: high-quality 3D CGI with physically based materials, realistic wet concrete, fabric roughness, metal reflections, natural contact shadows, coherent PBR lighting.
Panel 3 appearance: 3D CGI with cel shading, clearly three-dimensional geometry but compressed light into two hard tonal bands, controlled dark outlines, graphic highlights.
Panel 4 appearance: real handcrafted clay stop-motion miniature appearance, visible fingerprints and slight sculpting marks, physical clay figure and clay bicycle, miniature set, real contact shadows and shallow depth of field.
Composition/framing: wide 16:9 teaching board, four equal vertical panels, medium-wide full-body scene, subject centered identically in each panel.
Lighting/mood: neutral overcast daylight, identical direction and value structure in all panels so medium differences remain teachable.
Constraints: exactly four panels; no written words, no letters, no numbers, no captions, no signs, no logos, no brands, no watermark; original generic character; no resemblance to any existing film character; no extra people; no change of story, pose, camera, weather, or palette between panels.
```

---

## 02 | 2D Image Families

- **Filename**: [02_2d_image_families.png](../../../../../docs/assets/examples/style-atlas/02_2d_image_families.png)
- **Four-Panel Labels (Left -> Right)**: Digital Cel-Style Flat Color | Frame-by-Frame Watercolor Painting Feel | Chinese Ink-Wash Animation Language | Geometric Vector and Cut-Paper Collage
- **Recommended Section**: 2D image families / hand-drawn and flat animation.

![VISUAL_MANIFEST: 02 | 2D Image Families (02_2d_image_families, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/02_2d_image_families.png)

- **Published Image Status**: The original image is published and embedded back into the main body of A2-07; see the filename link above.
- **Observable Differences**: The same young person, bridge railing, train, and dusk viewpoint remain unchanged; the four panels construct the image respectively through hard-edged color blocks, transparent watercolor wet edges, ink lines / negative space / ink density, and geometric paper cutouts with layered paper shadows.
- **QA**: Passed. Character identity, standing pose, and urban composition are stable; the ink-wash panel is not a simple black-and-white filter, and the cut-paper panel shows genuine paper layers; no text artifacts, obvious hand deformities, or style bleed. No revision needed.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board for film-style browsing
Primary request: Show the same original young adult commuter at a city pedestrian overpass during sunset in four distinct 2D image families. The commuter wears a teal jacket, cream trousers, and a small rust-red shoulder bag, stands in three-quarter profile with both hands resting on the railing, looking toward a distant train and layered low-rise city blocks.
Panel structure: exactly four equal vertical panels in one wide landscape image, clean pale dividers, no labels.
Critical invariant: same character identity, hairstyle, outfit colors, body pose, railing, distant train, skyline silhouette, camera height, medium-wide framing, sunset direction, and basic composition in all four panels. Change only the final 2D visual construction.
Panel 1: digital 2D cel-style flat color, precise clean linework, controlled flat color shapes, two hard-edged shadow steps, stable painted background, crisp animation keyframe finish.
Panel 2: frame-by-frame watercolor painting appearance, translucent washes, visible cold-press paper grain, wet edges, pigment blooms, soft lost-and-found contours, luminous sunset preserved through paper white.
Panel 3: Chinese ink-animation visual language translated through observable mechanisms: expressive varying ink line, dry-brush city silhouettes, layered ink washes, generous breathing negative space, drifting diluted pigment, selective muted mineral teal and rust accents, spatial depth created by ink density rather than Western volumetric modeling.
Panel 4: geometric vector and cut-paper collage, simplified angular shapes, visibly layered colored paper, cut fibers and slight paper shadows, flat graphic perspective, restrained geometric pattern.
Composition/framing: wide 16:9 comparison board, each panel a self-contained vertical crop of the same medium-wide view.
Lighting/mood: clear youth-oriented urban dusk, coral horizon and cool blue upper sky, identical light direction across panels.
Constraints: exactly four panels; entirely original generic scene; no text, no letters, no numbers, no captions, no signs, no logos, no watermarks, no UI, no existing film characters, no recognizable franchise imagery, no additional people, no change of pose or camera between panels.
```

---

## 03 | 3D Rendering Families

- **Filename**: [03_3d_rendering_families.png](../../../../../docs/assets/examples/style-atlas/03_3d_rendering_families.png)
- **Four-Panel Labels (Left -> Right)**: Photorealistic PBR-Style Appearance | Rounded Stylized 3D | Cel Shaded 3D | Low-Poly 3D
- **Recommended Section**: 3D rendering families.

![VISUAL_MANIFEST: 03 | 3D Rendering Families (03_3d_rendering_families, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/03_3d_rendering_families.png)

- **Published Image Status**: The original image is published and embedded back into the main body of A2-07; see the filename link above.
- **Observable Differences**: The photorealistic panel uses continuous material response across skin, fabric, wood grain, glass, and brick; the rounded panel simplifies proportions and forms; the Cel panel features contour lines, hard tonal steps, and graphic highlights; the Low-poly panel retains crisp facets across the character, trees, and buildings.
- **QA**: Passed. The character, guitar, guitar case, and street-corner viewpoint are stable, and the differences in 3D massing and surface rendering across the four panels are clear; grip relationships are readable, with no text, logos, or obvious limb errors. No revision needed.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board for film-style browsing
Primary request: Show the same original young adult street musician at the same compact neighborhood corner in four distinct 3D rendering families. The character wears a burnt-orange hooded jacket, charcoal trousers, and white sneakers, stands beside a closed dark-blue guitar case, and adjusts the strap of a small acoustic guitar. Behind them are one rounded corner shop window with blank glass, one street tree, one bicycle rack, and brick paving.
Panel structure: exactly four equal vertical panels in one wide landscape image, clean neutral dividers, no labels.
Critical invariant: same character identity, hairstyle, clothing colors, body proportions, pose, guitar, guitar case, street corner geometry, object positions, camera height, medium-wide full-body framing, focal length, and soft late-afternoon light direction. Change only the 3D visual design and rendering family.
Panel 1: photorealistic high-end 3D CGI appearance with physically credible PBR materials, realistic skin and fabric microtexture, wood grain, glass reflections, rough brick, coherent global illumination and contact shadows; it must read like a photographed real street while remaining an original synthetic scene.
Panel 2: rounded stylized 3D, appealing simplified anatomy, broad soft shapes, gently exaggerated head and hands, smooth matte materials, soft sculpted hair clumps, clean cinematic global illumination; polished stylization, not toy plastic.
Panel 3: cel-shaded 3D with clearly modeled three-dimensional forms, precise dark contour lines, two or three hard tonal bands, graphic shaped highlights, compressed gradients, crisp anime-independent generic design.
Panel 4: low-poly 3D with intentionally reduced geometry, clean visible polygon facets on face, clothes, guitar, tree and architecture, flat-shaded planes, high-resolution clean output, strong readable silhouette; low-poly by design, not low quality.
Composition/framing: wide 16:9 comparison board; each panel uses the same medium-wide street-corner view.
Lighting/mood: calm late-afternoon neighborhood light, same warm key and cool sky fill across panels.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no readable signs, no logos, no brands, no watermarks, no UI; entirely original generic character; no existing film or game character resemblance; no extra people; no change of pose, camera, props, or scene layout between panels.
```

---

## 04 | Physical and Mixed Media

- **Filename**: [04_physical_mixed_media.png](../../../../../docs/assets/examples/style-atlas/04_physical_mixed_media.png)
- **Four-Panel Labels (Left to Right)**: Puppet Stop-Motion | Clay Stop-Motion | Cut-Paper Stop-Motion | Live-Action Material + Painted Paper + Photographic Fragment Mixed-Media Collage
- **Recommended Embedding Section**: Physical Materials and Mixed Media.

![VISUAL_MANIFEST: 04 | Physical and Mixed Media (04_physical_mixed_media, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/04_physical_mixed_media.png)

- **Public Image Status**: The original image is public and embedded back into the A2-07 body text; see the filename in this entry for the file link.
- **Observable Differences**: The puppet panel features visible joints, carved head and hands, and real knitted clothing; the clay panel shows fingerprints, sculpting marks, and replacement-face seams; the cut-paper panel shows planar joints and layered paper shadows; the mixed-media panel juxtaposes live-action skin and fabric, painted walls, torn-paper window views, and photographic objects.
- **QA**: Passed. The action, apple, wooden bowl, and room layout are clear across all four panels; material sources are distinguishable, with no text, logos, obvious hand errors, or loss of compositional control. Unrevised.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board for film-style browsing
Primary request: Show the exact same quiet interior action in four distinct physical or mixed-media image families. An original young adult woman with a short black bob, mustard cardigan, blue shirt, and dark green skirt stands at a small wooden kitchen table, placing one red apple into a shallow wooden bowl with her right hand while her left hand steadies the bowl. The room has one square window, one simple chair, one cream table lamp, and a checked cloth.
Panel structure: exactly four equal vertical panels in one wide landscape image, clean neutral dividers, no labels.
Critical invariant: same character identity and hairstyle, same outfit colors, same body pose and hand action, same apple and bowl, same table, window, chair, lamp and cloth positions, same eye-level camera, medium-wide framing, and same soft window-light direction. Change only the material medium and construction.
Panel 1: handcrafted puppet stop-motion set, articulated fabric-and-wood puppet with discreet joints, tailored miniature clothes, carved wooden hands and head, real miniature furniture, physical textiles, authentic contact shadows and shallow miniature depth of field.
Panel 2: clay stop-motion set, fully sculpted clay character and props, visible fingerprints, subtle kneading and replacement-face seams, softly compressed clay edges, physical miniature lighting and real contact.
Panel 3: paper cut-out stop-motion, flat articulated paper character with visible pinned or layered joints, cut paper furniture and window, fibrous torn and scissor-cut edges, stacked paper shadows, clearly planar side-facing construction while preserving the same action.
Panel 4: deliberate mixed-media collage combining realistic photographic skin and cloth fragments for the person, hand-painted gouache paper for walls and furniture, torn photographic fragments for the window and apple, visible paper fibers, pasted seams, mismatched but intentional grain and perspective; coherent composition built from multiple material sources.
Composition/framing: wide 16:9 comparison board; each panel repeats the same medium-wide kitchen-table composition.
Lighting/mood: calm morning window light from the same side in all panels, tactile and observational.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no logos, no brands, no watermarks, no UI, no readable packaging; entirely original character; no existing film or franchise imagery; no extra people; anatomically understandable hands with exactly five fingers where dimensional; no change of action, camera, or room layout between panels.
```

---

## 05 | Future World Genres

- **Filename**: [05_future_world_genres.png](../../../../../docs/assets/examples/style-atlas/05_future_world_genres.png)
- **Four-Panel Labels (Left to Right)**: Cyberpunk | Solarpunk | Steampunk | Dieselpunk
- **Recommended Embedding Section**: Future Worlds / Punk Family Atlas.

![VISUAL_MANIFEST: 05 | Future World Genres (05_future_world_genres, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/05_future_world_genres.png)

- **Public Image Status**: The original image is public and embedded back into the A2-07 body text; see the filename in this entry for the file link.
- **Observable Differences**: The four panels are not mere color-grading variations. The Cyberpunk panel shows a sealed corporate tower, surveillance, retrofit cables, and a crowded repair level; the Solarpunk panel shows solar power, rainwater systems, gardens, public transit, and communal maintenance; the Steampunk panel shows steam pipe networks, boilers, riveted ironwork, and mechanical repair; the Dieselpunk panel shows Art Deco massing, diesel transit, industrial smoke, and mid-century machine culture.
- **QA**: Passed. The same street corner, cart courier, and camera position remain stable; the four technological systems, materials, and lifestyles are clear, with background figures actively repairing, commuting, or working; no readable text, logos, IP, or obvious structural errors. Unrevised.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board for film-style browsing
Primary request: Create an original four-panel comparison of the same street-level city block and camera composition rebuilt as four different future or alternate-history world systems. In every panel, a generic adult utility courier pushes a compact handcart across the same foreground crosswalk; a four-story corner building occupies the left, a transit stop sits center-right, and residents actively work in the middle distance.
Panel structure: exactly four equal vertical panels in one wide landscape image, clear neutral dividers, no labels.
Critical invariant: same street footprint, same camera height and wide three-quarter street view, same courier position and cart silhouette, same approximate building massing, same time of day. The world design, materials, infrastructure, power relations and everyday activity must change per panel; differences must not be mere color grading.
Panel 1 — cyberpunk: dense vertical class separation, aging stacked housing beneath a sealed corporate tower, biometric access chokepoint without readable UI, surveillance hardware, tangled retrofit cables, crowded street repair stalls, prosthetic maintenance, delivery labor and residents moving through cramped public space; technology is powerful but unevenly owned. Neon is sparse and functional, not a purple-pink wallpaper.
Panel 2 — solarpunk: community-operated neighborhood with visible rooftop solar thermal and photovoltaic systems, shaded public tram, rainwater channels, passive ventilation, food gardens integrated with housing, shared repair workshop, cargo bicycles, residents maintaining infrastructure together; biodiversity and labor are visible, not simply plants on glass towers.
Panel 3 — steampunk alternate history: steam-powered municipal tram, elevated insulated steam pipes, riveted iron and brick workshops, belt-driven repair machinery visible through open bays, pneumatic parcel tubes, soot-managed boilers, era-consistent tailored workwear and active mechanics; brass is used functionally, not as decoration everywhere.
Panel 4 — dieselpunk: interwar-to-mid-century machine culture, reinforced concrete block with Art Deco geometry, diesel trolley-bus or utility truck, aviation-inspired metal canopies, heavy riveted machinery, public fuel depot and maintenance crews, period work coats and industrial civic order; smoky diesel infrastructure and geometric propaganda-era massing without any text or symbols.
Composition/framing: wide 16:9 teaching board, four equal vertical panels, each a complete street-block view with clear foreground, working middle ground and architecture background.
Lighting/mood: neutral late-afternoon side light shared across panels so world-system differences remain legible.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no readable signs, no logos, no brands, no watermarks, no national or political emblems, no existing franchise designs or characters; original worldbuilding; background people must be engaged in purposeful continuous actions, not standing motionless; avoid style differences based only on palette.
```

---

## 06 | Popular Style Decoding

- **Filename**: [06_popular_style_decoding.png](../../../../../docs/assets/examples/style-atlas/06_popular_style_decoding.png)
- **Four-Panel Labels (Left to Right)**: Youth 2D with Clear High-Detail Urban Sky and Weather Light | Warm Hand-Drawn Natural-Fantasy 2D with Lived-In Detail | Live-Action Storybook Production Design with Frontal Centered Camera, Pastels, and Flat Staging | Gothic Fairy-Tale Stop-Motion Feel with Slender Silhouettes, Twisted Architecture, and Black-and-White + Single Accent Color
- **Recommended Embedding Section**: How Popular Informal Style Labels Translate into Universal Visual Mechanisms.

![VISUAL_MANIFEST: 06 | Popular Style Decoding (06_popular_style_decoding, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/06_popular_style_decoding.png)

- **Public Image Status**: The original image is public and embedded back into the A2-07 body text; see the filename in this entry for the file link.
- **Observable Differences**: Panel 1 establishes a youthful atmospheric feel through a large-scale, high-detail sky, cloud-rim light, and wet-platform reflections; Panel 2 builds natural fantasy through weathered wood, vines, patched cushions, everyday objects, and hand-drawn linework; Panel 3 creates live-action storybook art direction through frontal centering, strict symmetry, pastel color blocks, and shallow theatrical space; Panel 4 succeeds through slender puppet silhouettes, a twisted platform, hard raking light, and a single red-shoe color accent in black-and-white.
- **QA**: Passed after revision. In the first round, residual green remained on the duffel bag in Panel 4, breaking the "single accent color" rule; the sole revision converted everything in Panel 4 except the red shoes to grayscale while keeping the first three panels, character placement, and composition stable. No text, logos, IP, or obvious anatomical issues.

### Base Generation Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board translating popular informal style descriptions into observable visual mechanisms
Primary request: Show the same original young adult waiting alone on the same suburban commuter platform in four broadly recognizable but fully generic final visual styles. The person has short dark hair, wears a pale cream windbreaker, navy trousers, red canvas shoes, and carries a small green duffel bag. They stand beside one bench, looking down the tracks; a small shelter, overhead wires, distant low buildings and a broad sky remain the basic scene.
Panel structure: exactly four equal vertical panels in one wide landscape image, clear neutral dividers, no labels.
Critical invariant: same character identity, outfit colors, waiting pose, green bag position, bench and track direction, eye-level medium-wide camera, and narrative moment. Change the final visual mechanisms, production design and atmospheric treatment per panel.
Panel 1: youth-oriented digital 2D animation with exceptionally clear high-detail urban sky and weather light; precise clean linework, luminous cloud layers, atmospheric perspective, sunlit cloud edges, subtle wet-platform reflections, tiny everyday city details, crisp color separation, emotional contrast between small waiting figure and vast changing sky. No imitation of any named creator or studio.
Panel 2: warm hand-drawn natural-fantasy 2D with lived-in material detail; soft irregular pencil and paint lines, weathered timber shelter, moss and vines integrated with practical drainage, patched cushions, old enamel objects, wind moving leaves, warm window light and layered greenery; gentle everyday magic suggested by small natural motion, not by franchise creatures. No imitation of any named creator or studio.
Panel 3: live-action storybook production design with frontal centered camera, rigorous symmetry, pastel color blocks, shallow theatrical space, carefully arranged bench and shelter, matte painted surfaces, deliberately flat staging, restrained deadpan pose, practical set and costume textures; whimsical yet controlled. No imitation of any named director.
Panel 4: gothic fairy-tale stop-motion-like material appearance with a slender elongated puppet silhouette, twisted but readable station architecture, crooked overhead poles, black-and-white palette with only the red shoes as a single accent color, carved and fabric materials, hard raking shadows, miniature fog and slightly stepped pose; elegant melancholy rather than horror gore. No imitation of any named creator.
Composition/framing: wide 16:9 teaching board, four equal vertical panels, each showing the same complete platform waiting moment.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no readable station signs, no logos, no brands, no watermarks, no UI, no existing film characters, no franchise imagery, no creator names represented visually, no extra foreground people; no grotesque anatomy; clear hands and feet; no cross-contamination of the four visual mechanisms.
```

### Single Revision Prompt

```text
Edit the most recently generated four-panel image.
Change only the fourth (far-right) panel: make every element strictly grayscale except the character's red canvas shoes, which remain the only colored accent. Specifically remove all green from the duffel bag and render the bag in grayscale; remove any other residual color in the fourth panel.
Preserve the first three panels exactly as they are. Preserve all four panel widths, dividers, character identity, pose, clothing, bag shape, station architecture, camera, lighting and composition. Do not add or remove objects.
No text, letters, numbers, logos, signs, watermarks or UI.
```

---

## 07 | Complete Combinations A

- **Filename**: [07_complete_combinations_a.png](../../../../../docs/assets/examples/style-atlas/07_complete_combinations_a.png)
- **Four-Panel Labels (Left to Right)**: 3D Cel Shading + Cyberpunk + Neo-noir + Art Deco / Brutalism | 2D Watercolor + Solarpunk + Youth Romance + High-Key Weather Light | Photorealistic Live-Action + Hard Sci-Fi + Brutalism + Observational Documentary | Puppet Stop-Motion + Gothic Romance + German Expressionist Influence + Low-Key Lighting
- **Suggested Section**: Cross-Layer Complete Combination Demo A.

![VISUAL_MANIFEST: 07 | Complete Combinations A (07_complete_combinations_a, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/07_complete_combinations_a.png)

- **Published Image Status**: The original image has been published and embedded back into the A2-07 main text; see the filename link above.
- **Observable Differences**: All four panels maintain the core action of "two people exchanging a small important object at an architectural entrance." Panel 1 establishes corporate technological power through 3D cel-shaded volumes, a corporate threshold, low-key functional lighting, and an Art Deco / Brutalist entrance; Panel 2 establishes youth romance through watercolor, collectively maintained energy infrastructure, high-key post-rain light, and shy physical posture; Panel 3 establishes hard sci-fi through a lunar airlock, surface wear, dust control, and an observational camera position; Panel 4 establishes a Gothic relationship through physical puppets, a warped doorway, slanted shadows, and decaying materials.
- **QA**: Passed after revision. In the first pass, Panel 1's cyberpunk and Neo-noir qualities worked well, but the cel shading was not pronounced enough; the single revision strengthened Panel 1's contour lines, hard-edged two-to-three-band shading, and graphic highlights while preserving the remaining three panels and the original composition. No text, logos, IP, or obvious hand artifacts.

### Base Generation Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board showing complete cross-layer film-style combinations
Primary request: Create four fully realized, independent cinematic style combinations around the same basic blocking: one adult stands in the left foreground and returns a small important object to a second adult waiting inside a large architectural threshold on the right. The handoff and two-person relationship remain readable, while each panel rebuilds the characters, object, world and final image according to its complete combination.
Panel structure: exactly four equal vertical panels in one wide landscape image, clean neutral dividers, no labels.
Panel 1: 3D CGI with precise cel shading; science fiction > cyberpunk world where access and infrastructure are controlled by a powerful corporation; Neo-noir moral tension; monumental Brutalist concrete transit gate with restrained Art Deco bronze geometry; low-key night image illuminated only by motivated ticket-machine strips, maintenance lamps and distant vehicle light; two or three hard tonal bands, controlled outlines, wet surfaces, clear 3D depth. A courier returns a stolen access token to a maintenance worker. Sparse functional cyan and amber, not generic purple-pink neon.
Panel 2: hand-painted 2D watercolor; Solarpunk neighborhood where renewable infrastructure is maintained collectively; youth romance; high-key weather light just after a summer shower; translucent pigment, paper grain, luminous clouds, solar canopy, rain garden and shared bicycle workshop. One young adult returns a pressed-leaf keepsake to another at a garden tram shelter; shy, hopeful body language.
Panel 3: photorealistic live-action appearance; hard science fiction; exposed Brutalist lunar research habitat; observational documentary camera at human height; functional white work light and harsh reflected lunar daylight; credible pressure seals, dust control, repair wear and resource constraints. A suited technician returns a sealed sample cartridge to a habitat engineer at an airlock threshold. Natural restrained performance, physically plausible equipment, no decorative sci-fi UI.
Panel 4: real handcrafted puppet stop-motion appearance; Gothic Romance with forbidden memory and decaying family space; influenced by observable German Expressionist mechanisms: distorted doorway, impossible angled walls, elongated shadows and subjective architecture; low-key candle and moonlight. A slender fabric-and-wood puppet returns a small locket to another puppet inside a warped mansion entrance; tactile miniature materials, articulated joints, melancholy intimacy, black charcoal and faded burgundy.
Composition/framing: wide 16:9 teaching board; four equal vertical panels; similar two-person diagonal blocking and architectural threshold scale in every panel, each panel a polished final film frame.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no signs, no logos, no brands, no watermarks, no UI text, no national symbols, no existing film characters or franchise designs; original generic characters; clear hands and object exchange; no style spill between panels.
```

### Single Revision Prompt

```text
Edit the most recently generated four-panel image.
Change only the first (far-left) panel. Preserve its cyberpunk Neo-noir scene, two-person handoff, Art Deco and Brutalist doorway, camera, composition, objects, wet ground, functional cyan and amber lights, and low-key mood. Make the rendering unmistakably 3D cel-shaded: add controlled dark contour lines around character silhouettes and major architecture edges, compress all form lighting into two or three clearly hard-edged tonal bands, use crisp graphic shaped highlights, remove smooth photorealistic skin and fabric gradients while keeping modeled 3D depth and coherent perspective.
Preserve panels 2, 3 and 4 exactly as they are. Do not change panel widths or dividers.
No text, letters, numbers, logos, signs, watermarks or UI.
```

---

## 08 | Complete Combinations B

- **Filename**: [08_complete_combinations_b.png](../../../../../docs/assets/examples/style-atlas/08_complete_combinations_b.png)
- **Four-Panel Labels (Left to Right)**: 3D Ink-Wash NPR + Wuxia + Long-Take Spatial Sense | 2D Pixel Art + Post-Apocalyptic Survival + Limited Palette | Live-Action Photography + 2D Collage + Surreal Essay Film | Low-Poly 3D + Cozy Fantasy + Pastel + Soft Ambient Light
- **Suggested Section**: Cross-Layer Complete Combination Demo B.

![VISUAL_MANIFEST: 08 | Complete Combinations B (08_complete_combinations_b, original teaching illustration)](../../../../../docs/assets/examples/style-atlas/08_complete_combinations_b.png)

- **Published Image Status**: The original image has been published and embedded back into the A2-07 main text; see the filename link above.
- **Observable Differences**: All four panels maintain the core relationship of "a traveler carrying a lantern along a path toward a shelter." The ink-wash panel carries wuxia spatiality with a continuous 3D mountain path, pavilion, ink contours, dry-brush textures, and negative space; the pixel art panel establishes survival through a consistent pixel scale, limited palette, derelict infrastructure, and resource objects; the live-action collage panel grounds reality in a photographed road while layering torn-paper skies, photo fragments, and non-literal object associations; the low-poly panel builds a low-threat sense of everyday care through clean polygon facets, soft pastels, a kitchen garden, stacked firewood, bread, and warm windows.
- **QA**: Passed. Medium and complete-combination boundaries across all four panels are clear; the lantern grip and path relationship are readable; no legible text, logos, IP, cross-panel style spill, or obvious anatomical errors. No revision needed.

### Final Prompt

```text
Use case: scientific-educational
Asset type: landscape four-panel visual atlas board showing complete cross-layer film-style combinations
Primary request: Create four fully realized cinematic combinations around one shared narrative image: a lone traveler carrying a small lantern follows a path from the left foreground toward a shelter on the right middle distance. Keep the traveler-path-shelter relationship and wide spatial composition readable in all panels, while changing medium, world and final visual language.
Panel structure: exactly four equal vertical panels in one wide landscape image, clean neutral dividers, no labels.
Panel 1: 3D CGI environment and character rendered through Chinese ink-inspired NPR; wuxia world; long-take spatial feeling expressed in one deep continuous mountain-path composition with multiple navigable depth planes, clear entrances and exits, and a distant covered pavilion. Expressive varying ink contours, dry-brush rock textures, layered wash density, breathing negative space and restrained mineral-red lantern accent; three-dimensional perspective remains coherent, not a flat ink filter. A wandering swordswoman in simple travel robes carries the lantern, no fantasy magic effects.
Panel 2: hand-designed 2D pixel art; post-apocalyptic survival; limited palette of dusty ochre, charcoal, muted olive and one pale lamp tone; deliberate pixel clusters, consistent pixel scale, crisp nearest-neighbor edges, side-oblique ruined service road, salvaged metal shelter, water containers and repaired gear. Survivor carries the lantern toward safety; clear environmental resource story, not merely ruins.
Panel 3: photorealistic live-action photography combined with deliberate 2D collage for a surreal essay-film image; an ordinary traveler walks toward a roadside bus shelter while torn painted paper sky layers, photographic memory fragments, hand-drawn arrows without text, and mismatched-scale household object silhouettes intrude into the real landscape. Visible paper seams, archival grain differences and nonliteral spatial associations suggest memory and thought; the live-action person and road remain photographically grounded. No recognizable archival source or copyrighted image.
Panel 4: low-poly 3D; cozy fantasy; pastel palette and soft ambient light; clean visible polygon facets, simplified traveler with lantern, gently curved path, small welcoming stone-and-timber cottage shelter, kitchen garden, stacked firewood, bread basket and tiny warm windows; low threat, everyday care and safety communicated through useful objects and open posture, not just yellow lighting.
Composition/framing: wide 16:9 teaching board, four equal vertical panels, each a complete wide shot with traveler left foreground, path through center, shelter right middle distance and layered background.
Constraints: exactly four panels; no text, no letters, no numbers, no captions, no signs, no logos, no brands, no watermarks, no UI, no existing film or game characters, no franchise imagery; original scenes; no extra foreground people; no style spill between panels; preserve clear anatomy and readable lantern grip.
```

---

## Recommended Pre-Merge Review

1. Let the main task determine the final ordering, external titles, and captions for the 8 images in A2-07; do not add text inside the images themselves.
2. "PBR" in 01 and 03 serves purely as an appearance description; if the main text discusses actual production craft, preserve the boundary that "final visual appearance cannot prove the production pipeline."
3. The four Punk panels in 05 should be read alongside the world-rule definitions in the main text so readers do not treat the images as the sole canonical look.
4. The four panels in 06 intentionally omit creator or studio names; if the main text explains colloquial shorthand, prioritize observable mechanisms over instructions to imitate an individual style.
5. The current asset status is "generated and visually QA'd by Codex, pending aesthetic acceptance by the main task / user," which does not mean it has been merged into the official knowledge note.
