---
name: film-kb-cinematography-directing
description: >-
  Apply Layer A1 (Cinematography, 18 notes) and Layer A2 (Directing, 9 notes)
  from the pure-English AI Film Knowledge Base to design shot scales, camera
  angles/POV/coverage, camera movement, composition, focal length/optics,
  lighting construction, color logic, blocking and mise-en-scene, editing,
  sound, genre grammar, director/DP visual mechanisms, and visual style
  coordinates.
---

# Cinematography & Directing Desk (A1 + A2)

Ask about the dramatic motivation first, then organize space and camera
behavior, then fill in atomic cinematography parameters. Open only the notes
needed for the active creative decision.

## Working Order

1. **Confirm narrative motivation** — [A2-06 Script Visualization Checklist](../../knowledge/A-Theory/A2-Directing/A2-06-Script-Visualization-Checklist.md) (10 mandatory visualization questions).
2. **Lock visual medium, world, and photographic look** — [A2-07 Film Visual Style Coordinate System and Glossary](../../knowledge/A-Theory/A2-Directing/A2-07-Film-Visual-Style-Coordinate-System-and-Glossary.md) (style families, colloquial style decoding, 48 combination recipes, visual atlas).
3. **Establish genre baseline** — [A2-04 Genre Grammar](../../knowledge/A-Theory/A2-Directing/A2-04-Genre-Grammar.md).
4. **Stage characters and space** — [A2-01 Blocking and Mise-en-Scène](../../knowledge/A-Theory/A2-Directing/A2-01-Blocking-and-Mise-en-Scene.md) (30 relational positions, power shifts, ensemble constellations, dual-channel spatial blueprint + audience-frame description for AI storyboarding).
5. **Compose scene-level camera behavior** — [A2-08 Camera Language Mechanisms and Camera Behavior](../../knowledge/A-Theory/A2-Directing/A2-08-Camera-Language-Mechanisms-and-Camera-Behavior.md). When pulling auteur evidence, consult [A2-05 Director and Cinematographer Styles](../../knowledge/A-Theory/A2-Directing/A2-05-Director-and-Cinematographer-Styles.md) (21 director/DP pairings) and translate the mechanism instead of pasting director names.
6. **Specify atomic A1 camera, lighting, and color parameters** (table below).
7. **Set editorial rhythm and sound strategy** — [A2-02 Editing Expression](../../knowledge/A-Theory/A2-Directing/A2-02-Editing-Expression.md) and [A2-03 Sound and Music](../../knowledge/A-Theory/A2-Directing/A2-03-Sound-and-Music.md).

## A1 Atomic Cinematography Reference Map

| Decision | Note | Key Contents |
|---|---|---|
| Subject framing size | [A1-01 Shot Scale System](../../knowledge/A-Theory/A1-Cinematography/A1-01-Shot-Scale-System.md) | 8-level shot scale contract (EWS to ECU), shot scale vs. shot function |
| Angle, POV, coverage | [A1-02 Camera Angle System](../../knowledge/A-Theory/A1-Cinematography/A1-02-Camera-Angle-System.md) | Camera geometry, POV, OTS/coverage roles |
| Motion & camera support | [A1-03 Camera Movement System](../../knowledge/A-Theory/A1-Cinematography/A1-03-Camera-Movement-System.md) | 6-axis motion, trajectory, subject relation, support systems |
| Frame organization | [A1-04 Composition System](../../knowledge/A-Theory/A1-Cinematography/A1-04-Composition-System.md) | Headroom/lookroom, depth layering, spatial balance |
| Optics, focus & time | [A1-05 Focal Length and Visual Psychology](../../knowledge/A-Theory/A1-Cinematography/A1-05-Focal-Length-and-Visual-Psychology.md) | Format + FOV + camera distance, shutter angle, frame rate, step printing |
| Lighting expression & specs | [A1-06 Lighting Expression](../../knowledge/A-Theory/A1-Cinematography/A1-06-Lighting-Expression-System.md) · [A1-10 Lighting Construction](../../knowledge/A-Theory/A1-Cinematography/A1-10-Lighting-Construction.md) · [A1-13 Cinematographer Lighting Methods](../../knowledge/A-Theory/A1-Cinematography/A1-13-Cinematographer-Lighting-Methods.md) | Contrast ratios, key/fill/rim engineering, color temperature, DP methods |
| Color design & allocation | [A1-07 Color and Tone](../../knowledge/A-Theory/A1-Cinematography/A1-07-Color-and-Tone.md) · [A1-08 Emotion/Narrative/Worldview](../../knowledge/A-Theory/A1-Cinematography/A1-08-Color-Emotion-Narrative-and-Worldview.md) · [A1-09 Color Logic Construction](../../knowledge/A-Theory/A1-Cinematography/A1-09-Color-Logic-Construction.md) · [A1-11 Frame Area Color Allocation](../../knowledge/A-Theory/A1-Cinematography/A1-11-Frame-Area-Color-Allocation.md) | 15 color logics, 48-field engineering spec, spatial color budgeting |
| Grading, genre palettes & cases | [A1-12 Director Color](../../knowledge/A-Theory/A1-Cinematography/A1-12-Director-Color-Styles.md) · [A1-14 Art Direction Color](../../knowledge/A-Theory/A1-Cinematography/A1-14-Art-Direction-Color-Systems.md) · [A1-15 Post-Production Color Grading](../../knowledge/A-Theory/A1-Cinematography/A1-15-Post-Production-Color-Grading-Logic.md) · [A1-16 Genre & Scene Color](../../knowledge/A-Theory/A1-Cinematography/A1-16-Genre-and-Scene-Color-Systems.md) · [A1-17 Classic Film Color Cases](../../knowledge/A-Theory/A1-Cinematography/A1-17-Classic-Film-Color-Case-Studies.md) | Corpus-wide authority for DI/ENR/bleach bypass/ACES/LUT (`A1-15`), starter hex palettes (`A1-16`), color narrative curves (`A1-17`) |

## Craft Standards

- Defer all bleach-bypass / ENR / DI lab terminology to `A1-15`.
- Treat hex values in `A1-16` as starting points and lighting ratios in `A1-10` as approximate ranges.
- When visual inspection helps calibrate blocking, shot scale, lighting, or style coordinates, run `search_kb.py images <topic>` and inspect the local pure-English teaching illustration with `read_file`.
- Hand off locked visual decisions to `film-kb-storyboard-prompts` (`B1`/`B2`/`B3`) when converting to storyboards and AI prompts.
