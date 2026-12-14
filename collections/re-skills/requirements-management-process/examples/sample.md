# Requirements Management Process Example

## Example: ChemTrack Requirements Management Setup

```markdown
# Requirements Management Plan: ChemTrack

**Date:** 2025-04-01
**RM Lead:** Sarah Chen, BA
**Tool:** Google Sheets (small project, 37 requirements)

---

## Attribute Schema

| Attribute | Type | Required | Example |
|-----------|------|----------|---------|
| ID | Text | Yes | CT.ALERT.EXPIRY.1 |
| Version | Number | Yes | 1.2 |
| Title | Text | Yes | Send 30-day expiration alert |
| Statement | Text | Yes | The system shall send... |
| Status | Enum | Yes | Approved |
| Priority | Enum | Yes | High |
| Source | Text | Yes | Maria Santos, Lab Technician |
| Business Objective | Text | Yes | BO-2 |
| Release | Text | Yes | Release 1.0 |
| Business Rules | Text | No | BR-011 |
| Date Created | Date | Yes | 2025-03-25 |
| Date Modified | Date | Yes | 2025-04-14 |

## Labeling Convention
Pattern: CT.[FEATURE].[FUNCTION].[Number]
- CT = ChemTrack (product)
- FEATURE = Major feature area (CATALOG, ALERT, REPORT, DISP, etc.)
- FUNCTION = Function within feature (SEARCH, ADD, EXPIRY, GEN, etc.)
- Number = Sequence within function

Rule: IDs are never reused. Deleted requirements keep their ID with
status "Deleted."

## Status Workflow

| From | To | Who | Trigger |
|------|-----|-----|---------|
| Proposed | In Progress | BA | BA begins elaboration |
| In Progress | Drafted | BA | Requirement written |
| Drafted | Approved | CCB (Sponsor + BA + Dev Lead) | Passes inspection |
| Approved | Implemented | Developer | Code committed + unit tested |
| Implemented | Verified | QA Lead | Acceptance tests pass |
| Approved | Deferred | CCB | Moved to future release |
| Any | Deleted | CCB | Requirement removed with rationale |
| Any | Rejected | CCB | Change request rejected |

## Change Control Thresholds

| Change Type | Approval Required | Process |
|-------------|------------------|---------|
| Clarification (no behavior change) | BA only | Update directly, increment minor version |
| Modification (behavior change) | CCB review | Change request + impact analysis |
| Scope addition (new requirement) | CCB + impact analysis | Full change request process |
| Emergency fix (blocking development) | BA + Dev Lead | Fast-track, CCB ratification within 48 hours |

---

## Sprint 4 Status Report

### Requirements Burndown

| Status | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|--------|----------|----------|----------|----------|
| Proposed | 35 | 10 | 2 | 0 |
| Drafted | 2 | 15 | 5 | 1 |
| Approved | 0 | 10 | 18 | 5 |
| Implemented | 0 | 0 | 10 | 18 |
| Verified | 0 | 0 | 0 | 12 |
| Deferred | 0 | 0 | 0 | 1 |
| **Total** | **37** | **35+2** | **35+2** | **37** |

### Progress Metrics
- Requirements fully verified: 12/37 (32.4%)
- Requirements in development: 18/37 (48.6%)
- On track for Release 1.0 deadline (Sprint 8): Yes
  (need to verify ~4 requirements per sprint for remaining 4 sprints)

### Issues
1. Testing velocity: 18 implemented but only 12 verified. QA is 6
   requirements behind. Risk of bottleneck in final sprints.
   **Action:** Pull QA contractor for Sprint 5 to catch up.

2. Change request CR-006 (new CSV export feature) under review. If
   approved, adds 2 requirements to Release 1. May affect Sprint 7
   schedule.
   **Action:** CCB decision by end of Sprint 4.

### Changes This Sprint
| CR | Title | Decision | Impact |
|----|-------|----------|--------|
| CR-005 | Alert timing 30->45 days | Approved | 0.5 person-days, no schedule impact |
| CR-006 | CSV export for reports | Under review | Estimated 3 person-days if approved |

---

## Baseline History

| Version | Date | Changes | Approved By |
|---------|------|---------|-------------|
| 1.0 | 2025-04-14 | Initial baseline (35 requirements) | Sponsor, BA, Dev Lead, EHS |
| 1.1 | 2025-04-18 | +2 requirements from prototype validation, 3 modified from inspection | CCB |
| 1.2 | 2025-05-16 | CR-005 alert timing change | CCB |
```

**Why this works:**
- Simple tool (spreadsheet) with a clear process beats a fancy tool with no process
- Attribute schema is right-sized (12 attributes, not 30)
- Status workflow has clear transitions and role assignments
- Change control thresholds prevent over-governance of minor changes
- Burndown chart shows real progress and surfaces the testing bottleneck
- Baseline history provides an audit trail
