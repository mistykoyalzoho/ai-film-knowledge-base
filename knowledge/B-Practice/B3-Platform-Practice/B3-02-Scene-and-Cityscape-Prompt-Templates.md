# Scene and Cityscape Prompt Templates
> Purpose (Template): Three scene-style templates (natural landscape, urban streetscape, and interior space) - fill in concrete details to generate a complete English prompt.
> Equipment Note: The camera, lens, and film models in this note's examples (Sony A7R V, Hasselblad X2D, Arri Alexa, RED V-Raptor, Leica Q3, Phase One XT, Fujifilm GFX, Kodak Portra, etc.) are **style tags** in prompts used to evoke corresponding tonal textures, not equipment recommendations or actual shooting setups.

## How to Use

Select a scene-type template and replace the `[ ]` placeholders with concrete details. The generated prompt follows the seven-field format and can be used directly for AI image generation.

> **Seven-Field Naming Convention**: To fit scene requirements, the templates in this note expand the Subject slot of the seven-field structure into "Landscape type / City type / Room type + detail fields." Although the total field count appears to exceed seven, it is simply a scene-specific expansion of the seven-field structure; refer to the B2-Prompt-Engineering note "Roles and Seven-Field Definitions" for canonical field definitions and naming.

---

## Template 1: Natural Landscape

Best for: landscape wallpapers, game environment concept art, stylized travel imagery, film establishing environments

```
[Landscape type: mountain/ocean/forest/desert/arctic/tropical], 
[Weather and time of day: golden hour/midnight/stormy/foggy], 
[Specific terrain features: rock formations/waterfalls/meadows/cliffs], 
[Atmospheric elements: mist/clouds/stars/northern lights], 
[Lighting: sun position/moonlight/diffused/filtered through], 
[Composition: shot size, perspective, foreground-midground-background layers], 
[Style: realism/painting/fantasy/sci-fi], 
[Camera/Quality: camera, lens, resolution, specific film or digital style]
```

Example 1 - Mountain Landscape:

```
towering snow-capped mountain peaks with a glacial lake in the valley below, 
golden hour sunset with warm orange and pink sky, 
scattered pine forests on the lower slopes, jagged rocky ridges, a small wooden cabin on the lakeshore with smoke rising from chimney, 
wispy clouds partially wrapping the peaks, light mist hovering over the lake surface, 
low-angle sunlight from the west casting long shadows, warm golden light on the peaks transitioning to cool blue in the shadows, 
extreme wide shot, slightly elevated perspective, foreground cabin leading to midground lake to background mountains, deep depth of field, 
photorealistic landscape, National Geographic style, 
shot on Sony A7R V, 16-35mm f/2.8 at 20mm, f/11, 8K, vivid natural colors
```

Example 2 - Forest:

```
ancient redwood forest with massive tree trunks, 
early morning blue hour with soft diffused light, 
moss-covered ground, ferns and mushrooms, a narrow winding dirt path, 
low-hanging fog between the trees, dust motes floating in light shafts, 
sunlight filtering through dense canopy creating dramatic god rays, dappled light pattern on forest floor, 
wide shot, eye level looking down the path, leading lines drawing eye into depth, 
dark fantasy forest, mystical and ethereal, 
shot on Hasselblad X2D, 21mm f/4, 8K, rich deep greens and golden light beams
```

Key Placeholder Guidelines:
- `Landscape type` defines the core visual anchor and must be specific.
- `Weather and time` is key to atmosphere and should work together with light color temperature.
- `Composition` must describe the foreground-midground-background layering.

---

## Template 2: Urban Streetscape

Best for: film location design, urban concept art, architectural photography, cyberpunk, vintage cityscapes

```
[City type: modern metropolis / old European town / Asian megacity / cyberpunk district / post-apocalyptic ruins], 
[Street level detail: shop fronts, signage, vehicles, pedestrians, infrastructure], 
[Time of day and weather: rain/night/rush hour/dawn], 
[Lighting: streetlights/neon/shop windows/car headlights/moonlight], 
[Composition: shot size, perspective, street depth, vanishing point], 
[Style: cinematic/photojournalistic/dystopian/vibrant], 
[Camera/Quality: camera, lens, resolution, color grading]
```

Example 1 - Neon City Night:

```
bustling Asian night market street lined with glowing food stalls and neon shop signs in Chinese characters, 
steam rising from noodle stalls, scattered pedestrians with umbrellas, parked scooters, hanging red lanterns, 
late night after rain, puddles reflecting colorful lights everywhere, humid atmosphere, 
vibrant neon lighting in red orange and blue, warm light spilling from shop interiors mixing with cool streetlight, 
wide shot, street-level perspective looking down the street toward vanishing point, leading lines of storefronts converging, 
cinematic night photography, Blade Runner inspired, 
shot on Arri Alexa, anamorphic lens, 8K, teal-orange color grade, subtle lens flare, film grain
```

Example 2 - Cyberpunk Alley:

```
narrow cyberpunk alley in a dystopian mega-city, 
cracked holographic billboards flickering overhead, tangled cables and pipes on building walls, a lone food vendor cart with steam, scattered debris and graffiti, 
perpetual twilight, light rain, puddles on cracked asphalt, 
neon pink and cyan light from signs, harsh underlight from vendor cart glowing green, reflections on wet surfaces, 
medium wide shot, low angle looking up the alley, vertical perspective emphasizing towering buildings, 
cyberpunk dystopian, gritty and atmospheric, 
shot on RED V-Raptor, 14mm wide-angle, 8K, high contrast, saturated neon colors, chromatic aberration
```

Example 3 - Old European Town at Dawn:

```
cobblestone street in a medieval Italian village, 
terracotta rooftops, ivy-covered stone walls, a small fountain in a piazza, an elderly man walking a dog, flower pots on window sills, 
early morning golden hour, clear sky with wispy clouds, 
warm directional sunlight from the east, long soft shadows from buildings, gentle fill light bouncing off warm-colored walls, 
medium wide shot, eye level looking toward the piazza, symmetrical street narrowing in the distance, 
travel photography, warm nostalgic European atmosphere, 
shot on Leica Q3, 28mm f/1.7, 8K, natural warm color palette, subtle film grain
```

Key Placeholder Guidelines:
- `City type` must specify both era and region (cyberpunk / medieval / modern / vintage).
- `Street level detail` drives visual richness - include at least 3 concrete elements.
- `Lighting` in urban scenes should combine multiple light sources (neon + streetlights + headlights + shopfront spill).

---

## Template 3: Interior Space

Best for: interior design concepts, film interior sets, architectural photography, residential and commercial spaces

```
[Room type: living room/studio/restaurant/warehouse/chapel/library], 
[Key furniture and decor: specific pieces, materials, textures], 
[Window/treatment: natural light source, curtains, view outside], 
[Atmospheric detail: plants, books, art, personal items], 
[Lighting: primary source (window/overhead/lamp), secondary fill, mood], 
[Composition: shot size, perspective from which corner, depth layers], 
[Style: interior design aesthetic, era], 
[Camera/Quality: camera, lens, white balance, resolution]
```

Example 1 - Modern Apartment Living Room:

```
spacious modern minimalist living room with floor-to-ceiling windows, 
a charcoal gray sectional sofa, walnut coffee table with art books, a single large abstract painting on white wall, 
morning sunlight streaming through large windows with sheer white curtains, view of city skyline beyond glass, 
a monstera plant in the corner, a ceramic vase with dried eucalyptus on the coffee table, architectural magazines stacked neatly, 
bright natural light flooding from east-facing windows, soft shadows from window mullions, warm ambient light bouncing off light wood floors, 
wide shot, standing near the window looking back into the room, deep depth of field from foreground plant to background sofa, 
modern interior design, Scandinavian minimalist, warm and airy, 
shot on Phase One XT, 28mm f/5.6, 8K, natural white balance, clean sharp details
```

Example 2 - Vintage Study:

```
old-fashioned wood-paneled library study, 
floor-to-ceiling dark mahogany bookshelves packed with leather-bound books, a large carved oak desk with green banker's lamp, leather wingback chair, brass globe on a stand, 
single tall window with heavy velvet drapes partially drawn, rain streaking down the glass, 
a crystal whiskey decanter on the desk, stacks of old letters tied with string, a vintage typewriter, a Persian rug with faded patterns, 
warm tungsten light from the banker's lamp casting a green glow on the desk surface, cool blue-gray light seeping through the window, 
medium shot, angled from the doorway looking into the room, desk as focal point with bookshelves receding into shadow, 
classic dark academia, rich and textured, 
Kodak Portra 800 film simulation, 35mm f/1.4, warm amber tones, visible film grain, 8K
```

Example 3 - Industrial-Chic Restaurant:

```
industrial-chic restaurant interior with exposed brick walls and steel beams, 
communal wooden tables with mismatched vintage chairs, Edison bulb pendant lights at varying heights over the bar, an open kitchen with copper pots hanging, a concrete bar top with reclaimed wood panel, 
large industrial steel-frame windows with no curtains, warm interior visible, 
potted herbs on the windowsill, chalkboard menu on the wall, wine bottles on reclaimed shelving, 
warm amber light from Edison bulbs overhead with hard shadows, cool window light balancing from the side, mixed warm-cool contrast, 
wide shot, standing at the entrance looking toward the bar, perspective lines from floor tiles and ceiling beams converging, 
industrial loft aesthetic, warm and textured, 
shot on Fujifilm GFX 100S, 23mm f/4, 8K, rich tonal range, detailed texture rendering
```

Key Placeholder Guidelines:
- `Room type` must name a specific spatial function (not a generic `a room`).
- `Key furniture` must include materials and colors (not just `a table`, write `a dark walnut dining table`).
- `Lighting` in interior scenes should distinguish between the primary key source and secondary fill light.
