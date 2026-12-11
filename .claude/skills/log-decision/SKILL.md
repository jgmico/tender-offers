---
name: log-decision
description: Append a decision to the active offer's decision log (work/decision-log.md) in the standard format. Use whenever the human decides something, a gate is approved, Claude chooses between options, or deviates from the plan.
---

# Log decision

1. Open `offers/<id>/work/decision-log.md` and find the last `D-NNN` id; the new one is the next number.
2. **Append** (never edit previous entries) using this exact format:

```markdown
### D-NNN · YYYY-MM-DD · Phase N · <short title>
- **Decision:** <what was decided, one or two sentences>
- **Why:** <reason, with references>
- **Options considered:** <alternatives, or "none">
- **Decided by:** human (<name>) | Claude (auto, low impact) | Claude (pending human check)
- **Refs:** <R-xxx, S-xx, P1 §x, I-xx, file names>
```

3. If it changes or reverses an earlier decision, add `- **Supersedes:** D-xxx`.
4. If the decision closes an item in `04-inputs-needed.md`, update that item's status and answer.
5. Confirm to the user in one line: `Logged D-NNN: <title>`.

When unsure whether to log: log it. Small and frequent is better than a reconstruction later.
