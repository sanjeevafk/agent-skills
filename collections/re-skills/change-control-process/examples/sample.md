# Change Control Process Example: ChemTrack Release 1

## Context
ChemTrack Release 1 requirements are baselined after Sprint 0. The team has established a Change Control Board (CCB) and defined a change control process. Two months into development, change requests begin arriving.

---

## CCB Charter Summary

**CCB Members:**
- Dr. Sarah Chen (Lab Director / Product Owner) — Chair
- Mark Torres (BA/Scrum Master) — Secretary
- Dr. James Lee (EHS Officer) — Domain Expert
- Priya Patel (Lead Developer) — Technical Advisor
- Prof. Rodriguez (Lab Technician Representative) — User Representative

**Decision Rules:** Majority vote. Chair breaks ties. Technical veto on feasibility (Lead Developer).
**Meeting Cadence:** Bi-weekly, or ad-hoc for urgent requests.

---

## Change Request CR-003: Add Barcode Scanning

### Step 1: Submission

| Attribute | Value |
|-----------|-------|
| CR ID | CR-003 |
| Title | Add barcode scanning for chemical registration |
| Originator | Prof. Rodriguez |
| Date Submitted | 2026-03-15 |
| Origin | User feedback during Sprint 2 review |
| Description | Lab technicians want to scan chemical container barcodes instead of typing CAS numbers manually. Reduces errors and saves time. |
| Business Justification | Technicians report spending 3-5 minutes per chemical on manual entry; scanning would reduce this to 30 seconds. 200+ chemicals registered monthly. |
| Priority (Originator) | Should Have |

### Step 2: Classification

**Change Type:** Enhancement (new capability, not a defect fix)
**Scope:** Affects registration workflow (US-101, US-102), requires hardware (USB barcode scanner), new external interface.
**Fast-Track Eligible?** No — impacts multiple requirements, needs hardware procurement, affects external interfaces.

### Step 3: Impact Analysis

**Using `skills/change-impact-analysis/SKILL.md`:**

**Implications Checklist:**
- [x] Affects existing functional requirements (US-101: Register Chemical)
- [x] Requires new external interface (barcode scanner hardware)
- [x] Affects UI design (registration form needs scan button/field)
- [ ] Affects security requirements — No
- [x] Affects testing scope (new device integration tests needed)
- [ ] Affects data model — No (CAS number field already exists)
- [x] Affects deployment (scanner driver installation, hardware procurement)

**Affected Work Products:**

| Work Product | Impact |
|-------------|--------|
| SRS Section 3.1 (Chemical Registration) | Add barcode scanner as input method |
| SRS Section 2.1 (External Interfaces) | Add barcode scanner interface specification |
| Context Diagram | Add "Barcode Scanner" as external entity |
| UI Mockups | Modify registration form to include scan button |
| Test Plan | Add scanner integration tests (8 test cases) |
| User Manual | Add scanning instructions |

**Effort Estimate:**

| Task | Hours |
|------|-------|
| Requirements update (SRS, context diagram) | 4 |
| UI design (scan button, feedback) | 8 |
| Backend (barcode parsing, CAS lookup) | 16 |
| Scanner integration (driver, USB interface) | 12 |
| Testing (unit + integration + UAT) | 16 |
| Documentation (user manual) | 4 |
| Hardware procurement and setup | 8 |
| **Total** | **68 hours** |

**Schedule Impact:** +1.5 sprints (3 weeks) if started immediately. Can be parallelized with Sprint 4 work.

**Risk Assessment:**
- Hardware dependency: scanner procurement (2-week lead time)
- Scanner compatibility across operating systems (Linux lab workstations)
- User training on new workflow

### Step 4: CCB Decision

**Meeting Date:** 2026-03-22
**Attendees:** All 5 CCB members

**Discussion Summary:**
- Prof. Rodriguez strongly advocates: "This saves 40+ hours/month across all labs"
- Priya Patel: "Feasible but we need 3 weeks. Scanner driver on Linux is a risk."
- Dr. Lee: "Not compliance-critical. Manual CAS entry works for audits."
- Dr. Chen: "Real value but not Release 1 scope. We committed to EPA audit deadline."

**Decision:** **Deferred to Release 2**

**Rationale:** Feature has clear value (40+ hours/month saved) but adding 3 weeks to Release 1 jeopardizes the EPA audit deadline. Barcode scanning is first priority for Release 2 backlog.

**Conditions:** 
- Begin hardware procurement now (2-week lead time won't delay Release 2)
- Add barcode scanning as EP-R2-001 in Release 2 planning
- Inform Prof. Rodriguez of decision and timeline

### Step 5: Post-Decision Tracking

| Attribute | Value |
|-----------|-------|
| CR Status | Deferred |
| Planned Release | Release 2 |
| Deferred Date | 2026-03-22 |
| Procurement Started | 2026-03-23 |
| Originator Notified | 2026-03-22 |

---

## Change Request CR-005: Fix Compliance Report Date Range

### Step 1: Submission

| Attribute | Value |
|-----------|-------|
| CR ID | CR-005 |
| Title | Compliance report does not filter by date range |
| Originator | Dr. James Lee (EHS Officer) |
| Date Submitted | 2026-04-01 |
| Origin | Discovered during UAT for compliance reporting |
| Description | The compliance report generates data for all time. EPA audit requires monthly reporting. System must filter by date range. |
| Business Justification | EPA audit requires monthly chemical disposition reports. Current report is unusable for audit. |
| Priority (Originator) | Must Have |

### Step 2: Classification

**Change Type:** Defect (missing requirement — REQ-103 specified "monthly reports" but didn't specify date-range filtering)
**Fast-Track Eligible?** Yes — single requirement, low risk, high urgency (EPA audit in 6 weeks)

### Step 3: Impact Analysis (Fast-Track)

**Effort:** 12 hours (4 hours requirements, 4 hours development, 4 hours testing)
**Risk:** Low — isolated change to report query
**Affected Requirements:** REQ-103 (compliance report)

### Step 4: CCB Decision

**Decision method:** Email approval (fast-track process)
**Decision:** **Approved** (unanimous within 24 hours)
**Rationale:** Requirement defect discovered during validation. EPA audit compliance is a Must Have business objective. Low effort, low risk.

### Step 5: Implementation and Verification

| Milestone | Date | Status |
|-----------|------|--------|
| Requirements updated | 2026-04-02 | Completed |
| Development complete | 2026-04-03 | Completed |
| Testing complete | 2026-04-04 | Completed |
| Verified by originator | 2026-04-04 | Completed |
| CR Closed | 2026-04-04 | Closed |

---

## Requirements Volatility Report (Release 1, Month 3)

| Metric | Value |
|--------|-------|
| Total baselined requirements | 42 |
| Change requests submitted | 7 |
| Approved and implemented | 3 |
| Deferred to Release 2 | 3 |
| Rejected | 1 |
| Requirements volatility | 7.1% (3/42) |
| Average CR processing time | 5.2 days |
| Fast-track CRs | 2 of 7 |

**Trend:** Volatility peaked in Sprint 3 (4 CRs) and declined in Sprint 4 (1 CR) — normal pattern as requirements stabilize toward release.

**Top Change Origins:**
- User feedback during sprint reviews: 4 CRs
- Discovered during testing: 2 CRs
- Regulatory requirement clarification: 1 CR
