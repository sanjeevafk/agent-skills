---
name: state-modeling
description: Create state-transition diagrams and state tables to model object lifecycle behavior. Use when requirements involve objects that change state based on events and where valid transitions must be constrained.
intent: >-
  Model the lifecycle of domain objects using state-transition diagrams and state tables. Use this when requirements involve objects (orders, tickets, chemicals, accounts) that move through defined states in response to events, and where invalid transitions must be prevented. State modeling exposes missing requirements by systematically asking "what happens in every state when every event occurs?" and is especially effective at uncovering exception handling gaps.
type: component
theme: re-artifacts
best_for:
  - "Modeling object lifecycles with defined state transitions"
  - "Discovering missing requirements for event-state combinations"
  - "Specifying valid and invalid state transitions"
scenarios:
  - "An order goes through multiple statuses and I need to specify all valid transitions and what triggers them"
  - "I need to find missing exception handling requirements for a chemical record lifecycle"
estimated_time: "30-60 min per object"
---


## Purpose
Model the lifecycle of domain objects using state-transition diagrams (STDs) and state tables. Use this when objects move through defined states in response to events, and where invalid transitions must be prevented. State modeling systematically exposes missing requirements.

This is not a process flow -- it models the *states of a single object* over its lifetime, not the steps a user takes.

## Key Concepts

### State-Transition Diagram Elements

| Element | Representation | Meaning |
|---------|---------------|---------|
| State | Rounded rectangle | A condition the object can be in |
| Transition | Arrow between states | Movement from one state to another |
| Event/Trigger | Label on arrow | What causes the transition |
| Guard | [condition] on arrow | Condition that must be true for the transition |
| Action | /action on arrow | What happens during the transition |
| Initial State | Filled circle | Where the object starts |
| Final State | Bullseye circle | Where the object terminates |

### State Table (Complement to STD)
A state table is a matrix that systematically covers every state-event combination:

| State \ Event | Event A | Event B | Event C |
|--------------|---------|---------|---------|
| State 1 | -> State 2 / action | -- (impossible) | -> State 3 / action |
| State 2 | error | -> State 3 / action | -> State 1 / action |
| State 3 | -> State 1 / action | error | -- (no change) |

**Cell values:**
- `-> State X / action` -- Valid transition with action
- `-- (impossible)` -- This event cannot occur in this state (by design)
- `error` -- This event should not occur; system must handle as error
- `-- (no change)` -- Event occurs but object stays in current state

**The power of the state table:** Every empty cell is a potential missing requirement. Fill in every cell.

### When to Use State Modeling
State modeling is valuable when:
- An object has 3+ distinct states
- Transitions between states are governed by business rules
- Invalid transitions must be prevented (not just ignored)
- The lifecycle involves multiple actors triggering transitions
- Regulatory compliance requires tracking state history

### Anti-Patterns
- **Missing States** -- Not modeling terminal states (Deleted, Expired, Archived)
- **Missing Transitions** -- Only modeling the happy path; ignoring error and rollback transitions
- **Conflating State and Status** -- A "status" field in the UI is not the same as a state model. The model should capture all possible values, transitions, and rules.

## Application

### Step 1: Identify the Object

Pick a domain object whose lifecycle involves multiple states:
- Order, Ticket, Account, Chemical, Prescription, Request, Document, etc.

### Step 2: List All States

Enumerate every possible state the object can be in. Include:
- Initial state (how the object enters the system)
- Normal states (the expected lifecycle)
- Exception states (error, suspended, on-hold)
- Terminal states (completed, deleted, expired, archived)

### Step 3: List All Events

Enumerate every event that can affect the object's state:
- User actions (submit, approve, reject, cancel)
- System events (timer expires, threshold reached)
- External events (payment received, API response)

### Step 4: Build the State Table

Create the matrix with states as rows and events as columns. For each cell:
1. Can this event occur in this state?
2. If yes, what state does the object transition to?
3. What action is performed during the transition?
4. What guard conditions apply?

**Fill in EVERY cell.** Empty cells are bugs waiting to happen.

### Step 5: Draw the State-Transition Diagram

Convert the state table into a visual diagram:
- Draw states as rounded rectangles
- Draw transitions as arrows labeled: `event [guard] / action`
- Mark initial and terminal states
- Verify the diagram matches the table

### Step 6: Derive Requirements

For each transition:
```
When [event] occurs and [object] is in [state],
the system shall [action] and set [object] state to [new state].
```

For each error cell:
```
If [event] occurs while [object] is in [state],
the system shall reject the action and display "[error message]."
```

### Step 7: Validate

- [ ] Every state has at least one incoming and one outgoing transition (except initial and terminal)
- [ ] Every event is handled in every state (no empty cells in state table)
- [ ] Terminal states have no outgoing transitions
- [ ] All guard conditions are defined precisely
- [ ] State history tracking requirements are specified (if needed for audit)

---

## Examples

See `examples/sample.md` for complete state models.

Mini example:

```markdown
## Chemical Record States

States: Active, Expiring Soon, Expired, Disposed

| State \ Event | 30-day alert triggered | Expiration date passed | Technician disposes | Technician renews |
|--------------|----------------------|----------------------|--------------------|--------------------|
| Active | -> Expiring Soon / send alert | -> Expired / block usage | -> Disposed / log disposal | error (not near expiry) |
| Expiring Soon | -- (already alerted) | -> Expired / block usage | -> Disposed / log disposal | -> Active / update date |
| Expired | -- (past expiry) | -- (already expired) | -> Disposed / log disposal | error (must dispose first) |
| Disposed | error | error | error (already disposed) | error |
```

## Common Pitfalls

### Pitfall 1: Empty Cells in State Table
**Symptom:** Several state-event combinations are left blank during analysis.

**Consequence:** When these combinations occur in production, the system behaves unpredictably.

**Fix:** Fill in every cell. If the combination should not occur, mark it "error" and specify the error handling.

---

### Pitfall 2: No Terminal States
**Symptom:** State model shows active states but never defines how the object's lifecycle ends.

**Consequence:** Objects accumulate in the system forever with no cleanup or archival.

**Fix:** Add terminal states (Deleted, Archived, Expired, Completed) and define what triggers them and what cleanup occurs.

---

### Pitfall 3: Modeling Process Flow Instead of Object State
**Symptom:** The diagram shows user steps (login, search, select, submit) instead of object states.

**Consequence:** This is an activity diagram, not a state model. It does not capture object lifecycle requirements.

**Fix:** Focus on what the *object* becomes, not what the *user* does. "Order: Pending -> Approved -> Shipped" (object states), not "Submit -> Review -> Ship" (user actions).

## References

### Related Skills
- `skills/use-case/SKILL.md` -- Use cases reference state transitions in alternative and exception flows
- `skills/srs-document/SKILL.md` -- State models appear in SRS Appendix B (Analysis Models)
- `skills/data-dictionary/SKILL.md` -- State enumerations are defined in the data dictionary
- `skills/business-rule/SKILL.md` -- Business rules often govern state transitions

### External Frameworks
- David Harel, "Statecharts" (1987) -- Hierarchical state machines
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 12: A Picture Is Worth 1024 Words

---

**Skill type:** Component
**Dependencies:** References `skills/data-dictionary/SKILL.md`, `skills/business-rule/SKILL.md`
**Used by:** `skills/requirements-analysis-process/SKILL.md`, `skills/srs-document/SKILL.md`
