# Kling Practical Prompt Templates
> Purpose (copy and paste directly): Ready-to-use prompts organized by scenario for generating shots in Kling; includes the official formula, tested templates, a first-to-last-frame prompt generator, and a camera language lexicon.
> Platform parameters and versions reflect a 2026-07 snapshot; refer to the official interface for the latest details.
> Version note (verified online as of 2026-07): Kling's current flagship is **3.0 / 3.0 Omni**. The 2.0 tested templates and 2.6 native audio-video syntax in this note are legacy-version templates, though their syntax direction remains valid; the claim that "2.6 was Kling's first native audio-video release" **requires verification**.

---

## 1. Kling Official Formula

```
Prompt = (Camera Language + Lighting) + Subject (Subject Description) + Subject Motion + Scene (Scene Description) + (Atmosphere)
```
Elements in parentheses are optional.

---

## 2. Kling 2.0 Tested Production Templates

### Parkour
```
A parkour athlete crosses narrow city rooftops at sunrise, effortlessly vaulting over gaps and brushing past flying birds, feet barely touching the surfaces. Shot on a wide-angle drone tracking their lateral movement, warm morning light casts soft shadows, with a fast-paced rhythm and an adrenaline-charged atmosphere throughout.
```

### Mounted Archery
```
From a drone perspective following behind, a Mongolian mounted archer gallops at full speed, drawing a bow and loosing an arrow. The background is open grassland plains with dust kicked up, dynamic shifting light and shadow, and overcast cloudy weather; the galloping horse creates motion blur, giving the shot a sense of high speed, intense tension, realism, and rich detail.
```

### Horror Corridor
```
Shot from behind over the shoulder, a person sprints in terror down the gloomy corridor of a Gothic mansion. Flickering candlelight and spine-chilling fog fill the air. The image is cold and terrifying.
```

### Spaceship
```
A slow-motion tracking shot glides smoothly through the corridor of a high-tech spaceship, where a young woman with short pink hair drifts and rotates gently in zero gravity, surrounded by flickering neon-lit holographic projections and control panels. Soft rim lighting outlines her silver spacesuit, creating a dreamy, futuristic image.
```

### Mage Fireball
```
In a close-up shot, a powerful mage holds a spinning fireball in his hand. The flames cast warm light across his focused gaze and rugged face against a dark, stormy enchanted forest, with sparks floating in the air, cinematic lighting, photorealistic rendering, and rich detail.
```

### Street Car Chase
```
In a frontal shot, two high-speed sports cars are pursued by a police helicopter flashing a searchlight as they tear through gleaming, reflective modern city streets. Captured as a fast-moving tracking shot using a stabilized gimbal to emulate handheld urgency, with shallow depth of field and cinematic 35mm framing.
```

### Sports Car Commercial
```
A sports car speeds along a winding coastal highway, tires occasionally drifting through corners, as the camera sweeps from the air down behind the vehicle to chase it continuously, holding a 5-meter distance behind the rear and keeping the car centered in frame; scenery along both sides rushes backward, the sea sparkles below, shot in a cinematic automotive commercial style with grand vistas, vivid colors, and intense dynamism.
```

### Peregrine Falcon Dive
```
A falcon dives from a cliff edge toward the sea, wings tucked tight, slicing cleanly through the wind. Shot on a telephoto lens with dramatic slow motion, bathed in cool early-morning light that creates a tense and majestic atmosphere.
```

### First-Person Roller Coaster
```
A roller coaster train climbs to a high peak and plunges steeply down, cars racing along the track at high speed. First-person POV with the camera flying mid-air, following right behind the coaster throughout the entire ride. Thrilling amusement-park ride style, vibrant colors, intense high-speed motion, crisp high definition, and sunlit lens flare.
```

### Cyberpunk Parkour
```
The protagonist chases through a bustling cyberpunk city as the surroundings constantly transform. Running at a steady pace and glancing back with a tense expression, the camera matches the protagonist's speed with slight shake to heighten urgency. The setting shifts from a crowded market to a narrow alley and then into an open plaza where the crowd scatters. Action-movie style, tight pacing, strong tonal contrast, and pronounced lighting shifts.
```

### Chef Cooking (Continuous Action)
```
A female chef stands at a modern kitchen counter holding tomatoes, eggs, seasoning bottles, a skillet, oil, and a stove, with the skillet already heating on the burner. She quickly picks up a tomato and begins slicing it, immediately pours the sliced tomato into the skillet, and right away grabs a nearby seasoning bottle to sprinkle spices into the pan. The entire action sequence completes smoothly within 5 seconds with no cuts or pauses, and transitions between movements remain natural and continuous.
```

### Tango Dance
```
A pair of professional dancers perform a passionate tango on stage. Starting from a still pose, they launch into a series of coordinated, precise steps. The camera orbits around the dancers, moving closer and pulling away to capture the details of their movement. Stage lights shift to the rhythm of the music while background lights flicker. Dance-film style, fluid and precise choreography, intense emotional expression, and dramatic lighting.
```

### Expression Shift
```
A man laughs happily at first, then suddenly turns furious, slams his fist onto the table, and stands up.
```

### Time-Lapse Passage
```
A girl sits quietly on a park bench and slowly walks out of frame as morning light transitions into harsh midday sun and then into dusk, the sky shifting from pink-orange to deep azure and then to violet-red; passersby leave flowing motion-blur trails in a locked-off shot, highlighting light and shadow creeping slowly across the bench's wood grain while falling leaves gather beneath the bench and swirl up in the wind.
```

### Sci-Fi Soldier
```
A sci-fi soldier in power armor scans a ruined cityscape, his visor glowing brightly. The camera pulls back with a dramatic zoom-out, featuring high-contrast lighting and flying sparks, creating a tense, dystopian atmosphere that is photorealistic and deeply cinematic.
```

---

## 3. Universal First-to-Last-Frame Prompt Generator (Available from 2.1+)

Send the first-frame image, the last-frame image, and the prompt below together to a multimodal model to generate the transition prompt bridging the two frames:

```
You are a top-tier creative video director and VFX concept artist. Your task is to design a transition process from the [Start Frame] to the [End Frame] for an AI video generation model.

Your core objective: conceive and clearly, concretely describe this dynamic visual transformation in a single paragraph.

When developing the concept, follow this creative framework:

Step 1: Analyze the Differences
Quickly assess the degree of difference between the [Start Frame] and the [End Frame].
Category A - Strong Continuity: The subject or scene is essentially the same, with only the state, style, or environment changing.
Category B - Dramatic Difference: The subject and scene are completely different.

Step 2: Choose a Transition Strategy
If Category A, prioritize an "in-place evolution" strategy.
If Category B, use a "camera-driven transition" strategy.

Step 3: Design Concrete Transformations (select and combine from the toolkit below)
Subject transformations: morphing shape, material replacement, wardrobe change, disintegration and reassembly, disappearing or appearing.
Environmental transformations: passage of time, seasonal change, spatial shift, transitioning from reality to fantasy.
Style/VFX transformations: image pixelating and reassembling, being engulfed by fire or water and emerging transformed, etc.

Output Rules:
Consolidate your final concept into a single cohesive paragraph. Keep the description concrete, direct, and visually vivid. Focus on "what we see" rather than "what we feel." Avoid vague metaphors and overly literary phrasing.
```

**Generated transition prompt example (in-place evolution):**
```
At the start of the shot, the young woman kneels low to the ground; as she slowly lifts her upper body, the bonsai pine behind her begins to grow silently, its trunk and branches visibly thickening and spreading outward while the peacock-feather ornaments on her skirt and hair bun unfurl in sync. Once she sits completely upright and shifts her gaze from the ground to straight ahead, the background lighting shifts from soft diffused light to a bright spotlight, outlining her silhouette and the grown pine tree more crisply, while the standalone decorative garden rock beside her merges seamlessly with the pine's roots to form a stone seat beneath her. Throughout the process, the camera pans very slowly to the left, ultimately centering both the figure and the grown tree in frame to complete the compositional shift.
```

**Generated transition prompt example (camera-driven transition):**
```
The shot opens focused on a colorful silk ribbon fluttering at the fox spirit's waist; as an unseen gust of wind rises, the ribbon breaks free and flies upward and deep into the frame. The camera immediately launches into a smooth arcing move, tracking the ribbon closely. At high speed, the silk texture of the ribbon gradually dissolves, its vibrant colors fading and bleeding together into a single, flowing stroke of dense ink. At the same time, the pavilions and terraces in the background are swiftly replaced through motion blur by a churning sea of gray clouds. Once the ribbon transforms completely into a bold ink trail, fine black scale textures emerge across its surface, stretching and swelling through the mist to evolve into a dragon's body. The camera pushes forward and tilts up along this ribbon-turned-dragon body, finally breaking through the clouds to lock onto the massive, majestic dragon head in the [End Frame], its pair of golden eyes blazing bright amid the brooding sea of clouds.
```

---

## 4. Native Audio-Video Syntax (Introduced in 2.6, Continued in 3.0 / 3.0 Omni)

> Note: The claim that "2.6 was the first native audio-video version (launched 2025-12)" comes from independent tech blogs and **requires verification**; the syntax direction itself is genuine, though you should refer to the latest official documentation when using it.

### Native Audio-Video Prompt Formula
```
[What You Want to See] + [What Action Happens] + [What Sound You Want to Hear]
```

### Structured Multi-Character Dialogue Format
```
[Character A: Agent in Black] [Character B: Female Assistant]

The agent in black slams his hand down onto the table. [Agent in Black, raspy, low voice, shouting angrily]: "Where is the truth?"
Immediately after, [Female Assistant, clear voice, fearful]: "I'm scared."
```

### Podcast Conversation
```
A woman and a man are having a podcast conversation. The woman speaks first, pauses after finishing her line, and the man continues speaking.

The woman says: "Why do you always work overtime until late at night?", then the speaker switches and the man replies with a laugh: "Because I make decisions during the day, and I'm responsible for changing those decisions at night.", and the two clap and burst out laughing together.
```

### Character Speaking on Camera
```
A young woman, casually dressed, Asian features, with a cozy living room in the background, sits on a sofa and softly says: "I have a secret, Kling 2.6 is coming."
```

---

## 5. Kling Camera Language Lexicon (For Mix-and-Match Combinations)

```
Camera Movement: push in / dolly in, pull out / dolly out, pan / tilt, track / truck, crane up / pedestal up, crane down / pedestal down, crash push-in, fast push-in, slow push-in, crash pull-out, fast pull-out, slow pull-out, follow pan, follow push-in, follow pull-out, follow crane-up, follow crane-down, slow motion movement, locked-off camera, truck left, truck right, orbit / arc around, dolly backward, dolly forward, zoom in, zoom out

Camera Angle: front angle, side angle, rear angle, eye-level shot, low-angle shot (tilted up), high-angle shot (tilted down), high-altitude shot, low-position shot, low-angle perspective, ground-level shot, background bokeh / shallow background, telephoto lens shot, top-down / overhead shot, aerial shot, depth of field

Shot Scale / Distance: extreme long shot, long shot, wide establishing shot, full shot, medium-full shot, medium shot, medium close-up / waist-up shot, close-up, tight close-up, extreme close-up

Image Quality: ultra-HD, best quality, masterpiece, 8K, rich detail, photorealistic

Character Expression: joyful smile, sorrowful tears, focused expression, sweet embrace, angry argument, affectionate gaze, excited cheering, weary figure
```

---

## 6. Kling High-Quality Realism Boosters (Insert into Any Prompt to Enhance)

### Material & Texture Modifiers
```
"matte stainless steel surface with fine micro-scratches and condensation droplets"
"frosted ceramic", "wet obsidian", "yellowed vintage parchment"
"latex slightly indenting under fingertip pressure"
"fluffy wool with fiber tips trembling gently in a breeze"
"floating dust motes slowly swirling inside an angled sunbeam"
"raindrops striking an acrylic panel and scattering into fine water droplets"
```

### Lens Physics Parameters
```
"Canon EF 50mm f/1.2L USM, noticeable chromatic aberration at edges, soft out-of-focus bokeh rendering wide open at f/1.4"
"shutter speed 1/60s, aperture f/2.8, ISO 800, subtle handheld micro-shake causing 0.3-pixel motion blur"
```

### Environmental Interaction Modifiers

> Revision note: The original version contained pseudo-precise numbers such as "34.2 degrees C" and "0.1mm amplitude" (rhetorical rather than physical parameters); these were removed on 2026-07-09, retaining qualitative descriptions only.

```
"brass doorknob warming from human touch, a thin mist of condensation forming and slowly evaporating on its surface"
"low-frequency drumbeats causing subtle resonance in the window glass while curtain tassels sway in sync"
```
