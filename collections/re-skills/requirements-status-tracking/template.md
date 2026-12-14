# Requirements Status Tracking Dashboard Template

Use this template to maintain a requirements status tracking dashboard with distributions and metrics.

## Template

```markdown
# Requirements Status Dashboard: [Project Name]

**Report Date:** [YYYY-MM-DD]
**Release:** [Release identifier]
**Baseline Version:** [Version X.Y]
**Reporting Period:** [Sprint X / Week X]

## Status Distribution

| Status | Count | % |
|--------|-------|---|
| Proposed | [N] | [%] |
| In Progress | [N] | [%] |
| Drafted | [N] | [%] |
| Approved | [N] | [%] |
| Implemented | [N] | [%] |
| Verified | [N] | [%] |
| Deferred | [N] | [%] |
| Deleted | [N] | [%] |
| Rejected | [N] | [%] |
| **Total** | **[N]** | **100%** |

## Progress Metrics

| Metric | Value | Trend | Target |
|--------|-------|-------|--------|
| Specification completeness | [%] | [Up/Down/Stable] | [%] |
| Implementation progress | [%] | [Up/Down/Stable] | [%] |
| Verification progress | [%] | [Up/Down/Stable] | [%] |
| Churn rate | [%] | [Up/Down/Stable] | < [X]% |
| Blocked items | [N] | [Up/Down/Stable] | 0 |

## Bottleneck Analysis

| Bottleneck | Evidence | Recommended Action |
|-----------|----------|-------------------|
| [Status piling up] | [N items stuck for X sprints] | [Action] |

## Stale Requirements (No change in 2+ sprints)

| Req ID | Current Status | Sprints Stale | Action Needed |
|--------|---------------|---------------|---------------|
| [ID] | [Status] | [N] | [Action] |

## Assessment
**Overall Status:** [On Track / At Risk / Behind]
**Summary:** [1-2 sentence assessment]
**Key Actions:**
1. [Action with owner and date]
```

## Notes
- Update at least once per sprint or reporting period.
- Stale requirements (no transition in 2+ sprints) should be investigated individually.
- Keep terminal states (Deferred, Deleted, Rejected) visible for completeness.
