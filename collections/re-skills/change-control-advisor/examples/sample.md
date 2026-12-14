# Change Control Advisor Example

## Example: ChemTrack Change Request Evaluation

```markdown
## Change Request: CR-005

**Title:** Change expiration alert timing from 30 days to 45 days
**Requester:** Tom Rivera, EHS Compliance Officer
**Date:** 2025-05-15
**Status:** Under Review

### Justification
The EHS office needs 45 days to complete the hazardous waste disposal
procurement process. The current 30-day alert does not provide enough
lead time to arrange disposal before chemicals expire.

### Selection Answers

**Q1: What type of change?** Modification (changing existing requirement)
**Q2: Impact size?** Moderate (affects 3-5 requirements and related tests)
**Q3: Urgency?** High (current 30-day alert is already in implementation)

### Impact Analysis

**Step 1: Trace Affected Requirements**
- Directly changed: CT.ALERT.EXPIRY.1 (30-day -> 45-day alert)
- Dependent requirements:
  - CT.ALERT.EXPIRY.2 (7-day urgent alert -- unchanged, but timing
    relationship needs review)
  - CT.STATE.1 (state transition from Active to Expiring Soon -- timing
    trigger changes)
  - BR-011 (Business rule for alert timing -- must be updated)
- Affected test cases: TC-150, TC-151, TC-152 (update expected timing)
- Design impact: Batch job scheduling parameter change

**Step 2: Schedule Impact**
- Development effort: 2-4 hours (parameter change + test updates)
- No critical path impact
- Can be done in current sprint (Sprint 3)

**Step 3: Cost Impact**
- Minimal: < 0.5 person-day of development
- Test case updates: 1-2 hours

**Step 4: Quality Impact**
- No negative quality impact
- Positive: Better alignment with actual disposal procurement timeline
- Regression risk: Low (parameter change, well-isolated)

**Step 5: Scope Impact**
- No scope growth (modification to existing feature)
- No trade-off needed

### Recommendation to CCB

**Recommend: APPROVE**
- Rationale: Low cost (< 1 person-day), no schedule risk, directly
  improves regulatory compliance alignment, traces to BO-2 (eliminate
  expired chemicals)
- The original 30-day timing was an assumption; 45 days is validated
  by the actual procurement cycle
- No scope growth -- this is a refinement of existing scope

### Implementation Plan
1. Update BR-011 (alert timing rule): 30 days -> 45 days
2. Update CT.ALERT.EXPIRY.1 requirement statement
3. Update CT.STATE.1 state transition trigger
4. Update test cases TC-150, TC-151, TC-152
5. Update traceability matrix
6. Code change: batch job parameter (1 config change)

### Decision
**Approved** by CCB on 2025-05-16
**Rationale:** Low impact, high value, no schedule risk
**Decision by:** Project Sponsor, BA, Lead Developer
```

**Why this works:**
- Structured evaluation with clear sections
- Impact traced through requirements, tests, and design using traceability
- Schedule, cost, quality, and scope impacts all assessed
- Recommendation comes with clear rationale
- Implementation plan included for tracking
- CCB decision documented with participants and rationale
