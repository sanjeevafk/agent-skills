---
name: change-control-advisor
description: Evaluate change requests, perform impact analysis, and manage the change control process. Use when requirements changes are proposed and you need a structured approach to assess, approve, and track them.
intent: >-
  Guide requirements engineers through the change control process -- from initial change request through impact analysis, approval decision, and implementation tracking. Covers the Change Control Board (CCB) model, change request attributes, impact analysis techniques using traceability, and scope creep detection. Use this when requirements are baselined and stakeholders propose changes that need structured evaluation to prevent uncontrolled scope growth while still allowing necessary evolution.
type: interactive
theme: re-process
best_for:
  - "Evaluating a proposed requirements change for impact and feasibility"
  - "Setting up a change control process for a project"
  - "Detecting and managing scope creep"
scenarios:
  - "A stakeholder wants to add a new feature mid-development. How do I evaluate the impact?"
  - "We need a change control process. Help me set one up."
  - "Requirements keep changing and the project is slipping. How do I get control?"
estimated_time: "15-30 min per change request evaluation"
---


## Purpose
Guide requirements engineers through the change control process -- evaluating change requests, performing impact analysis, and managing approval decisions. Use this when requirements are baselined and changes need structured evaluation.

This is not about preventing all changes. It is about making changes *visible, evaluated, and deliberate* instead of invisible, unevaluated, and accidental.

## Key Concepts

### Change Control Fundamentals

**Baseline:** A reviewed, agreed-upon set of requirements that serves as the basis for development. Changes to the baseline are controlled.

**Scope Creep:** Uncontrolled growth in project scope through incremental, unevaluated additions. Each individual change seems small; the cumulative effect derails the project.

**Change Control Board (CCB):** The group authorized to approve or reject changes to the baseline. Composition varies by project:
- Small projects: Product owner + lead developer + BA
- Large projects: Sponsor, BA, architect, project manager, test lead

### Change Request Attributes

Every change request should capture:

| Attribute | Description |
|-----------|-------------|
| CR ID | Unique identifier |
| Title | Brief description of the change |
| Requester | Who is proposing the change |
| Date Submitted | When the request was made |
| Requirements Affected | Which requirement IDs are impacted |
| Reason/Justification | Why this change is needed |
| Business Value | What value the change delivers |
| Impact Assessment | Schedule, cost, quality, and scope impact |
| Priority | How urgent is this change |
| Status | Submitted / Under Review / Approved / Rejected / Implemented / Verified |
| Decision | Approve / Reject / Defer / Need More Info |
| Decision Date | When the CCB decided |
| Decision Rationale | Why (especially for rejections) |

### Requirement Statuses Through Change Control
A requirement goes through these statuses:
- **Proposed** -- Identified but not yet analyzed
- **In Progress** -- Being elaborated/written
- **Drafted** -- Written but not reviewed
- **Approved** -- Reviewed and accepted into baseline
- **Implemented** -- Coded and unit tested
- **Verified** -- Passed acceptance testing
- **Deferred** -- Approved in concept but pushed to a future release
- **Deleted** -- Removed from the baseline (with documented rationale)
- **Rejected** -- Evaluated and declined

### Anti-Patterns
- **No Process** -- Changes flow directly from stakeholders to developers with no evaluation
- **Too Much Process** -- Every minor clarification requires a formal change request (slows everything down)
- **All Approved** -- CCB approves every request because saying "no" is uncomfortable
- **Blame Game** -- Change control used punitively ("you should have thought of that earlier")

## Application

### Interactive Change Evaluation Process

**Question 1: What type of change is this?**

1. **Scope change** -- Adding new requirements not in the original baseline
2. **Modification** -- Changing existing requirement behavior
3. **Deletion** -- Removing a baselined requirement
4. **Clarification** -- Adding detail to an ambiguous requirement (no behavior change)
5. **Defect correction** -- Fixing an error in the requirements document

---

**Question 2: How big is the impact?**

1. **Isolated** -- Affects only 1-2 requirements, no ripple effects
2. **Moderate** -- Affects 3-10 requirements, some downstream changes needed
3. **Significant** -- Affects 10+ requirements or architectural changes needed
4. **Unknown** -- Impact needs analysis before it can be assessed

---

**Question 3: How urgent is this change?**

1. **Critical** -- Blocking current development or causing a defect
2. **High** -- Needed for the current release to meet its objectives
3. **Medium** -- Valuable but could wait for the next release
4. **Low** -- Nice to have, no time pressure

---

### Impact Analysis Process

For each change request, perform this analysis:

**Step 1: Trace Affected Requirements**
Use `skills/requirements-traceability/SKILL.md`:
- Which requirements are directly changed?
- Which requirements depend on the changed requirements?
- Which test cases need updating?
- Which design/code components are affected?

**Step 2: Estimate Schedule Impact**
- How many person-hours of development does this change add?
- Does it affect the critical path?
- Can it be done in parallel with existing work?

**Step 3: Estimate Cost Impact**
- Additional development cost
- Additional testing cost
- Documentation updates needed
- Training impact

**Step 4: Assess Quality Impact**
- Does this change introduce new risk?
- Does it affect quality attributes (performance, security)?
- Is regression testing needed?

**Step 5: Assess Scope Impact**
- Does this change grow the scope or trade for something else?
- If adding scope, what can be deferred to compensate?
- Is this the beginning of a scope creep pattern?

**Step 6: Prepare Recommendation**
Present the CCB with:
- Change summary
- Impact analysis results
- Options: Approve / Approve with trade-off / Defer to next release / Reject
- Recommendation with rationale

---

### Scope Creep Detection

Track these warning signs:
- Change request volume increasing over time
- Changes that do not trace to business objectives
- "Small" changes that are really feature additions
- Stakeholders bypassing the change process
- Schedule slipping despite no major changes

**Response:** If scope creep is detected:
1. Present cumulative change data to the CCB
2. Show the delta between original baseline and current scope
3. Recommend a scope reset: re-prioritize all requirements including changes
4. Consider establishing stricter change thresholds for the remainder of the project

---

## Examples

See `examples/sample.md` for a change request evaluation example.

## Common Pitfalls

### Pitfall 1: No Baseline = No Control
**Symptom:** Requirements are never formally baselined, so there is nothing to control changes against.

**Consequence:** Every change is invisible. Nobody knows when scope grew or by how much.

**Fix:** Establish a baseline after requirements review. It does not have to be perfect -- it has to be agreed upon.

---

### Pitfall 2: Process Too Heavy for Clarifications
**Symptom:** A one-word clarification to a requirement requires a formal change request, CCB meeting, and three approvals.

**Consequence:** People bypass the process because it is too slow. Result: no process at all.

**Fix:** Define thresholds: clarifications (no behavior change) can be approved by the BA alone. Scope additions require CCB review. Scale the process to the change.

---

### Pitfall 3: Approved Without Impact Analysis
**Symptom:** Change requests are approved based on business justification alone, without analyzing schedule, cost, or quality impact.

**Consequence:** The project accumulates commitments it cannot deliver. Schedule slips and quality drops.

**Fix:** No change request should be approved without impact analysis. Even a rough estimate ("2-3 days of additional work, affects 4 requirements") is better than none.

## References

### Related Skills
- `skills/requirements-traceability/SKILL.md` -- Impact analysis depends on traceability
- `skills/requirements-management-process/SKILL.md` -- Change control is part of requirements management
- `skills/vision-and-scope/SKILL.md` -- Scope definition that changes are measured against

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 28: Changes Happen
- CMMI -- Requirements Management process area
- PMBOK -- Integrated Change Control process

---

**Skill type:** Interactive
**Dependencies:** References `skills/requirements-traceability/SKILL.md`
**Used by:** `skills/requirements-management-process/SKILL.md`
