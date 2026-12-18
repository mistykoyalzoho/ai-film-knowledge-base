# Five-Gate Acceptance Check for AI Film Deliverables

> Purpose (Final Delivery Gate): Review scripts, storyboards, assets, generated shots, audio, and finished cuts against the layers that genuinely apply to the deliverable. Mark inapplicable layers as `NOT APPLICABLE` when the corresponding medium is absent—never fabricate a pass.

<img src="../../docs/assets/knowledge/five-gate-film-check.svg" width="100%" alt="Five-gate AI film acceptance check covering story, continuity, visuals, time and sound, and delivery" />

## Gate 1: Story Causality

- What does the character want right now, and why must they act now?
- Does the obstacle force the character to change tactics rather than merely adding events?
- Does every line of dialogue carry stimulus, intention, subtext, and a reaction from the scene partner?
- Does the ending state of this scene directly drive, block, or reshape the next scene?

**Hard Fail**: A character ignores an obviously easier option just to manufacture plot; a key turning point lacks supporting action, information, or cost.

## Gate 2: Space and Continuity

- Do the set, characters, props, and light sources exist within one fixed world state?
- After a camera change, are screen left/right, foreground/background, occlusion, screen exits, and key-light direction re-derived from the new camera projection?
- Does action obey physical contact, force, momentum, reaction, and end-frame continuity?
- Are asset versions, character facing, held objects, and damage/wear continuous?

**Hard Fail**: Mirrored rooms, unmotivated crossing of the 180-degree line, teleporting characters, props resetting on their own, or light sources flipping sides without cause.

## Gate 3: Visuals and Physics

- Do shot scale, camera position, camera movement, composition, lighting/color, and surface textures work together to carry the beat's information?
- Does the light in the frame have a clear source, and do shadow areas still retain necessary detail?
- Are weight, contact, occlusion, reflections, weather, and environmental interaction believable?
- Is style translated into observable parameters rather than director name-dropping and vague adjectives?

**Hard Fail**: Every technical buzzword is checked off, yet the shot serves no narrative function; "cinematic look" relies solely on filters, haze, neon, or gear labels.

## Gate 4: Time, Editing, and Sound

- Do individual shot and clip durations sum cleanly to the locked total runtime?
- Can dialogue pacing, pauses, physical actions, and camera movement realistically fit inside the allotted duration?
- Are cut points motivated by shifts in information, action, emotion, or relationship?
- Do ambience, Foley/action sounds, dialogue, and score sit in distinct layers without masking one another?

**Hard Fail**: Dialogue and action objectively cannot fit the runtime; hidden cuts are disguised as continuous camera moves; sound design is reduced to generic "epic BGM".

## Gate 5: Delivery and Evidence

- Does the medium named by the user actually exist and open, read, play, or run properly?
- Are the current version, status, scope, and unresolved boundaries stated explicitly?
- Are automated checks, human review, and user acceptance recorded separately?
- If intended for public release, have rights, privacy, provenance, and licensing cleared the release gate?

**Hard Fail**: Using prompts as proof of a finished film, using test runs as proof of aesthetic quality, or using a file path as proof that the user has received the result.

## Verdict Rules

| Verdict | Condition | Action |
|---|---|---|
| PASS | All applicable hard gates pass with matching evidence | Advance to next state or deliver |
| REWORK | Failure can be fixed at the responsible layer | Issue a directed return notice |
| BLOCKED | Missing inputs, permissions, rights, or external state; cannot safely proceed | State the single blocking condition and recovery entry point |
| NOT APPLICABLE | This deliverable lacks the given medium or layer | Explain why; exclude from pass-rate calculation |

Passing all five gates still represents only the internal review status for this round; until the designated reviewer explicitly accepts the deliverable, never log it as "Accepted" or "User-Confirmed Pass."
