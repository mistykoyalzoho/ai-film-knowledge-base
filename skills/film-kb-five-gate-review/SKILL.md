---
name: film-kb-five-gate-review
description: >-
  Apply Layer C1 (Review and Acceptance, 7 notes) from the pure-English AI Film
  Knowledge Base to audit AI film deliverables across five gates (script,
  storyboard/blocking, keyframes, motion/video, audio/final cut), freeze inputs
  and scope, assign truthful evidence statuses, and issue directed returns to
  the earliest broken decision instead of blind regeneration.
---

# AI Film Review & Acceptance Gate (C1)

Separate "generated something" from "genuinely passes acceptance." Never treat
file existence, schema completeness, or automated script checks as proof of
visual quality, motion continuity, or user sign-off.

Index: [C1-00-Review-and-Acceptance-Index.md](../../knowledge/C-Review-and-Acceptance/C1-00-Review-and-Acceptance-Index.md)

## Review Workflow

1. **Freeze inputs & scope** — [C1-02 Input Freezing and Scope Conservation](../../knowledge/C-Review-and-Acceptance/C1-02-Input-Freezing-and-Scope-Conservation.md): confirm locked script, character sheets, style anchors, and runtime before reviewing.
2. **Run the Five-Gate Acceptance Check** — [C1-04 AI Film Five-Gate Acceptance](../../knowledge/C-Review-and-Acceptance/C1-04-AI-Film-Five-Gate-Acceptance.md):
   - Gate 1: Story & Script integrity
   - Gate 2: Storyboard, Blocking & Axis/Continuity plan
   - Gate 3: Keyframes, Identity & Visual Look consistency
   - Gate 4: Video Motion, Physics & End-Frame continuity
   - Gate 5: Audio, Timing, Cuts & Final Delivery
3. **If any gate fails, issue a Directed Return** — [C1-03 Failure Localization and Directed Return](../../knowledge/C-Review-and-Acceptance/C1-03-Failure-Localization-and-Directed-Return.md):
   - Trace the defect back to the **earliest invalidated decision** (e.g., an eye-line flip in a video clip may originate in Gate 2 blocking rather than Gate 4 generation).
   - Always include five fields in a directed return notice:
     1. **Failed gate**
     2. **Observed evidence** (exact shot/timestamp/frame defect)
     3. **Protected passing items** (constraints that must NOT be broken during the fix)
     4. **Required correction** (specific upstream decision to revise)
     5. **Resubmission proof** (what artifact/evidence verifies the fix)
4. **Assign truthful status & evidence level** — [C1-01 Status and Evidence Levels](../../knowledge/C-Review-and-Acceptance/C1-01-Status-and-Evidence-Levels.md): distinguish draft, self-checked, real-output evidenced, and designated-reviewer accepted (`"Accepted"` / `"User-Confirmed Pass"`).

## Additional C1 Gates

- Extracting or auditing reusable Skill modules → [C1-05 Skill Module Review and Standalone Standards](../../knowledge/C-Review-and-Acceptance/C1-05-Skill-Module-Review-and-Standalone-Standards.md)
- Publishing notes or visual assets publicly → [C1-06 Public Knowledge and Image Release Gate](../../knowledge/C-Review-and-Acceptance/C1-06-Public-Knowledge-and-Image-Release-Gate.md)
