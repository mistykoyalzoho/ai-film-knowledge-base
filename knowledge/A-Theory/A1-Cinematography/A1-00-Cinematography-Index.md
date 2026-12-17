# A1 · Cinematography Index

> Purpose (Group Index): Internal navigation for A1-Cinematography. This group covers the durable theory layer of camera language, lighting, and color (independent of any AI tool), consolidated vertically from the former quick-reference (09), deep-theory (11), and engineering (12) sections: the five camera-language notes use a dual-layer "quick reference + deep theory" format, while the twelve lighting and color notes follow the unified engineering standard of the former Section 12. Come here for "why shoot it this way, what effect it produces, and how to specify parameters"; go to B2/B3 when writing prompts.

> [!workbench] Cinematography Desk | From Spatial Relationships to Frame Parameters
> **Working Order:** Shot Scale → Camera Position / POV / Coverage → Movement / Support → Composition → Optics / Focus / Time Sampling → Lighting → Color. State the narrative motivation before choosing parameters; creator names serve only as case sources, never as shot instructions; move to B2/B3 when translating choices into platform prompts.

```mermaid
flowchart LR
    D["Narrative Motivation"] --> L{"Camera Language"}
    L --> S["Shot Scale A1-01"]
    L --> A["Position · Angle · POV · Coverage A1-02"]
    L --> M["Movement · Support A1-03"]
    L --> C["Composition A1-04"]
    L --> F["Optics · Focus · Time Sampling A1-05"]
    S --> V["Lighting A1-06/10/13"]
    A --> V
    M --> V
    C --> V
    F --> V
    V --> K["Color A1-07~17"]
    K --> O["Visual Decisions Complete"]
    O -. "Needs platform phrasing" .-> B["Move to B2/B3"]
```

## Reading Routes

**Camera Language (Choosing the Shot)**
- Set subject size → [A1-01 Shot Scale System](A1-01-Shot-Scale-System.md); set camera position, angle, POV, and coverage role → [A1-02 Camera Angle System](A1-02-Camera-Angle-System.md)
- Set trajectory, camera-subject relationship, speed, and camera support → [A1-03 Camera Movement System](A1-03-Camera-Movement-System.md)
- Set framing headroom/lookroom and spatial organization → [A1-04 Composition System](A1-04-Composition-System.md); set field of view, perspective, depth of field, specialty optics, and frame rate / shutter / step printing → [A1-05 Focal Length and Visual Psychology](A1-05-Focal-Length-and-Visual-Psychology.md)
- Combine atomic parameters into scene-level camera behavior → A2-Directing [A2-08 Camera Language Mechanisms and Camera Behavior](../A2-Directing/A2-08-Camera-Language-Mechanisms-and-Camera-Behavior.md)

**Lighting**
- How lighting conveys emotion (quick reference + deep theory) → [A1-06 Lighting Expression System](A1-06-Lighting-Expression-System.md)
- Lighting engineering parameters (contrast ratio, color temperature, key/fill/rim) → [A1-10 Lighting Construction](A1-10-Lighting-Construction.md)
- How specific cinematographers shape light → [A1-13 Cinematographer Lighting Methods](A1-13-Cinematographer-Lighting-Methods.md)

**Color**
- Color and tone overview (quick reference + deep theory) → [A1-07 Color and Tone](A1-07-Color-and-Tone.md)
- Why color works (emotional, narrative, and worldview mechanisms) → [A1-08 Color Emotion, Narrative, and Worldview](A1-08-Color-Emotion-Narrative-and-Worldview.md)
- How to construct a color scheme (15 color logics, 48-field engineering spec) → [A1-09 Color Logic Construction](A1-09-Color-Logic-Construction.md)
- Which color goes in which region of the frame → [A1-11 Frame Area Color Allocation](A1-11-Frame-Area-Color-Allocation.md)
- Pull palettes directly by genre and scene type → [A1-16 Genre and Scene Color Systems](A1-16-Genre-and-Scene-Color-Systems.md)
- Director / DP / Production Designer color archives (three-note puzzle for the same film) → [A1-12 Director Color Styles](A1-12-Director-Color-Styles.md) / [A1-13 Cinematographer Lighting Methods](A1-13-Cinematographer-Lighting-Methods.md) / [A1-14 Art Direction Color Systems](A1-14-Art-Direction-Color-Systems.md)
- Post-production color grading processes (DI / ENR / bleach bypass / ACES / LUT — **corpus-wide technical reference**) → [A1-15 Post-Production Color Grading Logic](A1-15-Post-Production-Color-Grading-Logic.md)
- Validate schemes against classic films → [A1-17 Classic Film Color Case Studies](A1-17-Classic-Film-Color-Case-Studies.md)

## Note List (17 Notes)

| ID | Title | Former Source | Notes |
|---|---|---|---|
| A1-01 | [A1-01 Shot Scale System](A1-01-Shot-Scale-System.md) | 09-01 + part of 11-01 | Unified eight-level contract; shot function separated from shot scale |
| A1-02 | [A1-02 Camera Angle System](A1-02-Camera-Angle-System.md) | 09-02 + part of 11-01 | Separates camera geometry, POV, and coverage; psychological mappings treated as tendencies |
| A1-03 | [A1-03 Camera Movement System](A1-03-Camera-Movement-System.md) | 09-03 + part of 11-01 | Separates 6-axis motion, path, subject relation, and support; custom labels demoted to composite examples |
| A1-04 | [A1-04 Composition System](A1-04-Composition-System.md) | 09-05 + 11-04 | Adds framing room; derived scene schemas demoted to composite recipes |
| A1-05 | [A1-05 Focal Length and Visual Psychology](A1-05-Focal-Length-and-Visual-Psychology.md) | 09-06 + part of 11-01 | Format + FOV + camera distance; adds specialty optics, focus, and time sampling |
| A1-06 | [A1-06 Lighting Expression System](A1-06-Lighting-Expression-System.md) | 09-07 + 11-03 | See A1-10 for engineering parameters |
| A1-07 | [A1-07 Color and Tone](A1-07-Color-and-Tone.md) | 09-08 + 11-02 | |
| A1-08 | [A1-08 Color Emotion, Narrative, and Worldview](A1-08-Color-Emotion-Narrative-and-Worldview.md) | 12-01 + 02 + 03 merged | Physiological claims downgraded to "tendencies" |
| A1-09 | [A1-09 Color Logic Construction](A1-09-Color-Logic-Construction.md) | 12-04 | Bleach-bypass historical facts corrected |
| A1-10 | [A1-10 Lighting Construction](A1-10-Lighting-Construction.md) | 12-05 | Lighting ratios treated as approximate tendencies |
| A1-11 | [A1-11 Frame Area Color Allocation](A1-11-Frame-Area-Color-Allocation.md) | 12-06 | |
| A1-12 | [A1-12 Director Color Styles](A1-12-Director-Color-Styles.md) | 12-07 | *Maborosi* DP = Masao Nakabori |
| A1-13 | [A1-13 Cinematographer Lighting Methods](A1-13-Cinematographer-Lighting-Methods.md) | 12-08 | Includes shared standardized creator name register |
| A1-14 | [A1-14 Art Direction Color Systems](A1-14-Art-Direction-Color-Systems.md) | 12-09 | |
| A1-15 | [A1-15 Post-Production Color Grading Logic](A1-15-Post-Production-Color-Grading-Logic.md) | 12-10 | **Process authority** (bleach bypass / ENR terminology standardized here) |
| A1-16 | [A1-16 Genre and Scene Color Systems](A1-16-Genre-and-Scene-Color-Systems.md) | 12-11 + 12-12 merged | Hex values are suggested starting points |
| A1-17 | [A1-17 Classic Film Color Case Studies](A1-17-Classic-Film-Color-Case-Studies.md) | 12-13 | Includes dedicated "color narrative curves" |

## Group Standards Memo (Inheriting 00-Overview Compliance Guidelines)
- **Physical quantities must be precise; psychological effects are tendencies**: Color temperature, wavelength, and lab processes are falsifiable and must be accurate; claims like "red = passion" or "low angle = power" are stated only as tendencies with cultural relativity.
- **All hex values are suggested starting points**, not measured film samples; lighting ratios are approximate ranges.
- **Name Standardization Anchor**: Shared standardized creator names appear at the end of A1-12/13/14 (Masao Nakabori, Hong Kyung-pyo, John Seale, Dean Cundey, Jordan & Jeff Cronenweth).
- **Process Standard**: All bleach-bypass / ENR descriptions defer to A1-15 as the single source of truth.
- Equipment models serve as prompt style tags, not historical production claims (see disclaimer examples in B2 *Cinematic Image Prompt Skill*).

## Cross-Group Connections
- Camera / color theory → prompt writing: **B2-Prompt-Engineering** (seven-field schema, cinematic parameters, translation rules)
- Dreamina prompt phrasing → **B3-Platform-Practice** *Dreamina Camera Movement and Lighting Glossary*
- Blocking, editing, sound, genre grammar, auteur cases, and composite camera mechanisms → **A2-Directing** (A2-08 serves as the entry point for scene-level camera behavior); dramatic script function → **A3-Screenwriting**
- Storyboard execution → **B1-Storyboarding**
