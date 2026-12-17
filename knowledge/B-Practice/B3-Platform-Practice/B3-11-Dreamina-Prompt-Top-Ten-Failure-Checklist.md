# Dreamina Prompt Top-Ten High-Frequency Failure Checklist
> Purpose (post-writing self-check): Proven fixes for the top 10 production failure cases, selfie-POV phrasing, real-brand prop strategy, and on-screen text avoidance

---

## Top Ten High-Frequency Failures

| # | Failure Type | Wrong Approach | Correct Approach |
|---|--------------|----------------|------------------|
| 1 | Too many actions in a single clip | Cramming 6+ actions into one clip leads to an extremely high failure rate (source claim, not independently verified) | 5-8s = 1 primary action + 1 secondary action; 15s = at most 2 primary actions |
| 2 | Script separated from visual prompt | Writing the visual description first and adding a separate voiceover script causes severe lip-sync drift | Embed dialogue inside the visual description using the `says "[line]"` pattern |
| 3 | Abstract style references | Abstract terms like "luxury aesthetic" force the model to guess | Describe concrete objects and scenes instead of letting the model guess |
| 4 | Conflicting style tags | Stacking three or four different style tags | Pick one clear genre/style tag and do not stack |
| 5 | Cinematic lighting on UGC | Using cinematic lighting terminology in UGC videos creates an unnatural mismatch | For UGC scenes, simply specify "window light" rather than cinematic lighting setups |
| 6 | Literal phone descriptions | "Holding a phone at arm's length" produces a third-person shot of someone holding a phone | Write "the camera is the front-facing phone camera" |
| 7 | Relying on AI-rendered on-screen text | Asking the AI to render readable text/logos/UI outputs garbled text | Overlay all text, logos, and captions in post-production |
| 8 | Writing acronyms verbatim | "UGC" gets mispronounced as "UGG", and "SaaS" gets slurred | Spell out phonetically: UGC -> "You Gee See" |
| 9 | Putting brand names in off-screen voiceover | Off-screen voiceover has no lip-sync anchor, so brand names get mumbled or glossed over | Speak brand names only when the speaker is on-camera |
| 10 | Generic empty backgrounds | Unbranded generic backgrounds create an AI-generated feel | Specify 2-4 real-brand props to boost realism |

## Standard Selfie-POV Phrasing

For standard selfie-POV phrasing, see B3-07 "Seedance Five-Beat Prompt Formula and Yield Optimization" §6.

## Real-Brand Prop Strategy

Specifying 2-4 real-brand props in the prompt immediately doubles perceived realism (even if logo rendering is slightly off, the silhouette and color already convey most of the authenticity — source claim, not independently verified).

| Scene | Recommended Brand Props |
|-------|-------------------------|
| Bedroom / Vanity | Stanley tumbler, Target shopping bag, Sephora bag, AirPods case |
| Kitchen | Starbucks coffee cup, Trader Joe's salad container, sticker-covered MacBook |
| Car interior | Liquid Death can in the cup holder, AirPods on the dashboard, iPhone charging cable on the passenger seat |
| Street scene | Starbucks cup, New Balance sneakers |

Note: This table reflects a US market context. For local or Chinese-market motion-comic/short-drama production, swap in regionally recognizable props (such as local insulated tumbler brands, convenience-store onigiri, etc.).

## Avoiding On-Screen Text and Trademark Filters

**Seedance 2.0 has unreliable text-spelling capability**; prompts requiring readable text, logos, or UI produce garbled output.

Workarounds:
- Brand logos -> overlay in post-production
- Subtitles -> CapCut auto-captions
- App UI demos -> separate screen recording/screenshots, composited in post

**Trademark moderation avoidance**: Do not write names directly; describe visual characteristics instead.

| Target | Safe Phrasing |
|--------|---------------|
| Nike | Iconic striped athletic sneakers |
| Fortnite | Battle royale aesthetic |
| Marvel | Superhero blockbuster style |
| Los Santos | Sun-drenched West Coast city with swaying palm trees |
