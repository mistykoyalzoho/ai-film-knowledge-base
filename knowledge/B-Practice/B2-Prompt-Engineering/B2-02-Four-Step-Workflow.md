# Four-Step Workflow
> Purpose (Workflow): A standard four-step workflow from creative idea to final prompt, paired with an output quality checklist to ensure every output meets the standard.

## Four-Step Workflow Overview

<img src="../../../docs/assets/knowledge/prompt-four-step.svg" width="100%" alt="Four-step prompt workflow from intent and decomposition to assembly and review return" />

```
Step 1: Clarify Intent (What do you want to make?)
    ↓
Step 2: Decompose the Frame (What is in the frame?)
    ↓
Step 3: Assemble the Prompt (Build with the 7 fields)
    ↓
Step 4: Inspect the Output (Does it meet the standard?)
```

---

## Step 1: Clarify Intent

Before writing any prompt, answer these three questions first:

1. **What is the use case?** — Image generation / Video generation / Storyboard script document / Creative exploration
2. **What is the emotional tone?** — Lock it down with 1-2 mood descriptors (e.g., oppressive, warm, epic, slice-of-life)
3. **Who or what is the core subject?** — Describe the single most important visual element in one sentence

Only move to the next step after locking in all three answers. If any of the three is vague, the prompt output will inevitably drift.

Decision criterion: If you can state clearly in one sentence "what kind of image/video I want" -> proceed to Step 2. If not -> return to the creative ideation stage first.

---

## Step 2: Decompose the Frame

Break the idea down into the seven fields (refer to the seven-field definitions in B2-01) and fill them in field by field.

Recommended practical order:
1. Fill in **Subject** first — the most important element, which defines the core of the frame
2. Next, fill in **Environment** — where the subject is located
3. Then, fill in **Action** — what the subject is doing
4. Next, fill in **Lighting** — choose light direction and quality based on the emotional tone (check B2-06)
5. Then, fill in **Composition** — choose shot scale and camera angle based on the subject and action
6. Finally, fill in **Style** and **Camera/Quality** — choose based on the use case and target platform

Checkpoints while filling in:
- Every field must have at least 1 concrete descriptor; no field may be left blank
- Is the Subject field specific enough? (Do not just write `a girl`)
- Does the Lighting field match the emotional tone locked in Step 1?

---

## Step 3: Assemble the Prompt

Concatenate the seven fields in order, separated by commas, to form a complete English prompt.

Assembly rules:
1. **Fixed order**: Subject -> Action -> Environment -> Lighting -> Composition -> Style -> Camera/Quality
2. **Comma-separated**: Separate fields with a standard comma `,`
3. **Primary before secondary**: Within each field, place the most important descriptors first
4. **Control total length**:
   - Image generation prompts: 50-150 words recommended
   - Video generation prompts: 30-80 words recommended (video models have lower compliance with long prompts; applies to short English prompt workflows—Dreamina's native long-prompt workflow is not subject to this limit, see the B3-Platform-Practice group)
5. **Avoid negative phrasing**: AI models interpret negative words inconsistently; use positive descriptions instead (e.g., instead of `no background`, write `solid white background`)
6. **Avoid vague modifiers**: Avoid non-specific words like `beautiful`, `nice`, or `good`

Example assembly walkthrough:

| Step | Field | Content |
|------|-------|---------|
| 1 | Subject | `a young woman with messy auburn hair` |
| 2 | Action | `sitting on a fire escape, smoking a cigarette` |
| 3 | Environment | `rainy New York alley at night, fire escapes and brick walls` |
| 4 | Lighting | `neon pink and blue light reflecting on wet surfaces` |
| 5 | Composition | `medium shot, dutch angle, shallow depth of field` |
| 6 | Style | `neo-noir cinematic, moody atmospheric` |
| 7 | Camera | `shot on Arri Alexa, anamorphic, 8K, film grain` |

**Final Prompt:**
```
a young woman with messy auburn hair, sitting on a fire escape smoking a cigarette, rainy New York alley at night with fire escapes and brick walls, neon pink and blue light reflecting on wet surfaces, medium shot dutch angle shallow depth of field, neo-noir cinematic moody atmospheric, shot on Arri Alexa anamorphic 8K film grain
```

---

## Step 4: Inspect the Output

After generating the image/video, verify it item by item against the checklist below:

### Mandatory Checks (any failure requires revision)

| ID | Check Item | Pass Standard |
|----|------------|---------------|
| C1 | Subject Consistency | The visual subject matches the prompt's Subject field, with no extra or missing characters |
| C2 | Action Accuracy | The subject's pose/action matches the description in the Action field |
| C3 | Lighting & Atmosphere | Light direction and quality match the Lighting field, and the atmosphere fits the emotional tone |
| C4 | Composition & Shot Scale | Shot scale and angle match the Composition field |
| C5 | Style Unity | Visual style matches the Style field, with no conflicting styles mixed together |
| C6 | Image Quality Standard | Sharpness and level of detail meet the requirements in the Camera/Quality field |

### Common Issue Troubleshooting Guide

| Symptom | Cause | Fix |
|---------|-------|-----|
| Wrong subject count (too many/too few people) | Subject description is not explicit enough | Add count qualifiers such as `a single person` or `exactly two women` |
| Action is not executed | Action description is too complex | Simplify to a single core action and remove secondary actions |
| Lighting direction is reversed | Conflicting Lighting keywords | Delete contradictory light-source terms and keep only one primary light source |
| Wrong shot scale (wanted close-up, got wide shot) | Composition descriptors appear too late in the prompt | Move shot-scale keywords earlier in the prompt |
| Mixed styles | Two contradictory styles were written in the Style field | Keep only one dominant style |

### Revision & Iteration Principles
- Change only one field per iteration and observe how the output shifts
- Regenerate after each change and run through the checklist again
- Do not iterate on the same prompt more than 3 times; if it still fails to meet the standard, return to Step 1 and re-examine your intent
