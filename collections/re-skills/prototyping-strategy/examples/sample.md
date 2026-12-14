# Prototyping Strategy Example

## Example: ChemTrack Prototyping Strategy

```markdown
## Situation
ChemTrack has completed initial elicitation but lab technicians struggle to
articulate their search workflow needs. The "Smart Chemical Search" feature
has uncertain usability requirements.

## Answers to Selection Questions

**Q1: Purpose?** Clarify requirements -- technicians react better to concrete designs.
**Q2: Fidelity?** Low-fidelity clickable wireframes (team is distributed; paper impractical).
**Q3: Lifecycle?** Throwaway -- explore alternatives without constraining implementation.
**Q4: Evaluation?** Task-based with think-aloud protocol.

## Recommended Approach

**Type:** Horizontal throwaway prototype (low-fidelity wireframes)
**Tool:** Balsamiq (intentionally sketchy look signals "not final")
**Build estimate:** 2 days

### Scope (In)
- Dashboard (SCR-02) -- entry point
- Chemical Search (SCR-03) -- primary focus: name, CAS, hazard, location filters
- Search Results -- table layout, columns, sorting, pagination
- Chemical Detail (SCR-04) -- post-selection view

### Scope (Out)
- Login, Add/Edit/Dispose workflows, Alerts, Reports, backend logic

---

## Evaluation Plan

**Participants:** 5 lab technicians from 3 labs (varied experience levels)

### Tasks

Task 1: "Find all Sodium Hydroxide in your lab."
- Observe: Can user find the search field? Do they know what to type?

Task 2: "Find all flammable chemicals in Building 3 expiring within 30 days."
- Observe: Can user combine filters? Is filter UI discoverable?

Task 3: "Find the chemical with CAS number 67-64-1."
- Observe: Is CAS search discoverable? Same box or separate field expected?

Task 4: "Search for 'Xylitane' (not in inventory)."
- Observe: Is the empty-results message helpful?

### Success Criteria
- 4/5 participants complete Task 1 within 1 minute
- 3/5 complete Task 2 without facilitator help
- Zero participants confused about where to start searching

### Deliverables
- Usability findings report with severity ratings
- Updated requirements for Chemical Search (CT-FR-04 through CT-FR-08)
- List of resolved requirement ambiguities
- Wireframe revisions if a second cycle is warranted
```

**Why this works:**
- Scope is narrow and well-defined (4 screens, search feature only)
- Fidelity matches the question being asked (navigation and layout, not visual design)
- Lifecycle intent is explicitly throwaway with team agreement
- Tasks are specific and map to concrete learning objectives
- Success criteria are quantified and measurable
- Deliverables feed directly back into the requirements process
