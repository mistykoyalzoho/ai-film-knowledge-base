# Shot Scale System

> Purpose (Quick Reference + Deep Dive): First use the eight-level shot scale contract to lock the subject's relative size within the frame, then choose shot-scale progressions according to the narrative task. Establishing, reaction, insert, and empty shots from the legacy note are preserved as shot-function case studies, but they no longer masquerade as shot scales; coverage responsibilities are governed by A1-02, and temporal sampling is governed by A1-05.
> Scope: This note covers "why to choose a scale and what goes wrong when you pick the wrong one" (decisions + pitfalls); for exact Dreamina camera and lighting prompt phrasing, see the "Complete Dreamina Camera & Lighting Glossary" in the B3-Platform-Practice group.

## Eight-Level Shot Scale Contract (Unified Logging Fields)

<img src="../../../docs/assets/knowledge/shot-scale-ladder.svg" width="100%" alt="Progressive diagram of a human subject's frame proportion across eight shot scales" />

> [!important] Standardize Fields Before Discussing Aesthetics
> Shot scale boundaries vary slightly across countries, crews, and textbooks. This library uses the subject's frame proportion and body crop as the observable standard. Formal storyboards should prioritize recording the single standard abbreviation; full names and informal aliases serve only as reading aids.

![Shot Scale System: Eight-Level Shot Scale Contract (Unified Logging Fields) (18-controlled-shot-scale, original teaching illustration)](../../../docs/assets/examples/photorealistic/camera-language-mechanisms/18-controlled-shot-scale.png)

| Standard Code | Full Name | Observable Boundary | Do Not Confuse With |
|---|---|---|---|
| EWS / ELS | Extreme Wide Shot / Extreme Long Shot | Human figure only provides scale; environment dominates | Establishing shot (a function) |
| WS / LS | Wide Shot / Long Shot | Full body visible; environment still carries action information | Empty shot (whether people are present) |
| FS | Full Shot | Subject's full body becomes the primary framing unit | Master shot (coverage responsibility) |
| MLS / MWS | Medium Long Shot / Medium Wide Shot | Roughly knees or mid-thigh up; "Cowboy shot" is a production alias only | Two-shot (headcount) |
| MS | Medium Shot | Roughly waist up | Shot/reverse shot (editing sequence relationship) |
| MCU | Medium Close-Up | Roughly chest up | Over-the-shoulder / OTS (camera placement relationship) |
| CU | Close-Up | Face or key subject dominates the frame | Insert shot (coverage responsibility) |
| ECU / XCU | Extreme Close-Up | Eye, mouth, fingers, or small detail fills the frame | Slow motion (temporal treatment) |

> BCU / Choker may be used in specific crew contracts as optional aliases between CU and ECU, but they are not mandatory fields across the library. Because informal terms like "close-up" or "detail" are often conflated in casual usage, formal machine-readable fields must always use CU or ECU to avoid ambiguity.

### Functional Shot Ownership Calibration

- Establishing, Master, Single, Two-shot, Group, OTS, Shot/Reverse, Insert, Cutaway, Reaction: belong to the coverage system in A1-02.
- Slow motion, Fast motion, Time-lapse, Step printing: belong to the temporal sampling system in A1-05.
- The existing "Insert / Empty / Establishing / Reaction" entries below are retained as historical case studies and cross-note quick references; read them as "shot functions," not as part of the eight-level shot scale.

## Legacy Comprehensive Quick Reference (Identification Lexicon, Not Shot-Scale Count)

> [!boundary] Why This Section Still Keeps 14 Entries
> The first 10 entries preserve the finer-grained reading distinctions from the legacy library; machine execution still follows the eight-level fields at the top of this note. Insert, Empty, Establishing, and Reaction shots are shot functions belonging to coverage responsibilities in A1-02; they remain here only for backward compatibility with legacy links and existing visual assets.

| Shot Term | Standard Designation | Core Definition | Visual & Emotional Effect | Narrative / Spatial Function | Common Examples | Common Mistakes |
|---|---|---|---|---|---|---|
| Extreme Wide / Extreme Long Shot | Extreme wide shot / Extreme long shot | Figure is tiny; environment dominates | Loneliness, insignificance, epic scale, sense of fate | Establishes world scale; shows character swallowed by space | *Lawrence of Arabia*, *Dune*, *Mad Max: Fury Road* | Shooting grand spectacle with no character goal turns it into a scenic postcard |
| Wide / Long Shot | Long shot / Wide shot | Full body visible; environment remains important | Maintains distance; observes action | Clarifies spatial relationships between character, terrain, allies/foes, and obstacles | *The Martian*, *Seven Samurai* | Holding a wide shot too long weakens performance detail |
| Full Shot | Full shot | Subject's full body occupies the main frame | Clear action; complete body language | Shows blocking, fighting, dance, and group dynamics | *Pulp Fiction*, *Crouching Tiger, Hidden Dragon* | Cutting too rapidly breaks action continuity |
| Medium Long Shot | Medium long shot | Knees or mid-thigh up | Balances posture and facial expression | Dialogue, standoffs, gun draws, power dynamics in stance | *The Good, the Bad and the Ugly*, *The King's Speech* | Treating it like a standard medium shot loses physical momentum |
| Medium Shot | Medium shot | Waist up | Most neutral conversational distance | Dialogue coverage, character interaction, exposition | *The Social Network*, *The Godfather* | Over-reliance makes the visuals look flat and televisual |
| Medium Close-Up | Medium close-up (MCU) | Chest up | Intimate while retaining slight distance | Tracks subtle expression shifts while keeping a bit of environment | *No Country for Old Men*, *Marriage Story* | Insufficient background context weakens spatial orientation |
| Close-Up | Close-up / Close shot | Face or key object dominates | Heightens emotion, reactions, and decisive moments | Brings the audience inside the character's inner state | *The Silence of the Lambs*, *In the Mood for Love* | Abusing close-ups without emotional buildup feels cheap |
| Detail Shot | Close-up / Detail shot | Key localized part is isolated | Focuses attention; increases psychological pressure | Points to clues, wounds, tokens, or weapons | *Psycho*, *Zodiac* | Giving every prop a close-up dilutes emphasis |
| Big Close-Up | Big close-up | Tighter on the face; forehead or chin may be cropped | Intense intimacy, claustrophobia, interrogation feel | Captures micro-expressions and the brink of breakdown | *The Blair Witch Project*, *Black Swan* | Feels stiff and artificial without strong performance support |
| Extreme Close-Up | Extreme close-up | Tiny detail such as an eye, mouth, fingers, or trigger | Tension, obsession, visceral physicality | Translates psychological shifts into physical details | *Black Swan*, *Requiem for a Dream* | Mistaking ECU for an automatic "prestige" ornament |
| Insert Shot | Insert shot | Cut-in on an object or detailed action | Gives information a clear landing point | Shows evidence, timers, buttons, or photographs | Spinning top in *Inception*, gadgets in *James Bond* | Too many inserts interrupt the dramatic flow |
| Empty Shot | Empty shot / Cutaway | Frame of a space or object with no main character | Pause, lingering resonance, waiting, desolation | Builds atmosphere, transitions scenes, implies character absence | Yasujiro Ozu's "pillow shots" | Inserting them merely for "arthouse vibes" feels hollow |
| Establishing Shot | Establishing shot | Opens a scene by defining location and space | Tells the audience where they are | Establishes geography, time, and social milieu | City opening in *Blade Runner*, vistas in *The Lord of the Rings* | Using one mechanically at the start of every scene drags pacing |
| Reaction Shot | Reaction shot | Captures a character's response to an event | Emotional transfer; audience identification | Shows how a character processes the spectacle before or as we see the spectacle itself | Steven Spielberg's *Jurassic Park*, *E.T. the Extra-Terrestrial* | A reaction mismatched to the event feels fake |

> Terminology Calibration: Standardize on "Close-Up = Close-up / Close shot; Medium Close-Up = Medium close-up (MCU)". `MCU` maps exclusively to Medium Close-Up and must never be used to label a full Close-Up.

## Item-by-Item Visuals (Single Frames)

> [!visual-note] Usage Boundary
> The images below are original photorealistic visual illustrations created for this guide to build an intuitive feel for shot scales. They are not screenshots from specific films and do not replace real-world camera placement, aspect ratio, or lens testing. Each image explains a single concept, with its name and focal point labeled directly inside the frame.

### Extreme Wide Shot / Extreme Long Shot

![Shot Scale System: Extreme Wide Shot / Extreme Long Shot (A1-01-01-extreme-wide-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-01-extreme-wide-shot.jpg)

### Wide Shot / Long Shot

![Shot Scale System: Wide Shot / Long Shot (A1-01-02-long-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-02-long-shot.jpg)

### Full Shot

![Shot Scale System: Full Shot (A1-01-03-full-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-03-full-shot.jpg)

### Medium Long Shot

![Shot Scale System: Medium Long Shot (A1-01-04-medium-long-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-04-medium-long-shot.jpg)

### Medium Shot

![Shot Scale System: Medium Shot (A1-01-05-medium-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-05-medium-shot.jpg)

### Medium Close-Up

![Shot Scale System: Medium Close-Up (A1-01-06-medium-close-up, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-06-medium-close-up.jpg)

### Close-Up

![Shot Scale System: Close-Up (A1-01-07-close-up, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-07-close-up.jpg)

### Detail Shot

![Shot Scale System: Detail Shot (A1-01-08-detail-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-08-detail-shot.jpg)

### Big Close-Up

![Shot Scale System: Big Close-Up (A1-01-09-big-close-up, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-09-big-close-up.jpg)

### Extreme Close-Up

![Shot Scale System: Extreme Close-Up (A1-01-10-extreme-close-up, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-10-extreme-close-up.jpg)

### Insert Shot

![Shot Scale System: Insert Shot (A1-01-11-insert-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-11-insert-shot.jpg)

### Empty Shot

![Shot Scale System: Empty Shot (A1-01-12-empty-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-12-empty-shot.jpg)

### Establishing Shot

![Shot Scale System: Establishing Shot (A1-01-13-establishing-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-13-establishing-shot.jpg)

### Reaction Shot

![Shot Scale System: Reaction Shot (A1-01-14-reaction-shot, original teaching illustration)](../../../docs/assets/examples/photorealistic/shot-size/A1-01-14-reaction-shot.jpg)

### Shot-Scale Selection Decision Logic

Character Situation -> Spatial Relationship -> Emotional Distance -> Information Reveal Order -> Shot Scale

---

## Deep Dive Layer (Why It Works, Case Studies, AI Translation)

Pacing and transition deep-dive entries: Slow Motion / Reaction Shot / Empty Shot / Extreme Long Shot. Definitions already covered in the quick-reference table are not repeated; only underlying principles, case studies, and AI conversions are kept here.

Credibility Rating: ✅ Verified (cross-confirmed across multiple sources) / ⚠️ Partially Verified (core facts confirmed, some details pending verification) / ❓ Unverified (single source, lead only). Case studies strictly follow the format "Film Title + Year + Director + DP + Specific Sequence" with no fabrication.

### Slow Motion

```text
Core Principle:           Shooting at a frame rate higher than projection speed (e.g., 48/96/120fps) and playing back at 24fps stretches unit time, unfolding and magnifying fleeting actions or emotions so the audience can gaze upon moments normally too brief to register, lending them ritual weight and emotional gravity.
Visual Effect:            Motion is slowed and elongated, details are magnified, and the image takes on a "frozen-in-time" texture, often paired with lyrical music.
Emotional Function:       Contemplative gaze, longing, pathos, romance, fate, sanctification of a moment.
Narrative Function:       Amplifies key emotional beats, marks memory/trauma points, supports lyrical montage, delays climax to build tension.
Best Used For:            Pivotal emotional moments, memory/trauma flashbacks, romantic lyricism, poeticized violence/action, delaying a climax.
Avoid When:               Everyday scenes requiring realistic pacing, plot-driving dialogue (slow motion drags), or overuse that feels cheap.
Real Case Study:          In the Mood for Love (2000), directed by Wong Kar-wai, DP Christopher Doyle & Mark Lee Ping-bing -- slow-motion passages of Chow Mo-wan and Su Li-zhen brushing past each other in narrow alleys and corridors, set to Shigeru Umebayashi's "Yumeji's Theme", crystallizing ambiguous and repressed longing.
Source Links:             https://en.wikipedia.org/wiki/In_the_Mood_for_Love ; https://www.studiobinder.com/blog/different-types-of-camera-movements-in-film/
Credibility Rating:       ✅ Verified
AI Storyboard Translation: Shot scale: MS/CU; frame rate: high-frame-rate capture (48-120fps) played back slow; camera movement: static or ultra-slow push-in; duration: 2s real-time action -> 4-6s playback. Shot note: "Slow motion, crystallizing the emotional beat, paired with lyrical music."
AI Image Prompt:          slow motion aesthetic, suspended frozen-in-time moment, dreamy elongated instant, cinematic slow-motion still, soft lyrical mood
AI Video Prompt:          slow motion, high frame rate 96fps played back slow, time-stretched emotional instant, dreamy lyrical suspension, graceful slowed movement
Searchable Keywords:      slow motion, slow mo, high frame rate, overcrank, frozen emotion, time-stretched
Related Concepts:         Whip Pan (see A1-03 in this group), Push-In (see A1-03 in this group), Empty Shot, Reaction Shot
Common Mistakes:          Slow motion for its own sake -- unmotivated slow playback drags pacing; forgetting that slow motion requires matching music or sound design to hold up.
Open Questions:           Exact shooting frame rate for the alley slow-motion sequence in In the Mood for Love awaits verification from DP interviews.
```

### Reaction Shot

```text
Core Principle:           How strongly an audience feels a spectacle depends in part on seeing how someone else is shaken by it -- the character's reaction becomes an emotional anchor and conduit for empathy. Showing the reaction before (or alongside) the spectacle magnifies its weight and aligns the viewer with the character, a signature Steven Spielberg technique.
Visual Effect:            Establishes a causal link between the off-screen spectacle and the character's upturned, awestruck face; pupils and micro-expressions act as the "measuring gauge" of the spectacle.
Emotional Function:       Identification, wonder, awe, empathy, anticipation.
Narrative Function:       Uses character reaction to set the emotional key for the spectacle, amplifies event impact, builds an emotional alliance between viewer and character.
Best Used For:            First reveal of a spectacle, major dramatic shocks, moments needing deep audience empathy, discoveries seen through a child's eyes.
Avoid When:               The reaction adds no new information (gratuitous cutting), pacing demands direct action, or the actor's reaction feels hollow.
Real Case Study:          (1) Jurassic Park (1993), directed by Steven Spielberg, DP Dean Cundey -- when the characters first spot the Brachiosaurus, the cut leads with/pairs their awestruck upturned faces before revealing the dinosaur, drawing the audience in through them. (2) E.T. the Extra-Terrestrial (1982), directed by Steven Spielberg, DP Allen Daviau -- children's reaction shots facing E.T. serve as the primary channel for emotional identification.
Source Links:             https://en.wikipedia.org/wiki/Jurassic_Park_(film) ; https://en.wikipedia.org/wiki/E.T._the_Extra-Terrestrial
Credibility Rating:       ✅ Verified
AI Storyboard Translation: Shot scale: alternating CU reaction + FS/WS spectacle; camera movement: gentle push-in on the reaction; duration: 2-3s reaction + 3-4s spectacle. Shot note: "Lead with or sync the reaction shot, using the character's expression to calibrate the spectacle."
AI Image Prompt:          reaction shot, character's awestruck face lit by off-screen wonder, wide eyes looking up, awe and disbelief, emotional anchor framing
AI Video Prompt:          reaction shot, slow push-in on character's stunned upturned face, then reveal the spectacle, awe and wonder through their expression
Searchable Keywords:      reaction shot, Spielberg method, spectacle immersion, awe reaction, emotional anchor
Related Concepts:         Rack Focus (see A1-05 in this group), Push-In (see A1-03 in this group), Slow Motion, Empty Shot
Common Mistakes:          Showing only the spectacle without a reaction -- the spectacle loses its emotional scale; overacted or blank reactions break immersion.
Open Questions:           The exact scholarly origin of the named term "Spielberg method" remains to be verified (the technique itself is multi-source confirmed, while the label's coinage needs citation).
```

### Empty Shot / Pillow Shot

```text
Core Principle:           Inserting shots devoid of characters or plot-advancing action between narrative passages interrupts forward momentum and creates breathing room for emotion to settle -- akin to "pillow words" (makurakotoba) in haiku -- allowing viewers to step back from the characters, savor the previous beat's aftertaste, and gather tension for what comes next.
Visual Effect:            Empty hallways, hanging laundry, still lifes, or quiet landscapes -- unpeopled frames with calm composition and low information density.
Emotional Function:       Negative space, lingering resonance, Zen stillness, solitude, passage of time, emotional settling.
Narrative Function:       Transition and buffer between scenes, pacing modulation, externalizing inner state through environment, marking the passage of time.
Best Used For:            Scene transitions, moments needing emotional decompression, Eastern negative-space aesthetics, conveying quiet passage of time or everyday stillness.
Avoid When:               Pacing must drive tightly forward, high-density suspense progression, or purposeless "filler shots."
Real Case Study:          Yasujiro Ozu's "pillow shots" -- Tokyo Story (1953), directed by Yasujiro Ozu, DP Yuharu Atsuta -- inserting empty corridors, drying laundry, and landscapes between scenes as emotional buffers and negative space, a hallmark of Ozu's rhythmic grammar.
Source Links:             https://en.wikipedia.org/wiki/Tokyo_Story ; https://en.wikipedia.org/wiki/Yasujir%C5%8D_Ozu
Credibility Rating:       ✅ Verified
AI Storyboard Translation: Shot scale: FS/MS empty space; camera movement: static; duration: 2-4s. Shot note: "Empty shot (pillow shot), negative-space buffer between sequences, emotional settling."
AI Image Prompt:          empty shot / pillow shot, quiet unoccupied space, still landscape or corridor, low information calm composition, contemplative negative space
AI Video Prompt:          static empty shot, quiet unoccupied scene held for a beat, still life or empty corridor, contemplative pause between scenes
Searchable Keywords:      empty shot, pillow shot, negative space, Yasujiro Ozu, contemplative pause, still life transition
Related Concepts:         Slow Motion, Pull-Out (see A1-03 in this group), Negative Space (see A1-04 in this group), Reaction Shot
Common Mistakes:          Dropping in empty shots randomly as "transition wallpaper" -- without emotional logic they only drag pacing; mistimed placement or duration breaks rhythm.
Open Questions:           The earliest scholarly attribution of the term "pillow shot" (commonly credited to Noel Burch) awaits primary citation confirmation.
```

### Extreme Long Shot / Establishing Scale

```text
Core Principle:           The human figure occupies a tiny fraction of the frame while environment and landscape dominate entirely. Visually, monumental reference points (deserts, megastructures, cities) dwarf the character; psychologically, this triggers a sense of smallness and awe in the "individual vs. vastness" dynamic.
Visual Effect:            Characters appear as specks placed within expansive terrain or colossal architecture; the environment is the true subject, creating stark scale disparity.
Emotional Function:       Insignificance, awe, solitude, epic grandeur, fate, the unknown.
Narrative Function:       Establishes world scale and geography, marks epic chapters, underscores human fragility against fate or nature.
Best Used For:            Opening world-building, epic/post-apocalyptic/sci-fi vistas, expressing solitude and insignificance, geographic transitions.
Avoid When:               Intimate emotional detail is needed, interior dialogue scenes, or tight close-range sequences.
Real Case Study:          (1) Mad Max: Fury Road (2015), directed by George Miller, DP John Seale -- extreme wide desert shots establish the vast scale of the wasteland. (2) Dune (2021), directed by Denis Villeneuve, DP Greig Fraser -- expansive desert and colossal sandworm vistas dwarf the figures to establish epic scale.
Source Links:             https://www.studiobinder.com/blog/types-of-camera-shots-sizes-in-film/ ; https://en.wikipedia.org/wiki/Mad_Max:_Fury_Road
Credibility Rating:       ✅ Verified
AI Storyboard Translation: Shot scale: EWS (figure occupies less than 1/10 of frame); focal length: wide-angle; camera placement: high/distant or ultra-far; camera movement: static or ultra-slow lateral drift; duration: 4-6s. Shot note: "Extreme wide shot, establishing world scale and dwarfing the character."
AI Image Prompt:          extreme long shot, tiny human figure dwarfed by vast landscape, epic monumental scale, immense environment dominating frame
AI Video Prompt:          extreme wide shot, vast epic landscape, tiny figure moving through immense environment, slow majestic drift, sense of awe and insignificance
Searchable Keywords:      extreme long shot, establishing shot, epic scale, human insignificance, vast landscape
Related Concepts:         High-Angle Shot (see A1-02 in this group), Pull-Out (see A1-03 in this group), Negative Space / Subject Scale & Spatial Relationships (see A1-04 in this group)
Common Mistakes:          Making the figure so small it disappears entirely (losing the narrative anchor); staying in extreme wide shots without cutting closer, causing emotional detachment.
Open Questions:           Specific wide-angle focal lengths and IMAX aspect ratios used in the Dune desert wide sequences await technical documentation refinement.
```
