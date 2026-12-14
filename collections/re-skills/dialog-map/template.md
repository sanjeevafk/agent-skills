# Dialog Map Template

Use this template to document screen inventories, navigation paths, and transition rules.

## Template

```markdown
# Dialog Map: [Project Name / Feature Area]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]

---

## Screen Inventory

| Screen ID | Screen Name | Purpose | Use Cases | Access Roles |
|-----------|------------|---------|-----------|-------------|
| SCR-[nn] | [Name] | [Purpose] | [UC-x, UC-y] | [Roles] |

---

## Navigation Paths

### From: [Screen Name] (SCR-[nn])

| # | Trigger | Guard | Target Screen | Action |
|---|---------|-------|---------------|--------|
| 1 | [User action] | [Condition] | [Target] (SCR-[nn]) | [Processing] |
| 2 | Cancel / Back | None | [Target] (SCR-[nn]) | [Discard/preserve] |
| 3 | Timeout | Session inactive | [Target] (SCR-[nn]) | [Save draft/warn] |

*(Repeat for each screen)*

---

## Use Case to Screen Mapping

| Use Case | Step | Screen | User Action |
|----------|------|--------|-------------|
| [UC-x] | Step 1 | SCR-[nn] | [Action] |

---

## Validation Checklist

- [ ] Every use case step maps to a screen
- [ ] Every screen has at least one incoming and outgoing path
- [ ] Cancel/Back navigation defined for all applicable screens
- [ ] Error recovery paths defined for screens with user input
- [ ] Timeout behavior specified for sensitive screens
- [ ] Role-based access marked on every screen
```

## Notes
- A dialog map is a navigation model, not a wireframe.
- Every arrow must have a trigger label. Unlabeled arrows are ambiguous.
