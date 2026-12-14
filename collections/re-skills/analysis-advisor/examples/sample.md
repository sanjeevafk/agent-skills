# Analysis Advisor Example

## Example: ChemTrack Analysis Technique Selection

```markdown
## Analysis Technique Selection: ChemTrack Chemical Inventory System

**Date:** 2025-03-27
**Analyst:** Sarah Chen
**Project:** ChemTrack -- university chemical inventory and compliance system

---

### Selection Answers

**Q1: Primary requirement type focus?**
Answer: **Balanced** -- ChemTrack involves user interactions (lab techs
managing chemicals), data management (chemical records with complex
attributes), business logic (disposal authorization rules, GHS
classification), and event-driven behavior (chemical expiration
lifecycle, alert triggers).

**Q2: System complexity?**
Answer: **Medium-High** -- 4 user types (Lab Technician, Lab Manager,
EHS Officer, Department Admin), approximately 40 features planned,
regulatory requirements (EPA, OSHA), integration with university SSO
and procurement system.

**Q3: Team modeling experience?**
Answer: **Basic** -- Sarah has used flowcharts and simple ERDs. James
(dev lead) is familiar with UML class diagrams. Lisa (test lead) has
not used formal modeling techniques. No team member has created state
transition tables or formal decision tables before.

**Q4: Biggest concern?**
Answer: **Unhandled states** -- The chemical lifecycle is complex
(Active, Expiring Soon, Expired, Disposed, Transferred) and the EHS
officer emphasized that every state transition must be accounted for
to maintain regulatory compliance. A chemical "stuck" in an
unhandled state is a compliance violation.

---

### Recommendation

**Always-apply baseline:**
1. **Context Diagram** -- Define system boundary, identify 6 external
   entities, derive interface requirements. Effort: 1-2 hours.
2. **Data Dictionary** -- Define all data elements (chemical name, CAS,
   quantity, location, hazard class, etc.). Effort: 2-3 hours.

**Selected techniques (based on Q1-Q4):**

3. **User Stories** (instead of full use cases)
   - Rationale: Team experience is Basic (Q3). User stories are
     accessible to all team members. Full use cases would require
     training the team does not have time for.
   - Effort: 3-4 hours for initial set

4. **State Model for Chemical Record** (primary concern technique)
   - Rationale: Q4 identified unhandled states as biggest concern.
     States: Active, Expiring Soon, Expired, Disposed, Transferred.
     Every state-event cell must be explicitly filled.
   - Effort: 2-3 hours

5. **Decision Table for Disposal Authorization**
   - Rationale: 3 interacting conditions (hazardous?, > threshold?,
     expired?) = 8 rules to enumerate. Complex logic needing
     completeness verification.
   - Effort: 1-2 hours

**NOT recommended (with rationale):**
- Full Use Cases -- team too basic for fully dressed format
- BPMN Process Models -- team has not used formal process notation
- Dialog Maps -- UI is straightforward, not a primary concern
- Full ERD -- data dictionary provides sufficient data definition

---

### Expected Outcomes

| Technique | Expected Discoveries |
|-----------|---------------------|
| Context Diagram | Interface requirements for SSO, procurement, EPA portal |
| Data Dictionary | Precise definitions preventing ambiguity in all other artifacts |
| User Stories | Complete feature set with acceptance criteria for 4 user types |
| State Model | Missing transitions, unhandled events, regulatory state constraints |
| Decision Table | Complete disposal authorization rules (8 rules from 3 conditions) |

**Estimated total analysis effort:** 10-14 hours across 1-2 weeks

---

### Cross-Reference Plan

After creating all models, verify consistency:
- [ ] Every external entity in the context diagram has at least one
      user story
- [ ] Every state in the state model appears in at least one user
      story's acceptance criteria
- [ ] Every data element in the data dictionary is referenced by at
      least one user story or state model
- [ ] Every condition in the decision table maps to a defined data
      element
- [ ] Every action in the decision table maps to a state transition
      or user story
```

**Why this works:**
- Selection answers are specific to ChemTrack's context, not generic
- Rationale explains why each technique was selected AND why others were rejected
- Team experience (Basic) directly influenced the choice of user stories over full use cases
- Primary concern (unhandled states) drove the selection of state modeling as the key technique
- Expected outcomes are specific and measurable, not vague
- Cross-reference plan ensures models work together rather than in isolation
- Effort estimates help the team plan the analysis phase realistically
