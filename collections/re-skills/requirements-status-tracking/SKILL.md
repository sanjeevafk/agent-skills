---
name: requirements-status-tracking
description: Track requirements through their lifecycle from Proposed to Verified, with status distributions and progress reporting. Use when you need visibility into how requirements are progressing and where bottlenecks exist.
intent: >-
  Guide requirements engineers through establishing and maintaining a requirements status tracking system with defined lifecycle states, transition rules, status distribution visualization, and progress reporting. Covers both traditional and agile status lifecycles. Use this when management asks "how far along are we with the requirements?" or when you need to identify bottlenecks, stale requirements, or coverage gaps in the development process.
type: component
theme: re-artifacts
best_for:
  - "Providing visibility into requirements progress across the lifecycle"
  - "Identifying bottlenecks where requirements are stalling"
  - "Generating progress reports for management and stakeholders"
scenarios:
  - "The project manager asks: how many requirements are implemented and verified?"
  - "I suspect some requirements are stuck in 'Drafted' status -- I need to find them"
  - "We need a dashboard showing requirements progress for the steering committee"
estimated_time: "20-30 min setup; 10 min per update cycle"
---


## Purpose
Guide requirements engineers through establishing a requirements status tracking system that provides visibility into the lifecycle state of every requirement. This enables data-driven answers to questions like: "How far along are we?" "Where are the bottlenecks?" and "Are we on track for the release?"

This is not a project management substitute. It is a requirements-centric view of progress that complements schedule tracking by showing which requirements have been specified, approved, implemented, and verified -- and which are stuck, deferred, or at risk.

## Key Concepts

### Traditional Status Lifecycle

The standard requirements status lifecycle has six primary states and three terminal states:

```
Proposed --> In Progress --> Drafted --> Approved --> Implemented --> Verified
                                |            |            |
                                v            v            v
                            Deferred     Rejected      Deleted
```

| Status | Definition | Entry Criteria |
|--------|-----------|----------------|
| **Proposed** | Requirement has been identified but not yet elaborated | Stakeholder submits or analyst identifies |
| **In Progress** | Requirement is being analyzed and written | Analyst begins elaboration |
| **Drafted** | Requirement has been written and is ready for review | Initial specification complete |
| **Approved** | Requirement has passed review and is baselined | Formal review passed; stakeholder sign-off obtained |
| **Implemented** | Requirement has been built into the system | Developer confirms implementation complete |
| **Verified** | Requirement has been tested and confirmed correct | Test cases pass; acceptance criteria met |
| **Deferred** | Requirement is valid but postponed to a future release | CCB decision to defer |
| **Deleted** | Requirement is removed from the project | CCB decision; superseded or no longer needed |
| **Rejected** | Requirement was reviewed and found invalid or out of scope | Review or CCB determination |

### Agile Status Variant

For agile teams using backlogs and sprints:

```
In Backlog --> Defined --> In Progress --> Completed --> Accepted
                              |                           |
                              v                           v
                           Blocked                     Blocked
```

| Status | Definition | Entry Criteria |
|--------|-----------|----------------|
| **In Backlog** | User story is in the product backlog, not yet refined | PO adds to backlog |
| **Defined** | Story is refined with acceptance criteria and estimated | Refinement session complete |
| **In Progress** | Story is being implemented in the current sprint | Sprint planning pulls story |
| **Completed** | Story meets the definition of done | Developer marks complete |
| **Accepted** | Product owner has accepted the story | PO demo and acceptance |
| **Blocked** | Story cannot proceed due to an impediment | Team identifies blocker |

### Status Transition Rules

Not all transitions are valid. Define which transitions are allowed:

| From | Allowed Transitions |
|------|-------------------|
| Proposed | In Progress, Deferred, Rejected |
| In Progress | Drafted, Deferred |
| Drafted | Approved, In Progress (rework), Rejected |
| Approved | Implemented, Deferred, Deleted |
| Implemented | Verified, Approved (failed verification) |
| Verified | (terminal state) |
| Deferred | Proposed (when reconsidered) |

Invalid transitions (e.g., Proposed directly to Verified) indicate a process breakdown.

### Status Distribution Visualization

A status distribution snapshot shows where all requirements currently sit:

```
Status Distribution (ChemTrack Release 1 -- Week 12)

Proposed:     |||                           3  (5%)
In Progress:  |||||                         5  (9%)
Drafted:      ||||||||                      8  (14%)
Approved:     ||||||||||||                 12  (21%)
Implemented:  |||||||||||||||              15  (26%)
Verified:     ||||||||||||                 12  (21%)
Deferred:     ||                            2  (4%)
Rejected:     |                             1  (2%)
-------------------------------------------
Total:                                     58
```

### Progress Reporting Metrics

| Metric | Formula | Purpose |
|--------|---------|---------|
| **Specification completeness** | (Approved + Implemented + Verified) / Total | How much is ready for development |
| **Implementation progress** | (Implemented + Verified) / Approved | How much has been built |
| **Verification progress** | Verified / Implemented | How much has been tested |
| **Churn rate** | Requirements changed / Total baselined | How unstable are requirements |
| **Blockage rate** | Blocked / In Progress | How many items are stuck |

### Why This Works
- **Data-driven visibility** -- Replaces "I think we are on track" with "73% of approved requirements are implemented"
- **Bottleneck detection** -- A buildup in Drafted status means the review process is a bottleneck
- **Early warning** -- A high churn rate signals scope instability before it hits the schedule
- **Stakeholder confidence** -- Regular status reports build trust that the project is under control

### Anti-Patterns
- **Status Theater** -- Updating statuses for reporting without verifying actual progress. "Implemented" means a developer said it is done, but no one checked.
- **Missing Terminal States** -- Not tracking Deferred, Deleted, or Rejected. These requirements disappear from view, making totals inconsistent.
- **No Transition Rules** -- Any status can change to any other. Requirements jump from Proposed to Verified, undermining the lifecycle.

## Application

Use `template.md` for the full dashboard structure.

### Step 1: Define Your Status Lifecycle

Choose the traditional or agile lifecycle (or a hybrid). For ChemTrack, using the traditional lifecycle:

1. Document the status definitions (see table above)
2. Document the allowed transitions
3. Define entry criteria for each status
4. Get team agreement on the definitions

### Step 2: Initialize the Status Register

For each baselined requirement, set the initial status:
- Requirements that have been reviewed and approved start at "Approved"
- Requirements still in elaboration start at "In Progress" or "Drafted"
- New requirements from change requests start at "Proposed"

```
Initial Status Register (ChemTrack, Baseline v1.0):
- 42 functional requirements: 42 Approved
- 15 non-functional requirements: 15 Approved
- 3 change requests pending: 3 Proposed
```

### Step 3: Establish Update Cadence

Define when and how statuses are updated:
- **Daily standups** -- Developers report implementation completions
- **Sprint reviews** -- Verified status confirmed by QA and PO
- **Weekly** -- BA updates Proposed/In Progress/Drafted statuses
- **CCB meetings** -- Deferred/Rejected/Deleted status changes

### Step 4: Generate Status Distribution

At each reporting interval, generate a snapshot:

```
ChemTrack Release 1 -- Sprint 6 Status Report

Functional Requirements (42 total):
  Approved:     8  (19%)  -- Ready for development
  Implemented: 22  (52%)  -- Built, awaiting test
  Verified:    10  (24%)  -- Tested and accepted
  Deferred:     2  (5%)   -- Moved to Release 2

Non-Functional Requirements (15 total):
  Approved:     5  (33%)
  Implemented:  6  (40%)
  Verified:     4  (27%)

Change Requests (3 total):
  Proposed:     1  (33%)  -- Awaiting CCB review
  Approved:     1  (33%)  -- Ready for development
  Implemented:  1  (33%)  -- Built, awaiting test
```

### Step 5: Calculate Progress Metrics

```
Specification completeness: (42 + 15) / (42 + 15 + 3) = 95%
Implementation progress:    (22 + 10) / 42 = 76% (functional)
Verification progress:      10 / 32 = 31% (functional, of implemented)
Churn rate:                 3 / 57 = 5.3% (3 CRs against 57 baselined)
```

### Step 6: Identify and Report Bottlenecks

Look for abnormal distributions:
- **Pile-up in Drafted** -- Review process is a bottleneck. Add reviewers or increase review frequency.
- **Pile-up in Implemented** -- Testing is a bottleneck. More QA resources needed.
- **High Proposed count late in the project** -- Scope is still being discovered. Risk flag.
- **Requirements stuck in one status for multiple sprints** -- Investigate individually.

### Step 7: Report to Stakeholders

Produce a concise status report at each milestone:
- Status distribution chart
- Key metrics (specification completeness, implementation progress, verification progress)
- Bottleneck analysis with recommended actions
- Trend comparison (this sprint vs. last sprint)

---

## Examples

See `examples/sample.md` for a complete status tracking dashboard.

Mini example excerpt:

```markdown
## ChemTrack Release 1 -- Week 12 Summary

| Metric | Value | Trend |
|--------|-------|-------|
| Specification completeness | 95% | Stable |
| Implementation progress | 76% | +12% from last report |
| Verification progress | 31% | +8% from last report |
| Churn rate | 5.3% | Stable |
| Blocked items | 0 | -- |

**Assessment:** On track. Verification is the current bottleneck --
QA resource added starting Sprint 7. Expect 60%+ verification by
Sprint 8.
```

## Common Pitfalls

### Pitfall 1: Status Without Entry Criteria
**Symptom:** Anyone can change a requirement's status to anything at any time.

**Consequence:** "Implemented" does not mean the same thing to everyone. Some mark it implemented when coding starts; others when testing passes.

**Fix:** Define entry criteria for each status transition. "Implemented" means code committed, unit tests passing, and code review approved. Document and enforce.

---

### Pitfall 2: Not Tracking Terminal States
**Symptom:** Deferred and deleted requirements disappear from the tracking system.

**Consequence:** Total requirement counts change inexplicably. Stakeholders wonder what happened to features they remember discussing.

**Fix:** Keep deferred, deleted, and rejected requirements in the register with their terminal status. They should be visible in reports, even if filtered from active views.

---

### Pitfall 3: Stale Status Data
**Symptom:** Status updates happen monthly or only before management reviews.

**Consequence:** The status report is always 2-4 weeks behind reality. Bottlenecks are detected too late to address.

**Fix:** Update statuses as transitions happen, not in batch. Integrate status tracking into daily standups and sprint ceremonies.

---

### Pitfall 4: Metrics Without Context
**Symptom:** Reports show "76% implemented" without explaining what that means for the schedule.

**Consequence:** Stakeholders cannot interpret whether 76% at this point in the project is good, bad, or on plan.

**Fix:** Always pair metrics with context: planned vs. actual, trend direction, and a brief assessment ("on track," "at risk," "behind").

---

### Pitfall 5: Over-Tracking
**Symptom:** Requirements pass through 12 status states with elaborate workflows and approval gates.

**Consequence:** Status tracking becomes overhead. Team members spend more time updating statuses than doing work.

**Fix:** Use the minimum number of states that provide useful visibility. Six to eight states are sufficient for most projects.

## References

### Related Skills
- `skills/requirements-baselining/SKILL.md` -- Status tracking begins from a baselined set of requirements
- `skills/change-impact-analysis/SKILL.md` -- Change requests create new requirements that enter tracking as Proposed
- `skills/requirements-traceability/SKILL.md` -- Traceability links help verify that Implemented/Verified statuses are accurate
- `skills/moscow-prioritization/SKILL.md` -- MoSCoW categories can be overlaid on status tracking for priority-filtered views
- `skills/value-cost-risk-analysis/SKILL.md` -- Priority scores help focus attention on high-value requirements that are behind schedule

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 27: Requirements Management Principles and Practices
- IEEE 830-1998, *Recommended Practice for Software Requirements Specifications*
- PMI, *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*, Sixth Edition -- Scope Monitoring and Controlling

---

**Skill type:** Component
**Dependencies:** References `skills/requirements-baselining/SKILL.md`
**Used by:** `skills/moscow-prioritization/SKILL.md`, `skills/change-impact-analysis/SKILL.md`
