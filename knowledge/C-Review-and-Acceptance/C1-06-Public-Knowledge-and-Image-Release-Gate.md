# Public Knowledge and Image Release Gate

> Purpose (Release Gate): Before any text, image, diagram, or knowledge note enters the public repository, verify originality, provenance, privacy, reusability, currency, and GitHub readability item by item.

<img src="../../docs/assets/knowledge/public-image-gate.svg" width="100%" alt="Five-step public image release gate covering authorship, privacy, purpose, manifest registration, and publication" />

## Four Tiers of Text Admission

| Verdict | Criteria | Disposition |
|---|---|---|
| Admit | Original or compliant citation, facts verified, scope boundaries clear | Publish |
| Admit After Revision | Outdated, erroneous, or overgeneralized, but correctable with reliable evidence | Correct and log |
| Admit With Qualifiers | Empirical heuristics, cultural tendencies, candidate methods, or time-sensitive facts | Mark status, timestamp, and invalidation conditions |
| Exclude | Fabricated, unsourced claims, verbatim block copying, private content, or unverifiable rights | Do not publish |

## Image-by-Image Release Gate

On 2026-10-20, the maintainer explicitly authorized the public release of existing knowledge illustrations. This edition has published 696 distinct source image files and restored 730 in-text displays, alongside 10 public methodology SVGs. The blanket hold-for-authorization restriction from earlier editions has been lifted. For per-image files, purposes, licenses, hashes, and placements, see the [Image Manifest](../../docs/IMAGE_MANIFEST.json); to browse the visuals directly, see the [Image Gallery](../../docs/IMAGE_GALLERY.md). Public release status does not equal user aesthetic approval, nor does it elevate a teaching illustration into an authentic film frame or real-world camera-parameter evidence.

Every image slated for public release must have an asset record:

| Field | Required Content |
|---|---|
| File | Stable relative path within the repository |
| Author / Generator | Person authorized to grant rights or a clearly identified source organization |
| Rights Basis | Original self-authored work, explicit open license, public domain, or written authorization |
| Knowledge Purpose | Which specific knowledge point it explains |
| Modification Notes | Cropped, annotated, redrawn, or unmodified |
| Placement | Which knowledge notes embed it |
| Alt Text | Accurate description understandable without viewing the image |
| Review Status | Approved, pending provenance, or excluded |

Any of the following disqualifies an image immediately:

- Known only as "found online," with no traceable original page, author, or license;
- Film stills, course slides, book pages, social media screenshots, or brand assets lacking explicit redistribution rights;
- Contains personal identity, private projects, internal UIs, accounts, local paths, secrets/keys, or unreleased assets;
- Visually attractive but fails to explain the accompanying prose knowledge;
- License terms conflict with the repository license;
- Image nature cannot be clearly stated, or a generated teaching illustration is misrepresented as an authentic film frame or production evidence.

## GitHub Readability Gate

- Place each image beside the paragraph it explains; do not build a decorative gallery detached from the body text.
- Use PNG, JPEG, WebP, GIF, or SVG formats that render natively on GitHub.
- Ensure filenames are stable with no local absolute paths; relative links must pass validation.
- Provide specific alt text for every image - never write generic labels like "image" or "diagram."
- Text inside diagrams must remain legible at standard desktop and mobile widths; large graphics must provide clear titles and legends.
- Existing teaching illustrations that have maintainer authorization and manifest registration are published normally; newly introduced external images are registered by actual provenance and license rather than blocked by the previous edition's blanket exclusion rule.

## Publication Boundary

Reusable knowledge does not equal all local content. Public repositories normally exclude: personal projects, private postmortems, raw conversations, personal profiles, internal runtime logs, company/client materials, credentials, account states, local configurations, and assets with unclear rights.

Public contact information is an exception explicitly authorized by the maintainer; other personal information does not automatically inherit publication permission merely by residing in the same knowledge base.

## Pass Criteria

- [ ] Every public image has an asset manifest entry and a rights basis
- [ ] Every external factual claim has an appropriate source, timestamp, or qualifier
- [ ] Private layers and personal projects have not been copied over
- [ ] Images map one-to-one with knowledge points and carry accurate alt text
- [ ] Local link, privacy, and secret scans pass
- [ ] Public pages are directly readable on GitHub
- [ ] "Internal verification passed" and "user acceptance confirmed" are recorded separately
