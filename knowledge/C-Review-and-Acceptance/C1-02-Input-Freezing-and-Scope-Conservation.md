# Input Freezing and Scope Conservation

> Purpose (Kickoff Gate): Lock down the latest requirements, full scope, prohibitions, and minimum evidence before production, revision, or release, preventing legacy projects, outdated versions, and side optimizations from bleeding into the current deliverable.

## Four-Item Freeze Card

| Field | Must Specify Clearly |
|---|---|
| Named Deliverable | What the recipient is ultimately meant to receive directly |
| Current Sources | Which prose documents, assets, links, decisions, or versions are genuine inputs |
| Current Prohibitions | Which items are rejected, halted, retired, unauthorized for public release, or immutable |
| Minimum Evidence | What real, verifiable outcome proves this round is complete |

For simple tasks, these four items can be tracked internally; for complex, batch, release, or cross-module tasks, keep a reviewable written record.

## Latest Instructions Override Old Plans

As soon as the goal, scope, subject, medium, or stop-list changes:

1. Immediately halt any generation, writing, or release that conflicts with the new requirements;
2. Revoke conflicting conclusions instead of keeping the old plan alive with a "fix it later" deferral;
3. Update the freeze card;
4. Re-verify which completed outputs can still be retained;
5. Resume from the earliest affected step.

## Three-Point Check Before Expanding Scope

Whenever you are about to add a module, tool, dependency, file, fidelity tier, or step, compare:

- What the original goal is;
- How this action increases the acceptance pass rate of the named deliverable;
- Whether a smaller, reversible, equally effective alternative exists.

If the action does not improve acceptance pass rates, or introduces more problems than it solves, record it as a future candidate rather than bringing it into the formal scope of this round.

## Minimum Specification for "Full Coverage"

Whenever a task specifies "all", "every", or "complete", you must simultaneously state:

- Freeze timestamp and source boundaries;
- Item-by-item checklist or auditable index;
- Deduplication and cleanup rules;
- Boundaries that cannot be covered;
- The distinction between sampling and full coverage.

Keyword scans can only produce candidates for review; they cannot by themselves prove complete coverage.

## Passing Criteria

- [ ] Latest requirements have not been overridden by an old plan
- [ ] Named deliverable matches the delivery medium
- [ ] Prohibitions can actually be verified in the output artifact
- [ ] Every scope expansion yields a direct acceptance gain
- [ ] Every "all / complete" claim includes a checklist, rules, and explicit boundaries
- [ ] Minimum evidence matches the deliverable type
