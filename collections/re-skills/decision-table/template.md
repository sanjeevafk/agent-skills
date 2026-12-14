# Decision Table Template

Use this template to create decision tables for complex business logic.

## Template

```markdown
# Decision Table: [Rule Name]

**Date:** [YYYY-MM-DD]
**Source:** [Business rule IDs or stakeholder]

---

## Conditions and Actions

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 | ... |
|---|--------|--------|--------|--------|-----|
| **Conditions** | | | | | |
| [Condition A?] | Y | Y | N | N | |
| [Condition B?] | Y | N | Y | N | |
| **Actions** | | | | | |
| [Action X] | X | | X | | |
| [Action Y] | | X | | X | |

## Completeness Check
- Number of conditions: [N]
- Expected rules: 2^N = [value]
- Actual rules: [value]
- Consolidated rules (with "don't care"): [list any]
- Missing rules: [none / list any]
- Contradictions: [none / list any]

## Derived Requirements
- Rule 1: When [Condition A] and [Condition B], the system shall [Action X].
- Rule 2: When [Condition A] and not [Condition B], the system shall [Action Y].
```

## Notes
- For N binary conditions, you need 2^N rules for completeness.
- Use "--" to mark conditions that do not affect the outcome (allows consolidation).
- Every rule must have at least one action.
- No two rules should have identical conditions with different actions.
