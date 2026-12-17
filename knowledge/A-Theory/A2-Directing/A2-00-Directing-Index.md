# A2 - Directing - Index
> Purpose (Navigation): Categorized navigation, workflow paths, and intra-group map for all knowledge notes in A2-Directing. Entry point for identifying and combining visual media, production crafts, rendering approaches, film movements, genres, and worldbuilding styles, as well as for storyboard design, director's statements, editing, and sound strategy. This group vertically merges the directing-focused notes from legacy section 09 (09-04/09/10/11/12/13) and the deep-dive notes from legacy section 11 (11-05/11-06), with a newly added master framework for cinematic visual style.

> [!workbench] Director's Desk | Organizing Relationships, Information, and Time
> **Ask about the drama first, then the camera.** Use A2-06 to confirm visual motivation, A2-01 to organize characters and space, and A2-08 to translate intent into camera behavior before filling in atomic parameters in A1; use A2-02/A2-03 to control information flow and sound, and hand off deliverables in the B1 format.

---

## Workflow Path

Standard workflow (script beat -> storyboard output):

```mermaid
flowchart TD
    A["A3 Script Beat"] --> B["A2-06 10 Questions for Visualization"]
    B --> J["A2-07 Style Atlas & Combinations"]
    J --> C["A2-04 Genre Grammar"]
    C --> E["A2-01 Character & Spatial Blocking"]
    J -.->|Auteur Case Studies (As Needed)| D["A2-05 Method Case Studies"]
    D -.->|Mechanism Evidence| K["A2-08 Camera Behavior Combinations"]
    E --> K
    K --> F["A1 Atomic Cinematography Parameters"]
    F --> G["A2-02 Editing Relationships"]
    G --> H["A2-03 Sound Relationships"]
    H --> I["B1 Storyboard Output"]
```

1. [A2-06 Script Visualization Checklist](A2-06-Script-Visualization-Checklist.md) — Go through all 10 questions item by item to confirm that every visual decision has narrative motivation.
2. [A2-07 Film Visual Style Coordinate System and Glossary](A2-07-Film-Visual-Style-Coordinate-System-and-Glossary.md) — Start with visual references to identify production look, genre world, production design, and photographic texture, then select or combine a finished-film direction.
3. [A2-04 Genre Grammar](A2-04-Genre-Grammar.md) — Lock in the genre's baseline visual grammar; use the quick-reference layer to set the tone, and the deep layer for underlying principles and AI translation.
4. [A2-01 Blocking and Mise-en-Scène](A2-01-Blocking-and-Mise-en-Scene.md) — Use 30 relational staging positions, power shifts, ensemble organization, and dual-channel spatial diagrams to structure character movement, axes of action, and the order of information reveal.
5. [A2-08 Camera Language Mechanisms and Camera Behavior](A2-08-Camera-Language-Mechanisms-and-Camera-Behavior.md) — Combine narrative intent into "Shot Scale x Camera Angle x POV x Camera Movement x Optics x Temporal Sampling"; when auteur evidence is needed, consult [A2-05 Director and Cinematographer Styles](A2-05-Director-and-Cinematographer-Styles.md), and never substitute a person's name or film title for the actual mechanism.
6. Refining cinematography parameters — Proceed to the notes on shot scale, camera angle/coverage, camera movement, composition, optics/focus/temporal sampling, lighting/shadow, and color in [A1-Cinematography](../A1-Cinematography/A1-00-Cinematography-Index.md).
7. [A2-02 Editing Expression](A2-02-Editing-Expression.md) + [A2-03 Sound and Music](A2-03-Sound-and-Music.md) — Set editing rhythm and sound strategy, then proceed to [B1-Storyboarding](../../B-Practice/B1-Storyboarding/B1-00-Storyboarding-Index.md).

Prompt Implementation Handoffs:
- Dreamina phrasing: See [B3-13 Dreamina Camera Movement and Lighting Glossary](../../B-Practice/B3-Platform-Practice/B3-13-Dreamina-Camera-Movement-and-Lighting-Glossary.md), group entry [B3-00 Platform Practice Index](../../B-Practice/B3-Platform-Practice/B3-00-Platform-Practice-Index.md)
- Cinematic parameter master table: See [B2-09 Cinematic Image Prompt Skill](../../B-Practice/B2-Prompt-Engineering/B2-09-Cinematic-Image-Prompt-Skill.md), group entry [B2-00 Prompt Engineering Index](../../B-Practice/B2-Prompt-Engineering/B2-00-Prompt-Engineering-Index.md)

## Notes in This Group (8 Notes + This Index)

| New ID | Title | Predecessor | Purpose |
|--------|-------|-------------|---------|
| A2-00 | [A2 - Directing - Index](A2-00-Directing-Index.md) | Newly written (modeled partially on 09-00 structure) | Group navigation and workflow paths |
| A2-01 | [Blocking and Mise-en-Scène](A2-01-Blocking-and-Mise-en-Scene.md) | 09-04 | 30 character relationship positions + 22 blocking elements + power shifts / auteur case studies / AI dual-channel |
| A2-02 | [Editing Expression](A2-02-Editing-Expression.md) | 09-09 | Quick reference for 25 editing techniques by time, space, and function |
| A2-03 | [Sound and Music](A2-03-Sound-and-Music.md) | 09-10 | Quick reference for 26 sound elements by source, function, and psychological effect |
| A2-04 | [Genre Grammar](A2-04-Genre-Grammar.md) | 09-12 (quick reference) + 11-06 (deep layer) | 11-category quick reference + 8-category deep principles and 4-stage AI translation |
| A2-05 | [Director and Cinematographer Styles](A2-05-Director-and-Cinematographer-Styles.md) | 09-13 (quick reference) + 11-05 (deep layer) | 21 auteur/cinematographer collaboration case studies; includes Johnnie To's ensemble positioning and stillness-for-tension mechanisms; never imitate names directly |
| A2-06 | [Script Visualization Checklist](A2-06-Script-Visualization-Checklist.md) | 09-11 | 10-item checklist + execution sequence chain (single source of truth) |
| A2-07 | [Film Visual Style Coordinate System and Glossary](A2-07-Film-Visual-Style-Coordinate-System-and-Glossary.md) | Rewritten | Production look, genre world, historical production design, photographic texture, colloquial style decoding, 48 combination recipes, and visual reference gallery |
| A2-08 | [Camera Language Mechanisms and Camera Behavior](A2-08-Camera-Language-Mechanisms-and-Camera-Behavior.md) | Newly written | Scene-level translation desk for 6-axis camera combinations, coverage design, movement geometry, optics, and temporal sampling |

## Intra-Group Map

```mermaid
flowchart TD
    I["A2-00 Directing Index"] --> E["Execution Entry A2-06"]
    I --> S["Style Selection A2-07"]
    I --> G["Grammar & Case Studies A2-04 / A2-05"]
    I --> C["Camera Behavior A2-08"]
    I --> X["Expressive Means A2-01 / A2-02 / A2-03"]
    E --> S
    S --> G
    E --> X
    G --> X
    X --> C
    G -.->|Extract Mechanisms| C
    C --> O["A1 Parameterization -> Storyboard & Director's Statement"]
```

```
* A2-00 Directing Index
├─ Execution entry: A2-06 Checklist (mandatory on every pass)
├─ Style selection: A2-07 Visual Glossary (style families + genres + combined effects)
├─ Grammar & case studies: A2-04 Genres / A2-05 Auteur & Cinematography Collaborations
├─ Expressive organization: A2-01 Blocking / A2-02 Editing / A2-03 Sound
└─ Camera behavior: A2-08 6-Axis Combination (scene translation desk) -> A1 Atomic Parameters

- A2-06 connects first to A2-07 to complete visual selection and combination, then calls genre, blocking, and A1 cinematography notes
- A2-07 handles visual style selection and combination entry without absorbing specialized content from A2-04/05, A1, or B2
- A2-08 translates narrative intent into camera behavior combinations; A1 defines each axis's atomic parameters and boundaries
- A2-04 / A2-05 supply genre grammar and auteur case studies, whose outputs must first be translated into observable A2-08 mechanisms
- A2-05 deep-layer case studies and A2-04 genre deep layers cross-validate each other (shared source films)
```

## Upstream & Downstream Relationships

- **Upstream**: [A3-Screenwriting](../A3-Screenwriting/A3-00-Screenwriting-Index.md) — Script structure, scene objectives, and character arcs come first; this group answers "how to shoot it", not "what story to tell".
- **Peer**: [A1-Cinematography](../A1-Cinematography/A1-00-Cinematography-Index.md) — Shot-level parameters such as shot scale, angle, camera movement, composition, focal length, lighting/shadow, and color reside in A1; this group governs visual style selection as well as scene-level and narrative-level decisions (medium/craft/genre/movement/blocking/editing/sound).
- **Downstream**: [B1-Storyboarding](../../B-Practice/B1-Storyboarding/B1-00-Storyboarding-Index.md) — Theory from this group is constrained by the checklist before becoming storyboards; AI promptization goes through [B2-Prompt-Engineering](../../B-Practice/B2-Prompt-Engineering/B2-00-Prompt-Engineering-Index.md), and platform-specific wording goes through [B3-Platform-Practice](../../B-Practice/B3-Platform-Practice/B3-00-Platform-Practice-Index.md).
