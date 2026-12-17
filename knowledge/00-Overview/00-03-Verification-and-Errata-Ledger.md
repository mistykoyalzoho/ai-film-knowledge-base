# Verification and Errata Ledger

> This ledger records issues in publicly published knowledge content only. It does not track personal projects, private postmortems, or internal work-in-progress status.

## Known Boundaries of the Current Public Edition

| Item | Current Status | Handling Policy |
|---|---|---|
| Local Images | 730 images are unpublished; reserved slots have been replaced with 730 missing-image notices | Restore only after verifying rights on a per-image basis; no bulk default licensing |
| Platform Practice Notes | Subject to change as models, features, pricing, durations, permissions, or syntax evolve | Re-verify against official sources on the day of use; submit an erratum for outdated content |
| External Links | May break or change over time | Update only to verifiable sources; never reconstruct original text from summaries or memory |
| Multilingual Content | The current knowledge base body uses Simplified Chinese as its master edition | Submit translations separately; never silently alter facts from the source text |

## Errata Entry Format

```markdown
### YYYY-MM-DD - Filename

- Issue:
- Source Location:
- Evidence or Reproduction:
- Proposed Change:
- Status: Pending Verification / Confirmed / Fixed / Not Adopted
- Source:
```

## Submission Channels

- Publicly reproducible issues: GitHub Issues.
- Method discussions and additions: GitHub Discussions.
- Privacy- or security-sensitive information: Do not open a public Issue; contact `haldissita@gmail.com`.

Statements such as "someone said so", "models usually know this", or "an old note mentioned it" cannot stand alone as evidence for an erratum. When a claim cannot be verified, leave its status as unknown.
