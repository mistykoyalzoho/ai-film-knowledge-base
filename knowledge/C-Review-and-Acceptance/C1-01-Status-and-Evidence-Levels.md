# Status and Evidence Levels

> Purpose (Status Note): Prevent overclaiming "I checked it," "the script ran," or "the file was generated" as content approval, deliverable acceptance, or user sign-off.

## First Separate Four Classes of Fact

<img src="../../docs/assets/knowledge/evidence-ladder.svg" width="100%" alt="Evidence-level ladder separating structure, content, real output, and reviewer acceptance" />

| Level | What It Can Prove | What It Cannot Prove | Typical Evidence |
|---|---|---|---|
| E1 Structural Evidence | Files, fields, links, and dependencies exist | Content is accurate or usable | File inventory, schema validation, link check |
| E2 Content Evidence | Prose, prompts, storyboards, or designs can be judged item by item | Tools can execute or visuals actually hold up | Full text, diff table, review log |
| E3 Runtime / Visual Evidence | Code genuinely executes, images are actually visible, video/audio genuinely plays back | The user has approved it | Execution output, image-by-image inspection, full playback, accessible link |
| E4 Acceptance Evidence | Designated reviewer explicitly accepts, adopts, or approves | Permanent stability or suitability for all tasks | Explicit confirmation, merge decision, formal asset status |

## Unified Status Terms

| Status | Definition | Minimum Evidence |
|---|---|---|
| Draft | Content exists, but this round's self-check is not yet complete | Viewable draft |
| Internally Verified | Producer checked against applicable gates and passed, not yet handed to final reviewer | Deliverable-matched evidence from E1/E2/E3 |
| Delivered for Review | Reviewer has received a real, judgeable output | Directly openable, readable, watchable, or runnable |
| User Approved | Reviewer explicitly accepts or adopts the output | Explicit confirmation record |
| Incomplete / Verify Further | Key outputs, evidence, permissions, or real-world experience are still missing | Gaps and next verification action |
| Retired | Decided no longer to be used in current production | Retirement rationale, replacement, or non-reinstatement condition |

## Evidence Must Match the Deliverable

| Deliverable | Minimum Completion Evidence |
|---|---|
| Script / Prompt / Knowledge Note | Full text in the user-specified format |
| Storyboard | Readable shot list, closed duration math, spatial and continuity check |
| Image / Asset | Actually visible image, version, and candidate/final status |
| Video / Audio | Playable file and full watch/listen log |
| Skill | Visible change produced on real artifacts; structural checks record only structural status |
| Data Conclusion | Timestamp, source, scope/definition, calculation steps, and known boundaries |
| GitHub Release | Public page, commit or tag, downloadable artifacts, online check results |

## Gate-Clearance Phrasing

Write a qualifying status conclusion as:

> `<Object>` has reached `<Status>`; evidence is `<openable or verifiable result>`; this does not yet prove `<higher-level fact>`.

For example: "This Skill passed structural verification with 19 dependencies closed; this does not yet prove that all 19 modules have passed real-project and user acceptance."
