# Action Director Prompt Skill
> Purpose (Skill): Shot-beat breakdown logic for action and combat videos, solving "how to break down action shots" and "how to get AI to generate accurate physical motion."
> Note: The camera and lens models in this note's examples (Arri Alexa, RED V-Raptor, Sony A1, Phantom Flex4K, etc.) are prompt style tags rather than historical equipment specs. Copying them verbatim to generate shots is fine, but cite them with caution as factual knowledge (same policy as B2-09).

## Core Challenge

AI video generation models have limited understanding of physical motion. A complex action (such as "spin around and throw a punch") usually cannot be generated cleanly in a single pass. You must break the action down into discrete keyframes, with each keyframe describing only one clear pose.

---

## Three Principles for Breaking Down Action Shots

### Principle 1: One Core Action per Shot

Wrong: `a man running, jumping over a wall, and kicking another man`
Correct breakdown:
- Shot A: `a man sprinting toward a wall`
- Shot B: `a man leaping over a brick wall, mid-air`
- Shot C: `a man in mid-air delivering a flying kick to another man`

### Principle 2: Prefer Side Angles for Action Shots

AI accuracy on front-facing motion is far lower than on side views. For fight or athletic shots, use a profile or three-quarter profile angle whenever possible.

Recommended angle ranking:
1. `side profile angle` (full side profile, most stable)
2. `three-quarter profile angle` (3/4 profile, balances face readability and motion)
3. `low angle side view` (low-angle side view, strong sense of power)
4. `over-the-shoulder` (over-the-shoulder, suited for combat standoffs)

Avoid: straight-on `front view` for complex motion.

### Principle 3: Keep Action Shot Durations Short

| Action Type | Recommended Single-Shot Duration |
|-------------|----------------------------------|
| Running / movement | 2-3s |
| Jumping / rolling | 1-2s |
| Punch / kick | 1-1.5s |
| Combo (2 moves) | 2-3s |
| Slow-motion close-up | 2-3s |
| Full-action overview (long shot) | 2-4s |

For continuous action shots longer than 4 seconds, AI models almost inevitably suffer motion decay or anatomical distortion (based on 2024-generation model behavior; Kling 2.x / Seedance 2.x already support longer coherent action, so calibrate to your current model generation).

---

## Action Scene Shot-Beat Workflow

### Step 1: List the Action Choreography

First write out the full action sequence in plain prose (connecting each action with an arrow):

```
Standing wind-up -> Rising sprint -> Mid-air leap -> Aerial turn -> Landing punch -> Opponent staggering back -> Follow-up pursuit
```

### Step 2: Cut by Keyframe

Each arrow = one shot, with each shot describing the pose at that exact moment:

```
Shot 1: Wind-up (crouching stance, fists clenched) -> Shot 2: Sprint (low-angle side-view run) -> Shot 3: Takeoff (instant feet leave the ground) -> Shot 4: Aerial turn (side-view mid-air rotation) -> Shot 5: Landing punch (close-up at the moment of fist contact) -> Shot 6: Opponent stagger (impact reaction) -> Shot 7: Pursuit (motion blur)
```

### Step 3: Write the Prompt for Each Shot

Follow the seven-field format (see B2-01), placing emphasis on the Action and Composition fields.

---

## Action Shot Prompt Formulas

### Formula 1: Wind-Up / Opening Stance
```
[Character description], [static pose showing preparation: crouching, gripping weapon, winding up], 
[environment], 
[lighting emphasizing tension], 
[shot size], side profile angle, 
[style], [camera/quality]
```

Example:
```
a muscular fighter in black shorts and taped hands, crouching in fighting stance with fists raised to chest level, 
dimly lit underground fight ring, concrete floor with water stains, 
harsh overhead fluorescent light with deep shadows, dramatic contrast, 
medium shot, side profile angle, shallow depth of field, underground fight club cinematic, shot on Arri Alexa 35mm 8K film grain
```

### Formula 2: Sprint / Movement
```
[Character description], [specific movement: sprinting / leaping / rolling / sliding], 
[environment with motion blur elements], 
[directional lighting with motion], 
[shot size], tracking shot / side angle, 
[style], [camera/quality]
```

Example:
```
a ninja in dark outfit sprinting across rooftop, body leaning forward, 
urban rooftop at night with water towers and vents, city lights blurred in background, 
rim lighting from city glow behind, blue tint, 
medium wide shot, tracking shot from the side matching speed, 
cyberpunk action cinematic, shot on RED V-Raptor 25mm 8K motion sharp
```

### Formula 3: Aerial Action
```
[Character description], [specific mid-air pose: spinning / kicking / flipping / diving], 
[environment below and around], 
[dramatic backlighting or rim light emphasizing silhouette], 
[shot size], low angle looking up, 
[style], [camera/quality]
```

Example:
```
a martial artist in white gi performing a spinning roundhouse kick mid-air, 
traditional wooden dojo interior with tatami floor, shoji screens, 
dramatic backlight from windows behind creating a glowing silhouette, dust particles catching light, 
medium wide shot, low angle looking up at the jumping figure, 
martial arts action cinematic, high contrast, shot on Arri Alexa anamorphic 8K
```

### Formula 4: Impact / Moment of Contact
```
[Character description], [exact moment of impact: fist connecting / sword hitting / body crashing], 
[environment], 
[harsh flash lighting or impact lighting], 
[close-up or extreme close-up], [angle emphasizing force], 
[style], [camera/quality]
```

Example:
```
a boxer's gloved fist connecting with opponent's jaw, sweat droplets flying from impact, 
boxing ring under bright ring lights, ropes slightly visible at edge, 
harsh direct flash of ring light freezing the moment, high contrast, 
extreme close-up, side angle, ultra-fast shutter freeze frame, 
sports action photography, gritty dramatic, shot on Sony A1 400mm 8K
```

### Formula 5: Slow-Motion Close-Up
```
[Subject detail: fist / foot / weapon / sweat / debris], [frozen mid-air or slow-motion], 
[environment slightly blurred], 
[dramatic lighting highlighting the subject detail], 
[extreme close-up], macro perspective, 
[style], [camera/quality with slow motion tag]
```

Example:
```
water droplets and sweat frozen in mid-air around a fighter's fist during a punch, 
out of focus gym background, 
harsh side lighting catching each water droplet individually, crystalline highlights, 
extreme close-up, 1000fps slow motion simulation, 
action cinematography, hyper-detailed, shot on Phantom Flex4K macro lens 8K
```

### Formula 6: Reaction / Shockwave
```
[Character reacting: stumbling / falling / crashing through], 
[environment with destruction/debris], 
[dynamic lighting: sparks / explosion flash / dust cloud light], 
[shot size], [angle showing impact scale], 
[style], [camera/quality]
```

Example:
```
a man thrown backward through a market stall, wooden crates shattering, vegetables flying, 
busy Asian night market with stalls and lanterns, 
orange flash light from impact mixing with red lantern glow, debris illuminated, 
wide shot, eye level, showing full body trajectory and destruction path, 
action movie cinematic, high energy, shot on Arri Alexa 24mm 8K
```

---

## Action Sequence Pacing Templates

When assembling multiple action shots into a complete sequence, follow these rhythm patterns:

### Rhythm Pattern A: Build-Up - Burst - Follow-Through (3 Shots)

```
Shot 1: Wind-up (2-3s, static/slow) -> Shot 2: Burst (1-2s, fast/impact) -> Shot 3: Follow-through (2-3s, reaction/aftermath)
```

### Rhythm Pattern B: Wide - Medium - Close - Wide (4 Shots)

```
Shot 1: Wide establish (2s, environment + character) -> Shot 2: Medium action (2s, full-body side view) -> Shot 3: Close-up impact (1s, fist/contact point) -> Shot 4: Wide reaction (2s, aftermath/environmental change)
```

### Rhythm Pattern C: Slow - Fast - Slow (3 Shots)

```
Shot 1: Slow-motion setup (3s, slow wind-up) -> Shot 2: Normal-speed burst (1.5s, rapid combo) -> Shot 3: Slow-motion finish (3s, shockwave of the final blow)
```

---

## Action Prompt Taboos

| Do Not Write | Reason | Alternative |
|--------------|--------|-------------|
| More than two consecutive actions | AI cannot execute them coherently | Split into multiple shots |
| Named martial-arts techniques (e.g., "tornado kick") | AI may not recognize the term | Describe the physical pose: `spinning kick mid-air` |
| Front-facing high-speed motion | Motion blur / anatomical distortion | Use a side profile angle |
| Dynamic shots over 4 seconds | Motion decay | Cut into shorter shots |
| Complex weapon handling (e.g., "reload + aim + fire") | Too many steps | One shot per step |
| Group brawls (more than 3 fighters simultaneously) | Anatomy tangles / mesh clipping | Simplify with a wide shot, or focus on 1v1 |
