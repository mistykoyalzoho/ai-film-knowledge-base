# End-to-End Character Asset Library Setup and Consistency Workflow
> Purpose (Copy-Ready Templates): End-to-end operational manual for building character asset libraries and maintaining character and scene consistency in AI short-drama and motion-comic production
> ✅⚠️ Verification Update (2026-07-09): LumenLine is verified as a real third-party commercial product (lumenline.ai), but its capabilities and consistency ratings are vendor self-claims rather than independent benchmarks, and consistency ratings have no unified standard (original specific numbers have been removed and replaced with qualitative ratings); Dreamina UI operations such as `@ImageN` references and checking "Set as Default Appearance" have been verified as real. Sources such as toutiao, csdn, and php.cn are self-media blogs and have not been independently verified.

---

## 1. Character Asset Library Setup SOP

> Source: http://m.toutiao.com/group/7655269348906517033/ (Source: self-media, not independently verified)

### Five-Step Industry Production SOP

Compliant Script Architecture -> Standardized Storyboarding -> Character Asset Locking -> Precision Video Generation -> Post-Production Frame Repair & Review

Standard industry practice for character asset locking:
```
Lock character seed parameters, standardize the model, standardize prompts, and standardize the visual style to build a dedicated character asset library, reusing the exact same parameter set across the entire series to completely eliminate character drift and inconsistent art styles.
```

### Character Asset Generation Prompt (Copy-Ready)
> Source: https://view.inews.qq.com/k/20260118A05ZQZ00?no-redirect=1 (Source: self-media, not independently verified)

```
Please break down the script for me. Extract every character in this episode thoroughly without omitting anyone, and provide AI prompts for each character in this episode. The character description must focus solely on the character's full-body physical traits, with no other actions—objective description only, no performance cues. Provide three sets of AI prompts per character. Prefix the prompt with: "Outstanding character designer, standard character design output. Full-body three-view turnaround (front, side, back) of the character, with a close-up front-facing bust portrait on the left, pure white background. Slender proportions, small head. Anime style."
```

### Scene Asset Generation Prompt (Copy-Ready)
```
Please break down the script for me. Extract all scenes from this episode (or the opening episode). Provide AI prompts for the performance-area sets only—only the locations where characters perform, with no characters (not even passersby) in frame. Give me a wide establishing shot of each scene, describing every detail of the environment. Provide three sets of AI prompts per scene. Prefix the prompt with: "Anime style. Strong sense of spatial depth. High-end aesthetic."
```

### Scene Expansion Prompt (Copy-Ready)
```
Using this image's visual style as the baseline, generate 10 varied-angle, staggered-elevation scene views around [specific performance scene name], showcasing a 360-degree perspective shift including wide, medium, and close-up shots, high-angle, low-angle, and eye-level framing, as well as telephoto and wide-angle focal lengths. Keep the style consistent.
```

### Prop Asset Generation Prompt (Copy-Ready)
```
Please break down the script for me. Extract all core props in this episode thoroughly without omitting any, and provide AI prompts for each prop. The description must focus solely on the prop's intrinsic characteristics without adding extraneous elements—objective description only. Provide three sets of AI prompts per prop. Prefix the prompt with: "Outstanding prop designer, standard prop design output. Three-view turnaround (front, side, back) of the prop, pure white background. Exquisite detail. Anime style."
```

---

## 2. Character Design Sheet Prompts (Copy-Ready)

### Ancient-Style Female Lead Three-View Turnaround
> Source: https://blog.csdn.net/seoread/article/details/159682536 (Source: self-media, not independently verified)

```
Top-tier Chinese-style CG illustration, AI motion-comic character design sheet, ultra-high detail, 8K resolution. A stunning young ancient Chinese woman with snow-white skin and an ethereal, classically graceful aura. She wears light-blue historical attire made of gossamer-soft fabric with exquisite embroidery, layered inner garments beneath a flowing wide-sleeved outer robe, and delicate gold accessories at her waist. Her long hair is styled into intricate braids adorned with an ornate silver-white headpiece encrusted with sparkling pearls and jade, with tassels hanging naturally for a vivid sense of movement. Her makeup is understated and refined, with slender eyebrows, vibrant lips, and extraordinarily delicate, aesthetic facial features.

Generate a full-body three-view turnaround plus a facial close-up. (The leftmost 1/3 of the frame is occupied by an oversized facial close-up, while the right 2/3 displays the front view, side view, and back view), pure white background, with no extra elements.
```

### Ancient-Style Male Lead Three-View Turnaround
```
Top-tier 3D Chinese-comic art style, highly textured BJD aesthetic, Unreal Engine 5 render, next-gen game character modeling, ultra-high-detail 3D CG character design sheet, cinematic soft lighting, 8K UHD. A strikingly handsome ancient-style male lead, a charismatic and sinister emperor. Exquisitely sculpted facial features, high nose bridge, pale thin lips, brown irises, bewitching upturned phoenix eyes, and a commanding presence. His long hair falls in tousled strands beneath an opulent imperial crown. He wears a luxurious brocade robe interwoven with black and gilded gold, featuring refined silk and metallic textures.

Generate a full-body three-view turnaround plus a facial close-up. (The leftmost 1/3 of the frame is occupied by an oversized facial close-up, while the right 2/3 displays the front view, side view, and back view), pure white background, with no extra elements.
```

### Character Card Profile Template
> Source: https://blog.csdn.net/weixin_50158871/article/details/160576013 (Source: self-media, not independently verified)

```
Character description example:

Name: Yun Shu
Age: 20
Role: White-robed scholar
Traits: Gentle and refined like jade, clean-featured, holds a folding fan, smiles often
Key Outfit: White Confucian scholar's robe, blue sash, jade pendant
Hairstyle: Scholar's topknot, no hair crown
```

Practical Tip: After generating the character, pick the best image from the 4 candidates. **Make sure to check "Set as Default Appearance"**, then save it to the shared character library. Upload this character design sheet using Universal Reference and cite it in the prompt via `@ImageN` (Dreamina references assets by upload index rather than custom character names), such as `"Yun Shu from @Image1 reading in the study, keeping face and outfit consistent"`. Multiple outfits for the same character can be saved separately (e.g., white-robed scholar version, green-robed traveler version, court-official robe version).

---

## 3. Three-Tier Character Consistency Approaches (By Team Scale)

> Source: http://m.toutiao.com/group/7627438666155065908/ (Source: self-media, not independently verified)
> Note: There is no unified evaluation metric for consistency. Ratings in the table below represent qualitative relative comparisons (specific figures such as 0.90+/0.88 from the original post have been removed); capability descriptions in the "Global Character Engine" row are vendor self-claims rather than independent evaluations.

| Approach | Best-Fit Scenario | Consistency (Qualitative, No Unified Metric) | Cost |
|----------|-------------------|----------------------------------------------|------|
| **LoRA Fine-Tuning** | Boutique small teams, long-term IP | High | High (20-50 character turnaround/reference photos, 5-8 hours of training) |
| **IP-Adapter** | Rapid iteration for small-to-medium teams | Medium | Low (requires only 1 front-facing reference image) |
| **Global Character Engine** (e.g., LumenLine — third-party commercial product at lumenline.ai; capabilities and ratings below are vendor self-claims, not independent evaluations) | High-volume mass production, multi-episode series | High (vendor self-claim) | Zero training time, one-click global management |

Selection Advice: Solo creators can start with the free quota of a global character engine; boutique small teams should invest LoRA training in core leads while handling supporting characters quickly with IP-Adapter; high-volume production pipelines can adopt a global character engine.

---

## 4. Fixed Seed + Character Description Template Method

> Source: https://www.php.cn/faq/1534679.html (Source: self-media, not independently verified)

Steps:
1. Record the seed value used when generating the first character image.
2. When generating subsequent images of the same character, manually enter the exact same seed value.
3. Keep the core character prompt unchanged, adjusting only the scene or action description to fit the new composition.

Structured character description format:
```
'[Character Name], 18-year-old female, long straight black hair, brown eyes, oval face, usually wears a red trench coat'
```

ControlNet + IP-Adapter weight configuration:
```
Select an approved front-facing portrait of the character as the reference image. Enable the ControlNet extension, upload the reference image, and set the mode to 'IP-Adapter' or 'Reference Only'. Adjust the weight parameter (typically 0.6-0.9) to balance reference fidelity against creative flexibility.
Pair with edge detection or skeleton maps to further lock pose and silhouette consistency.
```

---

## 5. IP-Adapter Parameter Quick Reference

> Source: https://blog.csdn.net/2401_84760527/article/details/144804757 (Source: self-media, not independently verified)

Weight settings:
- Weight 0.1: Extremely weak reference image influence
- Weight 0.5: Moderate reference influence
- Weight 1.0: Standard
- Weight 1.5+: Begins overfitting, gradually degrading into broken/corrupted outputs

Weight type selection:
- **Linear**: Uniform influence throughout the diffusion process
- **Ease Out**: Strong at the start, then tapers off — choose this when you want both reference fidelity and prompt responsiveness
- **Weak Input**: Reduces influence at the beginning of the processing chain
- **Weak Output**: Reduces influence at the end of the processing chain
- **Strong Middle**: Amplifies influence during the middle stages

---

## 6. Multi-Character Scene Consistency (Key Takeaways)

> Source: http://m.toutiao.com/group/7644075712357450240/ (Source: self-media, not independently verified)

Five core techniques for multi-character scene consistency: locking spatial positions (180-degree axis rule), dividing primary vs. secondary focus (relying mainly on shot/reverse-shot), minimizing physical contact (restraint and negative-space staging), progressive batched generation, and vocal/audio anchors. For the expanded version, see B3-08 "Seedance Multi-Character Scene Consistency in Practice".

---

## 7. Dedicated Facial Consistency Workflow for East Asian Characters

> Source: http://m.toutiao.com/group/7656070606550499903/ (Source: self-media, not independently verified)

1. Generate a full-body three-view turnaround of the character with the face deliberately blurred.
2. Generate a separate close-up/medium-close portrait with crisp facial detail as a second reference image, and pass both together to Seedance 2.0.
3. Alternatively, generate an upper-body design sheet with clear facial detail where the left half allows the AI to crop cleanly and the right-side face is blurred out.

Important: If a supporting character's design sheet includes a weapon, generate an additional version without the weapon—certain shots will require the character empty-handed.

---

## 8. General Motion-Generation Prompt Templates (Copy-Ready)

> Source: http://m.toutiao.com/group/7599200186753204788/ (Source: self-media, not independently verified)

### Character Motion
```
Camera pushes in slightly, protagonist stands on a cliff edge holding a sword, hair gently blowing in the wind, robe hem fluttering lightly, subtle amplitude of motion, natural and fluid, ink-wash ancient style, motion-comic animated clip, duration 3 seconds
```

### Hand Close-Up Motion
```
Protagonist raises a hand to catch an object drifting through the air, fingers moving subtly, camera focused on the hand action, realistic comic style, natural motion, duration 2 seconds, no extraneous movement
```

### Attack Motion
```
Antagonist swings a sword to attack, arm slashing rapidly, blade trailing subtle light-and-shadow VFX, camera tracking the blade's movement, tense atmosphere, ancient wuxia style, duration 3 seconds
```

Core Principle: Motion prompts must restrain movement amplitude to avoid overly complex choreography (which easily distorts in AI generation); prioritize combining **subtle character motion + camera movement**.

---

## 9. Detailed Action Description Template (Copy-Ready)

> Source: https://blog.csdn.net/seoread/article/details/159682536 (Source: self-media, not independently verified)

```
Action description: Gripping a short dagger, Su Ruohan steps forward slowly with steady footing, her light-blue robe hem and hair strands drifting gently with her movement. Across from her, Xiao Ye sits in a wheelchair with an unruffled expression and composed posture, his chest rising and falling with calm, realistic breathing as his cold gaze locks onto the female lead.

Camera language: Slow push-in (Slow Zoom in), gradually closing the physical distance between the two. Candlelight glints briefly along the blade's edge. Maintain ultra-high 3D CG image quality, realistic and fluid physical motion, stable facial features and limbs, with zero visual distortion.
```

---

## 10. Removing the AI-Generated Feel — Four-Stage Photorealistic Physical Rendering Workflow

> Source: http://m.toutiao.com/group/7648455441186128390/ (Source: self-media, not independently verified)

Your role is a **professional portrait photographer**, not a keyword typist. Follow the four-stage creative workflow: **Scene Definition -> Optical Physics -> Imperfection Preservation -> Atmosphere Building**:

### 1. Narrative Scene Anchoring
Do not define "she is beautiful"; define "where she is and what she is doing." Force narrative elements into the prompt, such as "a writer by a morning windowsill, a half-finished Americano beside her hand."

### 2. Precision Optical Control Keywords
Always include **film grain**, **shallow depth of field**, and a specific focal length such as an **85mm lens**. Use **Rembrandt lighting** or **natural window side lighting** to carve high-contrast shadows across the face.

### 3. Non-Destructive "Imperfection" Preservation
Positive directives: "visible skin texture", "realistic pores", "peach fuzz in the sunlight"

Negative clamps: "overly smooth", "plastic skin", "Instagram filter", "liquefied effect"

### 4. Chemical / Physical Reaction Simulation
```
golden sunlight glistening on slightly sweaty skin
```
Color science: "Agfa Vista film color science"
