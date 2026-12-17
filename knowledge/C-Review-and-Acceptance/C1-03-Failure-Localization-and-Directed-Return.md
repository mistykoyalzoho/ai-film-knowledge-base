# Failure Localization and Directed Return

> Purpose (Rework Card): When an output fails review, pinpoint the earliest broken causality or contract and route the work back to the responsible layer, rather than retrying blindly or tearing everything down.

<img src="../../docs/assets/knowledge/review-return-loop.svg" width="100%" alt="Closed-loop review return back to the earliest broken decision for re-verification" />

## Five-Step Localization

1. **State the observable failure**: Record only phenomena that can be pointed to directly in the text, image, audio, runtime behavior, or published page.
2. **Find the earliest break point**: Ask, "Which single upstream decision, once fixed, makes the downstream problems disappear together?"
3. **Separate cause from symptom**: A character suddenly changing their tune is a symptom; the absence of a stimulus, objective, or shift in knowledge in the preceding scene may be the cause.
4. **Assign the responsible layer**: Story, assets, space/camera, style, platform execution, review evidence, or release boundary.
5. **Preserve approved constraints**: Reopen only the decision that caused the failure; do not automatically alter already-approved story beats, assets, versions, or scope.

## Return Routing

| Observable Failure | Check First | Return Target | Prohibited Pseudo-Fixes |
|---|---|---|---|
| Plot feels flat, character choices ring false, dialogue lacks response | Objective, obstacle, stimulus, tactic, stakes | Script / Director's judgment | Only polishing dialogue lines or adding hype words |
| Drift in face, wardrobe, location, or props | Asset version, locked traits, state continuity | Asset contract | Masking drift with more style keywords |
| Crossing the line, mirrored rooms, teleporting characters, flipped lighting direction | World coordinates, camera projection, action, and light sources | Blocking / Storyboard | Re-rolling generation and hoping for luck |
| Frame looks "polished" but fails to serve the story | Visual concept, information hierarchy, observable function | Visual language design | Stacking director names, lens names, or filters |
| Platform cannot generate as planned | Duration, shot density, prompt syntax, platform capability | Platform translation / Shot splitting | Rewriting already-approved story facts |
| File exists but cannot be evaluated | Output format, openable path, status, and evidence | Delivery layer | Substituting logs and filenames for actual deliverables |
| Images, text, or data cannot be published | Rights, privacy, provenance, licensing | Release boundary | Uploading first and backfilling sources later |

## Single-Variable Retesting

For generation or prompt issues that can be isolated cleanly, change only one primary variable per round and log the result. If a few consecutive iterations still fail, stop tweaking within the same layer and step back to reassess intent, assets, or the production pipeline.

## Return Ticket

```text
Primary Failure: <The single observable issue with the biggest impact on acceptance>
Evidence: <Location, frame, timestamp, or reproducible steps>
Earliest Break Point: <Upstream decision>
Return Layer: <Responsible module>
Preserved Items: <Already-approved elements that must not be changed>
Corrective Action: <One actionable change>
Re-verification Standard: <What observable outcome proves the fix>
```

## Passing Criteria

The return ticket enables another creator to modify only the responsible layer and re-verify the exact same failure point without losing already-approved constraints.
