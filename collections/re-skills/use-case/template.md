# Use Case Template

Use this template to write a single use case specification.

## Template

```markdown
## Use Case [ID]: [Name -- verb phrase]

**Primary Actor:** [Role or user class]
**Priority:** [High / Medium / Low]
**Frequency:** [How often this occurs]
**Status:** [Draft / Reviewed / Approved]

### Description
[One sentence describing the goal of this use case.]

### Trigger
[What event causes this use case to begin.]

### Preconditions
- [What must be true before this use case starts]
- [These are assumed, not tested by the use case]

### Postconditions
- [What is guaranteed to be true after successful completion]

### Normal Flow
1. [Actor action or system response]
2. [Actor action or system response]
3. [Actor action or system response]
4. [Continue until goal is achieved]

### Alternative Flows

**[Step]a: [Brief description]**
At step [N], if [condition]:
1. [Step]
2. [Step]
3. [Resume at step X / Use case ends]

### Exceptions

**[Step]a: [Brief description]**
At step [N], if [error condition]:
1. [System response]
2. [Actor action or recovery]
3. [Resume at step X / Use case ends]

### Business Rules
- [BR-ID]: [Rule that governs behavior in this use case]

### Notes
- [Additional context, constraints, or open questions]
```

## Notes
- Keep the normal flow to 7-12 steps. If longer, consider splitting.
- Each step should have a clear actor (user does X, system does Y).
- Alternative flows are valid variations; exceptions are error conditions.
- Preconditions are assumed true -- they are not validated by this use case.
