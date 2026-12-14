# Change Control Process Example

## Example: ChemTrack Change Control Setup and Operation

```markdown
# Change Control Plan: ChemTrack

**Date:** 2025-04-20
**CCB Chair:** James Park, Project Manager
**Process Owner:** Sarah Chen, BA

---

## CCB Charter

**Members:**
| Role | Name | Discipline |
|------|------|-----------|
| Chair | James Park | Project Management |
| Business Rep | Dr. Elena Vasquez | Project Sponsor / EHS Director |
| Technical Rep | Alex Kim | Lead Developer |
| QA Rep | Priya Patel | QA Lead |
| Requirements Lead | Sarah Chen | Business Analyst |

**Authority:** The CCB has authority over all requirement modifications,
additions, and deletions after baseline. Clarifications are handled by
the BA with CCB notification.

**Quorum:** 3 of 5 members, including at least the Chair and one of
Business Rep or Technical Rep.

**Cadence:** Bi-weekly, Thursdays 2:00-3:00 PM. Emergency fast-track
available with Chair + Technical Rep approval.

---

## Change Request: CR-007

**CR ID:** CR-007
**Title:** Add bulk import for chemical inventory via CSV upload
**Requester:** Maria Santos, Lab Technician
**Date Submitted:** 2025-05-01
**Priority (Requester):** High -- "We have 200 chemicals to enter
from the old spreadsheet. Adding them one by one will take weeks."

### Description
Allow lab technicians to upload a CSV file containing multiple chemical
records to add them to the inventory in a single operation. The system
should validate each row, report errors, and add valid records.

### Classification
**Category:** Addition (new requirement not in baseline)
**Governance:** CCB review + impact analysis required

### Impact Analysis

**Affected Requirements:**
- CT.CATALOG.ADD.1 (existing add-chemical workflow -- UI needs
  "Import" button)
- CT.CATALOG.ADD.2 (duplicate detection -- must apply to each
  imported row)
- BR-003 (CAS number validation -- must validate each row)
- CT.DATA.DICT (data dictionary -- CSV column mapping needed)

**New Requirements Needed:**
- CT.CATALOG.IMPORT.1: CSV upload and parsing
- CT.CATALOG.IMPORT.2: Row-level validation and error reporting
- CT.CATALOG.IMPORT.3: Batch insert with rollback on critical errors

**Effort Estimate:** 5 person-days development + 2 person-days testing

**Schedule Impact:** If started in Sprint 6, adds 1 week to the
feature completion timeline. No impact on Release 1.0 deadline if
Sprint 8 buffer is used.

**Risk Assessment:**
- Medium risk: CSV parsing edge cases (encoding, delimiters, malformed
  rows) could introduce data quality issues
- Mitigation: Require a preview/confirmation step before committing
  the import

**Testing Impact:**
- 6 new test cases (valid CSV, invalid CSV, duplicates, partial
  failures, empty file, oversized file)
- No regression impact on existing add-chemical workflow

### CCB Decision

**Meeting Date:** 2025-05-08
**Attendees:** James Park, Dr. Vasquez, Alex Kim, Sarah Chen
(Priya Patel absent -- quorum met)

**Decision:** APPROVED with conditions
**Rationale:** High user value for initial data migration. Acceptable
effort within Sprint 8 buffer. Risk mitigated by preview step.
**Conditions:**
1. Include a preview/confirmation screen before committing import
2. Limit CSV to 500 rows per upload (performance constraint)
3. Target Sprint 6-7 for implementation

**Assigned To:** Alex Kim (development), Priya Patel (testing)

### Implementation and Verification

**Requirements Updated:** 2025-05-09
- CT.CATALOG.IMPORT.1, .2, .3 added to baseline (v1.3)
- CT.CATALOG.ADD.1 modified to include Import button (v1.1)
- Data dictionary updated with CSV column mapping

**Implemented:** 2025-05-20 (Sprint 7)
**Verified:** 2025-05-27 (Sprint 7, all 6 test cases passed)
**Closed:** 2025-05-28

---

## Change Activity Metrics: Sprints 1-6

### Volatility Chart

| Sprint | CRs Submitted | CRs Approved | CRs Rejected | CRs Deferred |
|--------|--------------|-------------|-------------|-------------|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 1 | 0 | 1 |
| 3 | 3 | 2 | 1 | 0 |
| 4 | 4 | 3 | 1 | 0 |
| 5 | 2 | 2 | 0 | 0 |
| 6 | 1 | 1 | 0 | 0 |

### Origin Analysis

| Origin | Count | Percentage |
|--------|-------|------------|
| User feedback (new capability) | 4 | 33% |
| Requirement defect (gap found) | 3 | 25% |
| Regulatory update | 2 | 17% |
| Technical constraint | 2 | 17% |
| Prototype finding | 1 | 8% |

**Observation:** 25% of changes are requirement defects. Consider
investing more time in elicitation for Release 2.0 features.

### Schedule Renegotiation (after Sprint 4)
After approving CR-005, CR-006, and CR-007 (adding 5 new requirements
and modifying 2), the PM presented trade-off options to the sponsor:

- Option A: Extend Release 1.0 by 1 sprint (chosen)
- Option B: Defer CT.REPORT.CUSTOM features to Release 1.1
- Option C: Add a contractor for Sprints 6-8

**Decision:** Option A selected. Release 1.0 moved from Sprint 8 to
Sprint 9. All stakeholders notified.
```

**Why this works:**
- The CCB charter establishes clear governance without bureaucracy
- CR-007 shows the complete lifecycle from submission through closure
- Impact analysis covers all dimensions: effort, schedule, risk, testing
- The CCB decision includes rationale and conditions, not just "approved"
- Volatility and origin metrics reveal patterns for process improvement
- Schedule renegotiation is explicit -- scope additions have consequences
