# Shot Scale System

> Purpose (Quick Reference + Deep Dive): First use the eight-level shot scale contract to lock the subject's relative size within the frame, then design shot-scale progressions to serve the narrative task. Establishing, reaction, insert, and empty/pillow shots from the legacy note are preserved as shot-function case studies, but they no longer masquerade as shot scales; coverage responsibilities are governed by A1-02, and temporal sampling is governed by A1-05.
> Scope: This note covers why to choose each scale and what breaks when you pick the wrong one (decisions + pitfalls); for Dreamina-specific camera and lighting prompt phrasing, see *Dreamina Camera Movement and Lighting Glossary* (B3-13) in `B3-Platform-Practice`.

## Eight-Level Shot Scale Contract (Unified Logging Fields)

<img src="../../../docs/assets/knowledge/shot-scale-ladder.svg" width="100%" alt="Progressive diagram of a human subject's frame proportion across eight shot scales" />

> [!important] Standardize Fields Before Discussing Aesthetics
> Shot-scale boundaries vary slightly across countries, crews, and textbooks. This library uses the subject's frame proportion and body crop as the observable standard. Formal storyboards should record the canonical abbreviation as the primary field; full names and informal aliases serve only as reading aids.

![Shot Scale System: Eight-Level Shot Scale Contract (Unified Logging Fields) (18-controlled-shot-scale, original teaching illustration)](../../../docs/assets/examples/photorealistic/camera-language-mechanisms/18-controlled-shot-scale.png)

| Standard Code | Full Name | Observable Boundary | Do Not Confuse With |
|---|---|---|---|
| EWS / ELS | Extreme Wide Shot / Extreme Long Shot | Human figure only provides scale; environment dominates | Establishing shot (narrative function) |
| WS / LS | Wide Shot / Long Shot | Full body visible; environment still carries action context | Empty / pillow shot (presence or absence of people) |
| FS | Full Shot | Subject's full body becomes the primary framing unit | Master shot (coverage responsibility) |
| MLS / MWS | Medium Long Shot / Medium Wide Shot | Roughly knees or mid-thigh up; "cowboy shot" is a production alias only | Two-shot (headcount) |
| MS | Medium Shot | Roughly waist up | Shot/reverse-shot (editorial sequence relationship) |
| MCU | Medium Close-Up | Roughly chest up | Over-the-shoulder / OTS (camera placement relationship) |
| CU | Close-Up | Face or key subject dominates the frame | Insert shot (coverage responsibility) |
| ECU / XCU | Extreme Close-Up | Eye, mouth, fingers, or small detail fills the frame | Slow motion (temporal manipulation) |

> `BCU` (Big Close-Up) / Choker may be used in specific crew contracts as optional aliases between `CU` and `ECU`, but they are not mandatory fields across the library. Because casual terms like "close-up" and "detail shot" are frequently conflated, machine-readable shot sheets must always log `CU` or `ECU` to prevent ambiguity.

### Functional Shot Ownership Calibration

- Establishing, Master, Single, Two-shot, Group, OTS, Shot/Reverse, Insert, Cutaway, Reaction: belong to the coverage system in A1-02.
- Slow motion, Fast motion, Time-lapse, Step printing: belong to the temporal sampling system in A1-05.
- The existing "Insert / Empty / Establishing / Reaction" entries below are retained as historical case studies and cross-note quick references; read them as "shot functions," not as part of the eight-level shot scale.

## Legacy Comprehensive Quick Reference (Identification Lexicon, Not Shot-Scale Count)

> [!boundary] Why This Section Still Keeps 14 Entries
> The first 10 entries preserve the finer-grained reading distinctions from the legacy library; machine execution still follows the eight-level fields at the top of this note. Insert, Empty, Establishing, and Reaction shots are shot functions belonging to coverage responsibilities in A1-02; they remain here only for backward compatibility with legacy links and existing visual assets.

| Shot Term | Standard Code / Alias | Core Definition | Visual & Emotional Effect | Narrative / Spatial Function | Common Examples | Common Mistakes |
|---|---|---|---|---|---|---|
| Extreme Wide / Extreme Long Shot | `EWS` / `ELS` | Figure is tiny; environment dominates | Solitude, insignificance, epic scale, sense of fate | Establishes world scale; shows character dwarfed by space | *Lawrence of Arabia*, *Dune*, *Mad Max: Fury Road* | Shooting grand spectacle with no character objective turns it into a scenic postcard |
| Wide / Long Shot | `WS` / `LS` | Full body visible; environment remains active | Observational distance; legible movement | Clarifies spatial relationships among character, terrain, allies/foes, and obstacles | *The Martian*, *Seven Samurai* | Holding a wide shot too long flattens performance detail |
| Full Shot | `FS` | Subject's full body occupies the primary vertical frame | Clear physical action; complete body language | Carries blocking, combat, dance, and ensemble choreography | *Pulp Fiction*, *Crouching Tiger, Hidden Dragon* | Cutting too rapidly fractures physical continuity |
| Medium Long Shot | `MLS` / `MWS` (Cowboy) | Knees or mid-thigh up | Balances posture, gesture, and facial expression | Standoffs, draws, power dynamics in stance, kinetic dialogue | *The Good, the Bad and the Ugly*, *The King's Speech* | Framing it like a standard medium shot loses physical momentum |
| Medium Shot | `MS` | Waist up | Most neutral conversational distance | Dialogue coverage, character interaction, grounded exposition | *The Social Network*, *The Godfather* | Over-reliance makes visuals feel flat and televisual |
| Medium Close-Up | `MCU` | Chest up | Intimate while retaining breathing room | Tracks subtle expression shifts without losing environmental context | *No Country for Old Men*, *Marriage Story* | Starving the frame of background cues weakens spatial orientation |
| Close-Up | `CU` | Face or key subject dominates | Heightens emotion, reactions, and decisive turns | Pulls the audience inside the character's internal state | *The Silence of the Lambs*, *In the Mood for Love* | Overusing close-ups without emotional buildup feels manipulative |
| Detail Shot | `CU` / Detail | Key localized element isolated | Sharpens focus; concentrates psychological pressure | Highlights clues, wounds, tokens, or weapons | *Psycho*, *Zodiac* | Giving every prop a detail shot dilutes emphasis |
| Big Close-Up | `BCU` / Choker | Tighter on the face; forehead or chin may be cropped | Intense intimacy, claustrophobia, interrogation pressure | Captures micro-expressions and the brink of breakdown | *The Blair Witch Project*, *Black Swan* | Feels stiff and artificial without disciplined acting |
| Extreme Close-Up | `ECU` / `XCU` | Tiny detail such as an eye, mouth, fingers, or trigger | Visceral tension, obsession, heightened physicality | Translates inner shifts into tactile micro-details | *Black Swan*, *Requiem for a Dream* | Treating ECU as an automatic "prestige" flourish |
| Insert Shot | Insert (Coverage) | Cut-in on an object or specific hand action | Gives crucial information an unmistakable landing point | Shows evidence, timers, switches, or photographs | Spinning top in *Inception*, gadgets in *James Bond* | Too many inserts chop up dramatic momentum |
| Empty Shot / Pillow Shot | Cutaway / Pillow Shot | Unoccupied space or object without a principal character | Pause, lingering resonance, waiting, stillness | Builds atmosphere, transitions scenes, implies absence | Yasujiro Ozu's pillow shots | Inserting empty frames purely for "arthouse vibes" feels hollow |
| Establishing Shot | Establishing (Coverage) | Opens a scene by anchoring location and geography | Grounds the audience spatially | Establishes geography, time of day, and social milieu | City opening in *Blade Runner*, vistas in *The Lord of the Rings* | Opening every scene mechanically with an establishing shot drags pacing |
| Reaction Shot | Reaction (Coverage) | Captures a character's response to an event | Emotional transfer; viewer alignment | Calibrates the emotional weight of a spectacle before or alongside its reveal | Steven Spielberg's *Jurassic Park*, *E.T. the Extra-Terrestrial* | A reaction out of sync with the stimulus breaks belief |

> Terminology Calibration: Keep **Close-Up (`CU`)** (face or primary subject dominates) distinct from **Medium Close-Up (`MCU`)** (chest up). Never use `MCU` to label a full Close-Up.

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
Core Principle:           Overcranking above projection speed (e.g., 48/96/120fps) and playing back at 24fps stretches screen time relative to real time, unfolding fleeting actions and micro-expressions so viewers can dwell on moments normally too brief to register, lending them ritual gravity and emotional weight.
Visual Effect:            Motion elongates and details stand out sharply, giving the frame a suspended, frozen-in-time quality often supported by lyrical scoring.
Emotional Function:       Contemplative gaze, longing, pathos, romance, fate, sanctification of a fleeting beat.
Narrative Function:       Amplifies pivotal emotional beats, marks memory or trauma, sustains lyrical montage, delays climax to heighten tension.
Best Used For:            Pivotal emotional turns, memory/trauma flashbacks, romantic lyricism, stylized or poeticized action, delaying a climax.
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
Core Principle:           How strongly an audience feels a spectacle depends heavily on seeing someone else shaken by it -- the character's reaction becomes an emotional anchor and conduit for empathy. Leading with (or pairing) the reaction before revealing the spectacle magnifies its scale and aligns viewer with character, a signature technique often called the "Spielberg face."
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
Searchable Keywords:      reaction shot, Spielberg face, spectacle immersion, awe reaction, emotional anchor
Related Concepts:         Rack Focus (see A1-05 in this group), Push-In (see A1-03 in this group), Slow Motion, Empty Shot
Common Mistakes:          Showing only the spectacle without a reaction -- the spectacle loses emotional scale; overacted or blank reactions break immersion.
Open Questions:           Primary citation details for the critical coinage of the "Spielberg face" term remain to be logged (the filmmaking technique itself is multi-source verified).
```

### Empty Shot / Pillow Shot

```text
Core Principle:           Inserting unpeopled frames devoid of plot-advancing action between narrative passages interrupts forward drive and creates breathing room for emotion to settle -- akin to pillow words in classical Japanese poetry -- allowing viewers to step back, absorb the preceding beat's aftertaste, and gather tension for what follows.
Visual Effect:            Empty hallways, hanging laundry, still lifes, or quiet landscapes -- unoccupied frames with calm geometry and low informational density.
Emotional Function:       Negative space, lingering resonance, stillness, solitude, passage of time, emotional settling.
Narrative Function:       Scene transition and buffer, rhythmic modulation, externalizing inner state through environment, marking elapsed time.
Best Used For:            Scene transitions, emotional decompression, East Asian negative-space aesthetics, conveying quiet passage of time or everyday stillness.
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
AI Storyboard Translation: Shot scale: EWS (figure occupies less than 1/10 of frame); focal length: wide-angle; camera position: high/distant or extreme stand-off; camera movement: static or ultra-slow lateral drift; duration: 4-6s. Shot note: "Extreme wide shot, establishing world scale and dwarfing the character."
AI Image Prompt:          extreme long shot, tiny human figure dwarfed by vast landscape, epic monumental scale, immense environment dominating frame
AI Video Prompt:          extreme wide shot, vast epic landscape, tiny figure moving through immense environment, slow majestic drift, sense of awe and insignificance
Searchable Keywords:      extreme long shot, establishing shot, epic scale, human insignificance, vast landscape
Related Concepts:         High-Angle Shot (see A1-02 in this group), Pull-Out (see A1-03 in this group), Negative Space / Subject Scale & Spatial Relationships (see A1-04 in this group)
Common Mistakes:          Making the figure so small it disappears entirely (losing the narrative anchor); staying in extreme wide shots without cutting closer, causing emotional detachment.
Open Questions:           Exact wide-angle focal lengths and IMAX aspect ratios used in the Dune desert wide sequences await verification against primary production specs.
```
