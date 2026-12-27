---
name: ai-film-kb
description: >-
  Search and apply the pure-English AI Film Knowledge Base (105 filmmaking notes,
  696 original teaching illustrations, and 10 public method diagrams covering
  cinematography, directing, screenwriting, storyboards, AI video/image prompts,
  and five-gate acceptance review). Use whenever a task asks for filmmaking
  theory, visual style selection, director/DP mechanisms, storyboard design,
  prompt translation, or AI film QA grounded in this corpus.
---

# AI Film Knowledge Base Navigator

Use this skill to locate, read, and apply the bundled pure-English corpus from
[mistykoyalzoho/ai-film-knowledge-base](https://github.com/mistykoyalzoho/ai-film-knowledge-base):

- Master catalog: [CATALOG.md](../../CATALOG.md)
- Machine-readable overview: [llms.txt](../../llms.txt)
- Visual index: [IMAGE_GALLERY.md](../../docs/IMAGE_GALLERY.md) and [IMAGE_MANIFEST.json](../../docs/IMAGE_MANIFEST.json)

## Fast Lookup Script

Prefer the zero-dependency helper [search_kb.py](./scripts/search_kb.py) to find
the exact 1–3 notes or original teaching illustrations needed instead of reading
unrelated files:

```bash
KB_SCRIPT="$HOME/.gemini/config/plugins/ai-film-knowledge-base/skills/ai-film-kb/scripts/search_kb.py"

python3 "$KB_SCRIPT" list A1                  # List notes by group (00, A1, A2, A3, B1, B2, B3, C1)
python3 "$KB_SCRIPT" id A2-05                 # Resolve note path, headings, and linked illustrations
python3 "$KB_SCRIPT" search "bleach bypass"   # Full-text search across all 105 pure-English notes
python3 "$KB_SCRIPT" images kubrick           # Find original teaching illustrations to inspect with read_file
python3 "$KB_SCRIPT" verify                   # Confirm corpus commit, counts, and 0 CJK files
```

For multi-note synthesis across several sections, delegate to the read-only
`film-kb-librarian` subagent so the main context stays focused.

## Routing Map

| Creative Question | Layer & Skill | Notes | Entry File |
|---|---|---:|---|
| Scope, compliance, errata | `00-Overview` | 4 | [00-00-Knowledge-Base-Index.md](../../knowledge/00-Overview/00-00-Knowledge-Base-Index.md) |
| Shot scale, angles, movement, optics, lighting, color | `A1` (`film-kb-cinematography-directing`) | 18 | [A1-00-Cinematography-Index.md](../../knowledge/A-Theory/A1-Cinematography/A1-00-Cinematography-Index.md) |
| Blocking, editing, sound, genre grammar, director/DP styles, visual style atlas | `A2` (`film-kb-cinematography-directing`) | 9 + manifest | [A2-00-Directing-Index.md](../../knowledge/A-Theory/A2-Directing/A2-00-Directing-Index.md) |
| Script diagnosis, conflict, characters, structure, subtext, de-AI-ifying, film breakdowns | `A3` (`film-kb-screenwriting`) | 23 | [A3-00-Screenwriting-Index.md](../../knowledge/A-Theory/A3-Screenwriting/A3-00-Screenwriting-Index.md) |
| Storyboard output formats, seven-field prompts, action breakdown, color translation, platform tracks | `B1–B3` (`film-kb-storyboard-prompts`) | 43 | [B1-00](../../knowledge/B-Practice/B1-Storyboarding/B1-00-Storyboarding-Index.md) / [B2-00](../../knowledge/B-Practice/B2-Prompt-Engineering/B2-00-Prompt-Engineering-Index.md) / [B3-00](../../knowledge/B-Practice/B3-Platform-Practice/B3-00-Platform-Practice-Index.md) |
| Status levels, scope freezing, directed return, five-gate acceptance, release gates | `C1` (`film-kb-five-gate-review`) | 7 | [C1-00-Review-and-Acceptance-Index.md](../../knowledge/C-Review-and-Acceptance/C1-00-Review-and-Acceptance-Index.md) |

## End-to-End Production Sequence

Follow this order for full-pipeline film creation (or jump directly to a single
note when solving an isolated craft question):

1. **Story & dramatic function (`A3`)** — lock conflict, character desire, scene changes, and subtext before touching visuals.
2. **Directorial & photographic design (`A2` → `A1`)** — run the 10 visualization questions (`A2-06`), select style coordinates (`A2-07`), design blocking (`A2-01`) and camera behavior (`A2-08`), then specify atomic shot/lighting/color parameters (`A1-01..17`).
3. **Storyboard & prompt translation (`B1` → `B2` → `B3`)** — format clip/shot tables (`B1-03`), translate locked Layer A decisions into prompts (`B2-01`, `B2-09`, `B2-14..17`), and apply platform constraints (`B3`).
4. **Acceptance & directed return (`C1`)** — run the Five-Gate Acceptance Check (`C1-04`); return failures to the earliest broken decision (`C1-03`) rather than blindly regenerating.

## Non-Negotiable Corpus Guardrails

- **Physical quantities are precise; psychological readings are tendencies.** Color temperatures, wavelengths, shutter angles, and lab processes (`A1-15`) must be technically accurate; claims like "low angle = power" or "red = passion" are contextual tendencies, never laws.
- **Extract mechanisms, never drop creator names as shot instructions.** Auteur profiles (`A2-05`, `A1-12..14`) locate observable framing, blocking, lighting, and rhythmic patterns; always translate them into explicit camera and staging instructions.
- **Camera/film models in `B2-09` and `B3` are prompt style tags, not historical equipment specs.**
- **Illustrations are educational constructions**, not original film frames or proof of actual camera settings or motion.
- **Check live platform docs for version-sensitive limits.** Platform specs in `B3` are snapshots; reverify current model limits, syntax, and UI options when executing live generations.
- **Sync updates cleanly:** `git -C ~/.gemini/config/plugins/ai-film-knowledge-base pull --ff-only`.
