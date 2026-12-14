# Requirements Status Tracking Dashboard Example

## Example: ChemTrack Lab Inventory System -- Sprint 6 Report

```markdown
# Requirements Status Dashboard: ChemTrack

**Report Date:** 2025-06-06
**Release:** Release 1
**Baseline Version:** Version 1.0 approved (BL-CT-001)
**Reporting Period:** Sprint 6 (Weeks 11-12)

## Status Distribution

| Status | Count | % | Visual |
|--------|-------|---|--------|
| Proposed | 1 | 2% | | |
| In Progress | 2 | 3% | || |
| Drafted | 0 | 0% | |
| Approved | 8 | 13% | |||||||| |
| Implemented | 22 | 37% | |||||||||||||||||||||| |
| Verified | 22 | 37% | |||||||||||||||||||||| |
| Deferred | 3 | 5% | ||| |
| Rejected | 2 | 3% | || |
| **Total** | **60** | **100%** | |

## Progress Metrics

| Metric | Value | Trend | Target | Status |
|--------|-------|-------|--------|--------|
| Specification completeness | 87% | Up (+5%) | 95% | At Risk |
| Implementation progress | 85% | Up (+15%) | 80% | On Track |
| Verification progress | 50% | Up (+12%) | 40% | On Track |
| Churn rate | 5% | Stable | < 10% | On Track |
| Blocked items | 0 | Down (-1) | 0 | On Track |

## Detailed Status by Category

### Functional Requirements (45 total)
| Status | Count | % |
|--------|-------|---|
| Proposed | 1 | 2% |
| In Progress | 1 | 2% |
| Approved | 5 | 11% |
| Implemented | 18 | 40% |
| Verified | 17 | 38% |
| Deferred | 2 | 4% |
| Rejected | 1 | 2% |

### Non-Functional Requirements (15 total)
| Status | Count | % |
|--------|-------|---|
| In Progress | 1 | 7% |
| Approved | 3 | 20% |
| Implemented | 4 | 27% |
| Verified | 5 | 33% |
| Deferred | 1 | 7% |
| Rejected | 1 | 7% |

## Bottleneck Analysis

| Bottleneck | Evidence | Recommended Action |
|-----------|----------|-------------------|
| Verification backlog | 22 implemented but not verified; QA capacity ~6/sprint | Add QA contractor for Sprints 7-8 |
| NFR testing | 3 NFRs awaiting test environment | Expedite environment setup by Sprint 7 |

## Stale Requirements (No change in 2+ sprints)

| Req ID | Current Status | Sprints Stale | Action Needed |
|--------|---------------|---------------|---------------|
| NFR-08 | Approved | 3 | Blocked on infrastructure decision; escalate to IT |
| FR-38 | Approved | 2 | Developer reassigned; resumes Sprint 7 |

## Sprint-Over-Sprint Trend

| Metric | Sprint 3 | Sprint 4 | Sprint 5 | Sprint 6 |
|--------|----------|----------|----------|----------|
| Verified | 5 | 10 | 16 | 22 |
| Implemented | 12 | 18 | 25 | 22 |
| Approved | 25 | 18 | 12 | 8 |

## Assessment
**Overall Status:** On Track
**Summary:** Implementation ahead of target (85% vs 80%). Verification is
the current bottleneck at 50% but ahead of the 40% Sprint 6 target.
**Key Actions:**
1. Add QA contractor for Sprints 7-8 (Owner: Mike Johnson, by 2025-06-10)
2. Escalate NFR-08 to IT Security (Owner: Sarah Chen, by 2025-06-09)
3. Resume FR-38 in Sprint 7 (Owner: David Kim)
```

**Why this works:**
- Status distribution gives immediate visual overview of all requirements
- Progress metrics include trend direction and comparison to targets
- Bottleneck analysis identifies specific constraints with actionable recommendations
- Stale requirements flagged individually with owners and actions
- Sprint trend shows progress trajectory over time
- Assessment is concise and action-oriented with named owners
