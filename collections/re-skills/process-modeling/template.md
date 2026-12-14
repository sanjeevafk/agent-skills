# Process Model Specification Template

Use this template to document a process model with its diagram, actors, and derived requirements.

## Template

```markdown
# Process Model: [Process Name]

**Process ID:** [PM-001]
**Status:** [Draft / Reviewed / Approved]
**Author:** [Name]
**Date:** [YYYY-MM-DD]

---

## Process Overview
[One paragraph describing what this process accomplishes.]

## Actors (Swimlanes)

| Lane | Actor / Role | Responsibility |
|------|-------------|----------------|
| 1 | [Role A] | [What this actor does in this process] |
| 2 | [System Name] | [Automated actions] |
| 3 | [Role B] | [What this actor does] |

## Trigger
[What event initiates this process?]

## Preconditions
- [What must be true before this process begins]

## Process Flow

| Step | Swimlane | Action | Output |
|------|----------|--------|--------|
| 1 | [Actor] | [Action description] | [Result] |
| D1 | [Actor] | DECISION: [Condition?] | Yes --> Step X, No --> Step Y |
| F1 | -- | FORK: parallel paths begin | |
| 2a | [Actor] | [Parallel action A] | |
| 2b | [Actor] | [Parallel action B] | |
| J1 | -- | JOIN: parallel paths merge | |

## Handoffs

| From | To | What is Handed Off | At Step |
|------|-----|-------------------|---------|
| [Actor A] | [System] | [Data or artifact] | Step N |

## Derived Requirements

| Req ID | Requirement Statement | Source (Diagram Element) |
|--------|----------------------|------------------------|
| | [Requirement from action] | Step N |
| | [Requirement from decision] | Decision D1 |
| | [Requirement from handoff] | Handoff at Step M |

## Postconditions
- [What is true after successful completion of this process]
## Validation
- [ ] Reviewed with [Actor A role]
- [ ] Reviewed with [Actor B role]
- [ ] All decision branches have defined outcomes
- [ ] All handoffs have derived requirements
```

## Notes
- Keep each diagram to 7-15 actions. Split larger processes into sub-processes.
- Every handoff is a candidate for a notification or data transfer requirement.
