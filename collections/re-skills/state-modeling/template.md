# State Modeling Template

Use this template to create state-transition diagrams and state tables.

## Template

```markdown
# State Model: [Object Name]

**Date:** [YYYY-MM-DD]
**Author:** [Name]

---

## States

| State | Description | Entry Condition | Is Terminal? |
|-------|-------------|-----------------|-------------|
| [Name] | [What this state means] | [How the object enters this state] | Yes/No |

## Events

| Event | Description | Source |
|-------|-------------|--------|
| [Name] | [What triggers this event] | User / System / External |

## State Table

| State \ Event | [Event 1] | [Event 2] | [Event 3] | [Event 4] |
|--------------|-----------|-----------|-----------|-----------|
| [State 1] | [transition/action] | | | |
| [State 2] | | [transition/action] | | |
| [State 3] | | | [transition/action] | |

Cell format: -> [New State] / [action] | error: [message] | -- (impossible/no change)

## State-Transition Diagram (Text)

```
[Initial] --> (State 1) --event [guard] / action--> (State 2)
                                                       |
                                                event / action
                                                       v
                                                    (State 3) --> [Terminal]
```

## Derived Requirements

| Requirement ID | State | Event | Requirement |
|---------------|-------|-------|-------------|
| [ID] | [State] | [Event] | When [event] and object is [state], the system shall [action] |

## Guard Conditions

| Guard | Definition | States Where Applied |
|-------|-----------|---------------------|
| [Name] | [Precise condition] | [Which transitions use this guard] |
```

## Notes
- Fill in EVERY cell in the state table. Empty cells are missing requirements.
- Terminal states should have no outgoing transitions.
- Every state (except terminal) must have at least one outgoing transition.
