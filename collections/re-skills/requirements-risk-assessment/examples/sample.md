# Requirements Risk Assessment Example

## Example: ChemTrack RE Risk Register

```markdown
# RE Risk Register: ChemTrack Chemical Inventory System

**Version:** 1.2
**Date:** 2025-04-10
**Assessor:** Sarah Chen
**Assessment Scope:** All RE phases

---

## RR-001: Missing Regulatory Domain Expertise
- **Category:** Elicitation
- **Risk Statement:** IF no EPA/OSHA regulatory expert is consulted
  during elicitation, THEN hazardous waste disposal requirements
  (CT.DISPOSE.1-5) may omit mandatory reporting fields, resulting
  in regulatory non-compliance and potential university fines.
- **Probability:** Medium (2) -- EHS officer has limited availability
- **Impact:** High (3) -- EPA non-compliance carries severe penalties
- **Exposure:** 6
- **Affected Requirements:** CT.DISPOSE.1-5, CT.REPORT.REG.1-3
- **Mitigation Strategy:** Mitigation
- **Mitigation Action:** Schedule two dedicated 90-minute sessions with
  Tom Rivera (EHS) before Sprint 2 requirements freeze. Prepare
  regulatory checklist in advance to maximize session productivity.
- **Owner:** Sarah Chen
- **Deadline:** 2025-04-20
- **Status:** Mitigation In Progress

## RR-002: SRS Review Skipped Due to Schedule Pressure
- **Category:** Validation
- **Risk Statement:** IF the formal SRS review is skipped or
  shortened to meet the Sprint 3 deadline, THEN specification
  defects will propagate to implementation, resulting in 3-5x
  higher defect correction costs during testing.
- **Probability:** High (3) -- project manager has already proposed
  shortening the review
- **Impact:** High (3) -- historical data shows 40% of defects
  originate in requirements
- **Exposure:** 9
- **Affected Requirements:** All baselined requirements
- **Mitigation Strategy:** Avoidance
- **Mitigation Action:** Present defect cost data to PM showing that
  skipping review costs more than the time saved. Propose a
  focused review (critical features only) as compromise if full
  review is rejected.
- **Owner:** Sarah Chen
- **Deadline:** 2025-04-25
- **Status:** Identified

## RR-003: CAS Number Validation Logic Unverified
- **Category:** Analysis
- **Risk Statement:** IF the CAS number check-digit algorithm is not
  verified against the CAS registry specification, THEN ChemTrack
  may accept invalid CAS numbers, resulting in incorrect chemical
  identification and hazard classification lookup failures.
- **Probability:** Medium (2) -- algorithm found online, not from
  authoritative source
- **Impact:** Medium (2) -- incorrect CAS causes wrong SDS lookup
- **Exposure:** 4
- **Affected Requirements:** CT.CHEM.VALIDATE.1, BR-008
- **Mitigation Strategy:** Mitigation
- **Mitigation Action:** Obtain official CAS validation specification
  from ACS. Test algorithm against 50 known-valid and 20
  known-invalid CAS numbers.
- **Owner:** Dev Lead (James Park)
- **Deadline:** 2025-05-01
- **Status:** Mitigation In Progress

## RR-004: Incomplete Multi-Lab Transfer Workflow
- **Category:** Specification
- **Risk Statement:** IF the chemical transfer workflow between labs
  is not fully specified before development, THEN developers will
  invent transfer rules, resulting in inconsistent custody tracking
  and potential audit trail gaps.
- **Probability:** High (3) -- transfer feature deferred twice already
- **Impact:** Medium (2) -- custody gaps are an audit finding, not
  a safety issue
- **Exposure:** 6
- **Affected Requirements:** CT.TRANSFER.1-4 (all currently TBD)
- **Mitigation Strategy:** Mitigation
- **Mitigation Action:** Conduct targeted elicitation session with lab
  managers from Chemistry and Biology departments. Use
  observation to map current manual transfer process.
- **Owner:** Sarah Chen
- **Deadline:** 2025-05-10
- **Status:** Identified

---

## Risk Exposure Summary

| Risk ID | Name | Category | Prob | Impact | Exposure | Status |
|---------|------|----------|------|--------|----------|--------|
| RR-001 | Missing Regulatory Expertise | Elicitation | 2 | 3 | 6 | Mitigation In Progress |
| RR-002 | SRS Review Skipped | Validation | 3 | 3 | 9 | Identified |
| RR-003 | CAS Validation Unverified | Analysis | 2 | 2 | 4 | Mitigation In Progress |
| RR-004 | Incomplete Transfer Workflow | Specification | 3 | 2 | 6 | Identified |

---

## Review Log

| Date | Reviewer | Changes Made |
|------|----------|-------------|
| 2025-03-28 | Sarah Chen | Initial risk identification (5 risks) |
| 2025-04-10 | Sarah Chen | Updated RR-004 status to Mitigated after configurable parameter approved. Increased RR-002 probability from Medium to High based on PM conversation. |
```

**Why this works:**
- Every risk uses condition-consequence format with specific names and requirement IDs
- Probability and impact ratings include brief justifications, not just numbers
- Exposure scores drive prioritization: RR-002 (exposure 9) gets immediate attention
- Each mitigation has an owner and deadline, not just a vague plan
- The review log shows the register is a living document, not a one-time artifact
- Risk categories span all RE phases, not just the obvious elicitation risks
