# Dreamina Image Seven-Part Formula and Weighting Methods
> Purpose (writing image prompts): Seedream 5.0 seven-part formula, bracket weighting behavior, and five-element streamlined method
> ✅ Seedream 5.0 version number verified (2026-07-05). ⚠️ Bracket behavior: community tests report that parentheses in Dreamina weaken weight (undocumented in the official manual, and a conflicting `()` -> `[]` -> `{}` three-tier weighting claim also circulates) — **verify against the live UI**; the safe approach is to avoid parentheses and instead use natural-language front-loading, comma-separated listing, or heavy-bracket emphasis.

---

## 1. The Seven-Part Formula

Applies to Dreamina Seedream 5.0 and similar image generation models. Each layer has a clear job: subject locks who, scene locks where, style locks the overall tone, lighting locks texture, camera language locks perspective, detail/quality locks fidelity, and technical parameters lock output specs.

```
Subject Description + Scene & Environment + Style Direction + Lighting & Atmosphere + Camera Language + Detail & Quality + Technical Parameters
```

### Component Breakdown

| Section | Function | Example |
|---------|----------|---------|
| Subject Description | Locks the appearance of the core character or object | A young Asian woman wearing an off-white linen maxi dress, with short wavy hair |
| Scene & Environment | Locks the location where the frame takes place | A window seat inside a sunlit Japanese-style zakka coffee shop in the early morning |
| Style Direction | Defines the overall aesthetic sensibility of the final image | Cinematic photography, warm Japanese lifestyle aesthetic |
| Lighting & Atmosphere | Shortcut to tactile visual quality | Morning sunlight slanting in from the left window, creating a soft golden rim light along the backlit edges |
| Camera Language | Defines the viewer's perspective | Medium shot composition, shallow depth of field, blurred green foliage silhouettes in the foreground |
| Detail & Quality | Controls rendering precision | Realistic skin texture, crisp sweater knit texture, natural light dapple |
| Technical Parameters | Locks output specifications | Vertical 9:16, 4K |

### Complete Example (Ready to Copy and Adapt)

```
A young Asian woman wearing an off-white linen maxi dress, with short wavy hair, holding a steaming cup of latte with both hands.
A window seat inside a sunlit Japanese-style zakka coffee shop in the early morning, with wooden shelves behind her filled with ceramics.
Cinematic photography, warm Japanese lifestyle aesthetic.
Morning sunlight slanting in from the left window, creating a soft golden rim light along the backlit edges.
Medium shot composition, shallow depth of field, blurred green foliage silhouettes in the foreground.
Realistic skin texture, crisp sweater knit texture, natural light dapple.
Vertical 9:16, 4K.
```

## 2. Emphasis and Weighting Methods (⚠️ Bracket Behavior Unconfirmed — Verify Live)

⚠️ **There is no official ruling on parenthesis weighting in Dreamina**: community tests report that stacked parentheses such as `(((subject)))` trigger weakening filters and lower priority in Dreamina — the more layers, the weaker the subject becomes. However, the official manual does not document parenthesis behavior, and a conflicting `()` -> `[]` -> `{}` three-tier weighting claim also circulates in the community. Since the two claims contradict each other, **verify against the live UI of your exact version**.

**Safe approach: avoid parentheses**, and instead use the following emphasis methods that work reliably in Dreamina:

```
1. Natural-language front-loading — place the core subject at the very beginning of the prompt (AI models prioritize earlier tokens)
2. Parallel listing — list key attributes flatly separated by commas, e.g., "orange tabby cat, round face, amber eyes"
3. Em-dash anchoring — use an em-dash to lock in critical details, e.g., "orange tabby cat — warm-toned fur, tabby stripes"
4. Bracketed emphasis on core traits — e.g., "[brown wavy hair] [off-white linen maxi dress]" (in Chinese-UI prompts, fullwidth square brackets are commonly used for this)
```

Comparison example:

```
Plain: A cat sitting on a windowsill
Safe emphasis: [Orange tabby cat] sitting on a rainy windowsill — warm-toned fur, round face, amber eyes
(Avoid: A (((orange tabby cat))) sitting on a rainy windowsill — parenthesis behavior is disputed; do not rely on it without testing first)
```

## 3. Five-Element Streamlined Method

If the seven-part formula feels too complex, use this streamlined sequence:

```
Subject -> Background -> Style -> Color -> Atmosphere
```

| Element | Explanation | Example |
|---------|-------------|---------|
| Subject | Core character or object | A young woman in Hanfu holding a round silk fan |
| Background | Environmental setting | Inside a Suzhou garden moon gate, dappled bamboo shadows, slightly damp stone steps |
| Style | Visual genre | Meticulous ink-wash style / photorealistic photography style |
| Color | Palette and light/shadow | Low-saturation Morandi gray tones / teal-and-orange contrast |
| Atmosphere | Emotional infusion | Quiet solitude / festive celebration atmosphere |

## 4. Three Common Beginner Pitfalls

1. **Prompts that are too long and disorganized**: Clear structure matters far more than word count.
2. **Putting important elements at the end**: AI models prioritize tokens near the front; place the core subject at the very beginning.
3. **Generating once without iterating**: An unsatisfactory first image is not a reason to give up — refine the prompt and iterate.
