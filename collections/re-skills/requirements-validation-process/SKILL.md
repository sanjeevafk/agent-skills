---
name: requirements-validation-process
description: Validate requirements through structured reviews, inspections, prototyping, and conceptual testing. Use when requirements need formal verification before being baselined and released to development.
intent: >-
  Guide requirements engineers through the complete validation process that verifies requirements are correct, complete, feasible, and unambiguous before they are baselined. Orchestrates formal inspections, prototype-based validation, conceptual testing (testing requirements with test scenarios before code exists), and acceptance criteria verification. Use this as the quality gate between "requirements written" and "requirements baselined" to catch defects when they cost pennies to fix instead of dollars.
type: workflow
theme: re-process
best_for:
  - "Conducting a thorough requirements review before baseline"
  - "Combining multiple validation techniques into a complete process"
  - "Finding defects in requirements before development begins"
scenarios:
  - "The SRS is drafted and I need to validate it before the team starts building"
  - "We keep finding requirements defects during testing. How do I catch them earlier?"
estimated_time: "4-8 hours for full validation; varies by SRS size"
---


## Purpose
Validate requirements through structured reviews, inspections, prototyping, and conceptual testing before they are baselined. This is the quality gate between "requirements written" and "development starts."

The cost of fixing a requirements defect multiplies 10-100x as it progresses from requirements to design to code to testing to production. Validation catches defects at the cheapest point.

## Key Concepts

### The V-Model
Requirements validation sits at the left side of the V-model:

```
Business Requirements  <----  Acceptance Testing
       |                              ^
User Requirements     <----  System Testing
       |                              ^
Functional Requirements <---- Integration Testing
       |                              ^
     Design             <----  Unit Testing
       |                              ^
       +-----> Implementation --------+
```

Each level of requirements maps to a corresponding level of testing. Validation ensures each level is correct before the next level begins.

### Validation vs. Verification
- **Validation:** "Are we building the right thing?" (requirements match stakeholder needs)
- **Verification:** "Did we build it right?" (code matches requirements)

This skill focuses on validation -- confirming requirements before building.

### Four Validation Techniques

| Technique | What It Catches | When to Use |
|-----------|----------------|-------------|
| **Formal Inspection** | Ambiguity, incompleteness, inconsistency | Critical or regulated systems |
| **Prototyping** | Usability issues, misunderstood workflows | UI-intensive features |
| **Conceptual Testing** | Missing scenarios, untestable requirements | All requirements |
| **Acceptance Criteria Review** | Vague success criteria, missing edge cases | Every requirement |

## Application

### Phase 1: Pre-Validation Preparation (1-2 hours)

**1.1 Readiness Check**
Before validating requirements, verify:
- [ ] All TBDs are resolved (or flagged as known unknowns)
- [ ] Requirements are written using "shall" statements or user story format
- [ ] Each requirement has a unique ID
- [ ] Business rules are documented separately (not embedded in requirements)
- [ ] Data dictionary is at least partially complete for referenced data elements
- [ ] Traceability matrix links requirements to business objectives

**1.2 Select Validation Approach**
Use `skills/requirements-review-advisor/SKILL.md` to choose the review formality level.

**1.3 Prepare Materials**
- Distribute requirements to reviewers (3+ business days before session)
- Provide the defect checklist
- Provide context documents (vision and scope, stakeholder analysis)
- Assign reviewer roles (moderator, reader, inspectors)

---

### Phase 2: Formal Review / Inspection (2-4 hours)

Run the review process selected in Phase 1:

**2.1 Individual Preparation** (2-3 hours per reviewer, before the meeting)
Each reviewer independently:
- Reads the requirements using the defect checklist
- Logs potential defects with category, severity, and location
- Notes questions and ambiguities

**2.2 Review Meeting** (1-3 hours, depending on volume)
- Reader reads each requirement aloud
- Inspectors raise defects found during preparation
- Group discusses new defects discovered through interaction
- Moderator records all defects (do not resolve during the meeting -- just identify)
- Classify each defect: Critical / Major / Minor

**2.3 Defect Classification**
For each defect, record:
- Requirement ID
- Defect type (ambiguity, incompleteness, inconsistency, infeasibility, etc.)
- Severity (Critical / Major / Minor)
- Description
- Suggested resolution (optional)

---

### Phase 3: Prototype Validation (1-3 hours, if applicable)

For UI-intensive or workflow-heavy features:

**3.1 Build Prototype**
- Paper prototypes for early-stage validation
- Low-fidelity wireframes for workflow validation
- Interactive prototypes for detailed UI validation

**3.2 Conduct User Walkthrough**
1. Give the user a task: "Add a new chemical to the inventory."
2. Observe them interact with the prototype
3. Note: confusion points, wrong assumptions, missing features, unexpected workflows
4. Ask: "Is this what you expected?" at each screen

**3.3 Capture Findings**
- Prototype findings map to requirement modifications
- UI expectations become usability requirements
- Workflow confusion becomes requirement clarification

---

### Phase 4: Conceptual Testing (1-2 hours)

Test requirements with scenarios *before writing code:*

**4.1 Create Test Scenarios**
For each major requirement or use case, write 3-5 test scenarios:
- Happy path scenario
- Error scenario (invalid input, system unavailable)
- Edge case scenario (boundary values, unusual combinations)
- Performance scenario (under load)

**4.2 Walk Through Each Scenario**
Ask: "Based on these requirements, what would the system do in this scenario?"
- If the answer is clear -> requirement is testable and unambiguous
- If the answer is unclear -> requirement has an ambiguity or gap
- If the answer is "I don't know" -> requirement is incomplete

**4.3 Verify Acceptance Criteria**
Use `skills/acceptance-criteria/SKILL.md`:
- Does every requirement have acceptance criteria?
- Can each criterion be verified with a specific test?
- Are boundary conditions covered?
- Are negative conditions covered?

---

### Phase 5: Rework and Follow-Up (1-2 hours)

**5.1 Address All Defects**
For each defect from Phases 2-4:
1. Author revises the requirement
2. Moderator verifies the fix
3. If >30% of requirements had critical defects, schedule a re-inspection

**5.2 Update Traceability**
- Verify all revised requirements still trace to business objectives
- Update test case mappings if acceptance criteria changed

**5.3 Baseline Decision**
After all defects are resolved:
- [ ] All critical defects resolved
- [ ] All major defects resolved or accepted with documented rationale
- [ ] Minor defects resolved or deferred with tracking
- [ ] Traceability matrix updated
- [ ] Stakeholders sign off on the requirements baseline

---

## Examples

See `examples/sample.md` for a validation process example.

## Common Pitfalls

### Pitfall 1: Reviewing Without Preparation
**Symptom:** Reviewers see the requirements for the first time in the meeting.

**Consequence:** The meeting is spent reading, not reviewing. Defect detection drops by 50%.

**Fix:** Require individual preparation. Most defects should be found *before* the meeting, not during it.

---

### Pitfall 2: No Conceptual Testing
**Symptom:** Requirements are reviewed for clarity but never tested with scenarios.

**Consequence:** Requirements look correct in isolation but fail when tested against real-world scenarios.

**Fix:** For each major feature, write 3-5 test scenarios and walk through the requirements asking "what would the system do?"

---

### Pitfall 3: Fixing Defects in the Meeting
**Symptom:** The review meeting turns into a design session where defects are debated and fixed on the spot.

**Consequence:** Meeting runs overtime. Not all requirements are reviewed. Fixes are hasty.

**Fix:** In the meeting, only identify and log defects. Resolution happens offline by the author. Moderator verifies fixes afterward.

---

### Pitfall 4: No Baseline After Review
**Symptom:** Requirements are reviewed but never formally baselined. Changes continue without control.

**Consequence:** The review effort is wasted because requirements keep changing without evaluation.

**Fix:** After validation, formally baseline the requirements. All subsequent changes go through `skills/change-control-advisor/SKILL.md`.

## References

### Related Skills (Orchestrated by This Workflow)
- `skills/requirements-review-advisor/SKILL.md` -- Select review approach (Phase 1)
- `skills/acceptance-criteria/SKILL.md` -- Validate acceptance criteria (Phase 4)
- `skills/requirements-traceability/SKILL.md` -- Update traceability (Phase 5)
- `skills/change-control-advisor/SKILL.md` -- Post-baseline change management
- `skills/requirements-management-process/SKILL.md` -- Baselining process

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 17: Validating the Requirements
- Michael Fagan, "Design and Code Inspections" (1976) -- Inspection process
- Karl Wiegers, *Peer Reviews in Software* (2002) -- Review techniques

---

**Skill type:** Workflow
**Dependencies:** Follows `skills/requirements-analysis-process/SKILL.md`
**Outputs:** Baselined requirements for `skills/requirements-management-process/SKILL.md`
