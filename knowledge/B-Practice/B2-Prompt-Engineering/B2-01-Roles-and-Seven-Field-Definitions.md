# Roles and Seven-Field Definitions
> Purpose (Standard): Standard definition of the seven-field shot structure (core formatting specification). All English-pipeline prompts are organized around these seven fields. This is the foundational note of the Prompt Engineering group.

## Seven-Field Overview

Each shot prompt consists of the following seven fields in order, separated by commas. These seven fields cover every key information dimension required for AI image and video generation.

```
Subject -> Action -> Environment -> Lighting -> Composition -> Style -> Camera/Quality
```

---

## Field 1: Subject

Defines the person, object, or character appearing in the frame.

Formatting rules:
- Must be specific: do not just write `a man`; write `a tall man in his 30s wearing a black trench coat`
- Include appearance details: age, build, hair color, skin tone, wardrobe
- Optionally include props/accessories: `holding a katana`, `wearing round glasses`

Examples:
```
a young woman in her early 20s with short platinum blonde hair, wearing a crimson silk dress and pearl earrings
a massive iron golem covered in moss and rust, with glowing blue eyes
a golden retriever puppy sitting, wearing a tiny blue bandana
```

---

## Field 2: Action

Defines what the subject is doing or their posture/state.

Formatting rules:
- Use present participles or progressive tense to describe motion
- For static scenes, describe posture/expression: `standing still, looking into the distance`
- For dynamic scenes, describe specific motion: `running through rain, turning head sharply`
- May include facial expression and gaze direction

Examples:
```
standing on the rooftop edge, looking down at the city below
running through heavy rain, coat billowing behind
sitting cross-legged on the floor, reading an old book, eyes focused
raising both arms to the sky, mouth open in a battle cry
```

---

## Field 3: Environment

Defines the physical space and background surrounding the subject.

Formatting rules:
- Describe from macro to micro: start with the overall setting, then add details
- Include time of day / weather / season
- Include key background elements

Examples:
```
abandoned warehouse at night, rain pouring through broken skylights, puddles on concrete floor
cozy wooden cabin interior, fireplace crackling, snow visible through frosty windows, warm rugs on floor
vast desert at golden hour, endless sand dunes, heat haze on horizon, scattered dead trees
```

---

## Field 4: Lighting

Defines the direction, quality, color temperature, and intensity of light.

Formatting rules:
- State light-source direction first (see B2-06 Light Source Direction Reference Table)
- State light quality next (hard / soft / diffused / dramatic)
- State color temperature/palette last (warm golden / cool blue / neon pink)
- May include special lighting effects (god rays / volumetric light / lens flare)

Examples:
```
dramatic side lighting from the left, hard shadows, warm golden tones
soft window light from the right, diffused and gentle, neutral white
rim lighting from behind, cool blue edge highlight, dark foreground
neon lighting, vibrant pink and cyan glow reflecting on wet pavement
```

---

## Field 5: Composition

Defines the shot scale, camera angle, and perspective of the frame. (Common tables are embedded here so this note is self-contained; see B2-04 for the complete master terminology table.)

Common shot scales:
| Prompt Term | Shot Scale | Typical Use Case |
|-------------|------------|------------------|
| extreme close-up (ECU) | Extreme Close-Up | Eyes / lips / fine details |
| close-up (CU) | Close-Up | Face / expression |
| medium close-up (MCU) | Medium Close-Up | Chest and shoulders up |
| medium shot (MS) | Medium Shot | Waist up / dialogue |
| medium wide shot (MWS) | Medium Wide Shot | Knees up |
| wide shot (WS) | Wide Shot | Full body + environment |
| extreme wide shot (EWS) | Extreme Wide Shot | Full setting overview / establishing |

Common camera angles:
| Prompt Term | Angle | Visual Effect |
|-------------|-------|---------------|
| eye level | Eye-Level | Objective / neutral |
| low angle | Low-Angle | Authority / dominance / heroic presence |
| high angle | High-Angle | Vulnerability / under scrutiny |
| bird's eye view | Bird's-Eye View | Overview / abstract |
| dutch angle / tilted | Dutch / Tilted Angle | Unease / tension |

Examples:
```
medium close-up, eye level, shallow depth of field, blurred background
extreme wide shot, bird's eye view, symmetrical composition
close-up, low angle, dramatic perspective, looking up at subject
wide shot, rule of thirds, leading lines from foreground to vanishing point
```

---

## Field 6: Style

Defines the artistic style, aesthetic direction, and period feel of the frame.

Formatting rules:
- Choose one dominant style
- Add 1-2 modifiers to reinforce it
- Avoid conflicting styles (e.g., combining `anime` and `photorealistic`)

Common style terms:
```
photorealistic, cinematic, dark fantasy, cyberpunk, retro 80s,
watercolor painting, oil painting, Studio Ghibli anime, noir,
vintage film, minimalist, surreal, gothic, steampunk, baroque
```

Examples:
```
cinematic dark fantasy, moody atmospheric
retro 1980s synthwave, neon-soaked aesthetic
impressionist oil painting, thick visible brushstrokes
stark minimalist, clean geometric composition
```

---

## Field 7: Camera/Quality

Defines the simulated camera equipment and image quality tier.

Formatting rules:
- Naming specific camera/lens models provides stronger direction
- Include quality tags to anchor output fidelity

Common camera setups:
```
shot on Arri Alexa 65, shot on RED V-Raptor, shot on Sony A7IV,
shot on Leica M11, shot on Hasselblad X2D, shot on iPhone 15 Pro
```

Common quality tags:
```
8K, ultra-detailed, hyper-realistic, sharp focus, film grain,
anamorphic lens, shallow depth of field, bokeh, cinematic color grading
```

Examples:
```
shot on Arri Alexa 65, anamorphic lens, 8K, cinematic color grading, film grain
shot on Sony A7IV, 85mm f/1.4, shallow depth of field, bokeh background
8K ultra-detailed, hyper-realistic, sharp focus, studio lighting setup
```

---

## Complete Seven-Field Examples

### Example 1: Cinematic Character Entrance
```
a tall man in his 40s wearing a long black leather coat,
standing in the rain looking straight ahead with intense eyes,
dark city street at night, puddles reflecting neon signs,
rim lighting from behind with blue edge highlight, wet reflections,
medium close-up, eye level, shallow depth of field,
neo-noir cinematic, moody atmospheric,
shot on Arri Alexa, anamorphic lens, 8K, film grain
```

### Example 2: Commercial Product
```
a sleek matte black wireless headphone on a marble stand,
static product display, gently floating cables suggesting movement,
pure white minimalist studio, soft gradient background,
even studio lighting, soft shadows, subtle reflections,
close-up, slight angle, macro sharp focus,
high-end commercial product photography, clean modern,
shot on Phase One IQ4, 120mm macro, 8K, ultra-detailed
```

### Example 3: Fantasy Scene
```
a young elven warrior with silver hair and pointed ears, wearing ornate light armor,
drawing a glowing sword from its scabbard, determined expression,
ancient forest with massive glowing mushrooms and bioluminescent vines,
soft ethereal backlight filtering through canopy, volumetric god rays,
wide shot, low angle, rule of thirds composition,
dark fantasy cinematic, epic atmospheric,
shot on RED V-Raptor, 8K, hyper-detailed, cinematic color grading
```
