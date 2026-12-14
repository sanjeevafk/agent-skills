---
name: requirements-management-process
description: Establish and maintain requirements baselines, version control, attribute tracking, and status monitoring throughout the project lifecycle. Use when setting up the ongoing management infrastructure for a requirements set.
intent: >-
  Guide requirements engineers through establishing and maintaining the requirements management infrastructure -- baselining, version control, requirement attributes, status tracking, and requirements burndown. This is the ongoing operational process that keeps requirements organized, tracked, and controlled after they are initially developed. Use this when requirements are developed ad-hoc with no version control, no status tracking, and no way to answer "how many requirements are done?"
type: workflow
theme: re-process
best_for:
  - "Setting up requirements management infrastructure for a project"
  - "Tracking requirements status and progress through development"
  - "Maintaining requirement attributes, versions, and baselines"
scenarios:
  - "I need to set up a requirements management process for a new project"
  - "We have 200 requirements and no way to track which are implemented and verified"
estimated_time: "2-4 hours for initial setup; ongoing maintenance"
---


## Purpose
Establish and maintain requirements management infrastructure -- baselining, version control, attribute tracking, and status monitoring. This is the operational backbone that keeps requirements organized throughout the project lifecycle.

This is not about developing requirements. It is about managing them after they are developed -- tracking their status, controlling changes, measuring progress, and maintaining the investment in requirements work.

## Key Concepts

### Requirements Management Activities

| Activity | What It Does | When |
|----------|-------------|------|
| **Baselining** | Freezes a reviewed set of requirements as the agreed starting point | After validation |
| **Version Control** | Tracks changes to individual requirements over time | Continuous |
| **Attribute Tracking** | Maintains metadata for each requirement (status, priority, source, etc.) | Continuous |
| **Status Monitoring** | Tracks requirements through their lifecycle statuses | Each sprint/milestone |
| **Change Control** | Evaluates and approves/rejects proposed changes | When changes arise |
| **Traceability** | Maintains links between requirements and other artifacts | Continuous |

### Requirement Attributes
Every requirement should carry these attributes:

| Attribute | Purpose | Example |
|-----------|---------|---------|
| **Unique ID** | Persistent identification | CT.ALERT.EXPIRY.1 |
| **Version** | Track revisions | 1.2 |
| **Status** | Current lifecycle state | Approved |
| **Priority** | Importance ranking | High |
| **Source** | Who requested it | Maria Santos, Lab Technician |
| **Rationale** | Why it exists | Prevent expired chemicals from causing safety incidents |
| **Business Objective** | Which BO it supports | BO-2 |
| **Complexity** | Estimated difficulty | Medium |
| **Stability** | How likely to change | Stable |
| **Release** | Target release | Release 1.0 |
| **Date Created** | When first documented | 2025-03-25 |
| **Date Modified** | Last revision date | 2025-04-14 |

### Requirement Status Lifecycle

```
Proposed -> In Progress -> Drafted -> Approved -> Implemented -> Verified
                                         |
                                         +-> Deferred
                                         |
                                         +-> Deleted
                                         |
                                         +-> Rejected
```

| Status | Meaning | Who Changes It |
|--------|---------|---------------|
| **Proposed** | Identified but not analyzed | BA or stakeholder |
| **In Progress** | Being elaborated/written | BA |
| **Drafted** | Written but not reviewed | BA |
| **Approved** | Reviewed, accepted into baseline | CCB or product owner |
| **Implemented** | Coded and unit tested | Developer |
| **Verified** | Passed acceptance testing | QA |
| **Deferred** | Approved but pushed to future release | CCB |
| **Deleted** | Removed from baseline with rationale | CCB |
| **Rejected** | Evaluated and declined | CCB |

### Requirements Burndown Chart
Track the number of requirements in each status over time:

```
Sprint 1:  [=====Proposed=====][Drafted][Approved]
Sprint 2:  [===Proposed===][==Drafted==][===Approved===]
Sprint 3:  [=P=][=D=][=====Approved=====][==Implemented==]
Sprint 4:  [P][D][===Approved===][=====Implemented=====][==Verified==]
Sprint 5:  [D][Approved][===Implemented===][========Verified========]
```

The chart shows whether requirements are being consumed at a sustainable pace and whether bottlenecks exist (e.g., many Implemented but few Verified = testing bottleneck).

### Anti-Patterns
- **No Baseline** -- Requirements are never formally agreed upon. Changes are invisible.
- **Status Not Updated** -- Requirements are implemented but still show "Approved" status. Nobody knows true progress.
- **ID Reuse** -- Deleted requirement IDs are reassigned to new requirements. Traceability breaks.
- **Attribute Overload** -- 30 attributes per requirement. Nobody maintains them. Start with 8-10 essential attributes.

## Application

### Phase 1: Infrastructure Setup (2-4 hours, one-time)

**1.1 Select a Requirements Management Tool**

Options by project size:

| Project Size | Tool | Notes |
|-------------|------|-------|
| Small (< 50 reqs) | Spreadsheet (Excel/Sheets) | Simple, accessible, limited |
| Medium (50-500 reqs) | Dedicated RM tool or issue tracker with custom fields | Jira, Azure DevOps, DOORS |
| Large (500+ reqs) | Full RM tool | IBM DOORS, Jama, Helix RM |

**1.2 Define the Attribute Schema**
Choose which attributes to track (start with the essentials, add later if needed):

**Essential (always track):**
- Unique ID, Status, Priority, Source, Version

**Recommended (add for medium+ projects):**
- Business Objective, Complexity, Release, Date Created, Date Modified

**Optional (add when needed):**
- Stability, Rationale, Assigned Developer, Test Case IDs

**1.3 Define the Labeling Convention**
Choose a requirement ID scheme:
- Sequence: FR-001, FR-002, FR-003 (simple projects)
- Hierarchical textual: PRODUCT.FEATURE.FUNCTION.N (large projects)
- Rule: IDs are never reused once assigned

**1.4 Define the Status Workflow**
Map statuses to transitions and roles:
- Who can change status from Proposed to In Progress? (BA)
- Who can change status from Drafted to Approved? (CCB)
- Who can change status from Implemented to Verified? (QA)

**1.5 Establish Change Control Thresholds**
Define what requires formal change control vs. BA authority:
- Clarifications (no behavior change): BA can update directly
- Modifications (behavior change): Requires change request + CCB review
- Scope additions: Requires change request + CCB + impact analysis

---

### Phase 2: Baselining (1-2 hours)

After requirements are validated (see `skills/requirements-validation-process/SKILL.md`):

1. **Assign version 1.0** to all approved requirements
2. **Record the baseline date** and participating stakeholders
3. **Lock the baseline** -- all changes from this point require change control
4. **Archive the baseline** -- keep a read-only copy of the baselined SRS

---

### Phase 3: Ongoing Management (continuous)

**3.1 Status Updates**
- At each sprint/iteration:
  - Update requirement statuses based on development progress
  - Track how many requirements are in each status
  - Update the burndown chart

**3.2 Change Control**
- Process change requests through `skills/change-control-advisor/SKILL.md`
- Update requirement versions when changes are approved
- Update traceability links

**3.3 Traceability Maintenance**
- As new requirements are added, trace them to business objectives
- As requirements are implemented, link to test cases
- Run traceability analysis monthly (orphan detection)

**3.4 Progress Reporting**
Create a weekly or per-sprint status report:
```
Requirements Status Report: Sprint 4
Total requirements: 37
- Proposed: 0
- Drafted: 1 (2.7%)
- Approved: 5 (13.5%)
- Implemented: 18 (48.6%)
- Verified: 12 (32.4%)
- Deferred: 1 (2.7%)

Change Requests This Sprint:
- CR-005: Approved (alert timing change)
- CR-006: Under review (new export feature)

Issues:
- Testing velocity needs to increase (18 implemented vs 12 verified)
```

**3.5 End-of-Project Review**
At project completion:
- Final status of all requirements
- Deferred requirements documented for future reference
- Lessons learned for requirements process improvement
- Metrics: total changes, defects found at each stage, cycle time

---

## Examples

See `examples/sample.md` for setup and reporting examples.

## Common Pitfalls

### Pitfall 1: Tool Before Process
**Symptom:** Organization buys an expensive RM tool before defining the process.

**Consequence:** The tool is configured ad-hoc, attributes are inconsistent, nobody uses it properly.

**Fix:** Define the process first (statuses, attributes, workflows, roles). Then configure the tool to support it. A spreadsheet with a good process beats a fancy tool with no process.

---

### Pitfall 2: Attributes Never Updated
**Symptom:** Requirements show "Drafted" status for months because nobody updates the status field.

**Consequence:** Nobody knows the true state of requirements. Burndown charts are meaningless.

**Fix:** Make status updates part of the sprint workflow. Developers update to "Implemented" when code is committed. QA updates to "Verified" when tests pass. Automate if possible.

---

### Pitfall 3: No Version History
**Symptom:** A requirement is modified but there is no record of what the previous version said.

**Consequence:** When a stakeholder asks "why was this changed?", nobody knows.

**Fix:** Version each requirement change. Record: old text, new text, reason for change, who approved, when.

## References

### Related Skills
- `skills/requirements-validation-process/SKILL.md` -- Validation precedes baselining
- `skills/change-control-advisor/SKILL.md` -- Change control is a key management activity
- `skills/requirements-traceability/SKILL.md` -- Traceability is maintained through management

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapters 27-28
- CMMI -- Requirements Management process area (REQM)
- IEEE 830 / ISO/IEC/IEEE 29148 -- Requirements documentation and management standards

---

**Skill type:** Workflow
**Dependencies:** Follows `skills/requirements-validation-process/SKILL.md`
**Orchestrates:** `skills/change-control-advisor/SKILL.md`, `skills/requirements-traceability/SKILL.md`
