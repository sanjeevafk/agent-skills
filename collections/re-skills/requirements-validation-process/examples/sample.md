# Requirements Validation Process Example

## Example: ChemTrack Validation Summary

```markdown
# Requirements Validation Report: ChemTrack SRS v1.0

**Date:** 2025-04-10
**Validation Lead:** Sarah Chen
**SRS Version:** 1.0 (35 functional requirements, 8 quality attributes,
12 business rules, 45 pages)

---

## Phase 1: Preparation

**Readiness Check:**
- [x] All TBDs resolved (3 TBDs resolved during analysis phase)
- [x] All requirements use "shall" statements with unique IDs
- [x] Business rules documented in separate catalog (12 rules)
- [x] Data dictionary complete for all referenced data elements
- [x] Traceability matrix links 100% of requirements to business objectives
- [x] Materials distributed 4 business days before inspection

**Validation Approach:** Formal Fagan Inspection (business-critical system)
+ Prototype Validation (chemical entry workflow)

**Reviewers:**
- Moderator: Lead Developer (Alex Kim)
- Inspectors: Developer 2, QA Lead, EHS Officer (Tom Rivera)
- Author: BA (Sarah Chen)

---

## Phase 2: Formal Inspection Results

### Session Summary
| Session | Scope | Duration | Defects Found |
|---------|-------|----------|--------------|
| Session 1 | Sections 1-3 (Intro, Description, Features 3.1-3.2) | 2 hours | 12 |
| Session 2 | Sections 3.3-5 (Features 3.3-3.6, Data, Interfaces) | 2.5 hours | 18 |
| Session 3 | Sections 6-8 (Quality Attributes, Constraints) | 1.5 hours | 8 |
| **Total** | **Full SRS** | **6 hours** | **38** |

### Defect Summary by Type

| Defect Type | Critical | Major | Minor | Total |
|-------------|----------|-------|-------|-------|
| Ambiguity | 1 | 4 | 3 | 8 |
| Incompleteness | 2 | 6 | 2 | 10 |
| Inconsistency | 0 | 3 | 1 | 4 |
| Infeasibility | 1 | 1 | 0 | 2 |
| Unverifiability | 0 | 2 | 3 | 5 |
| Design in requirements | 0 | 1 | 2 | 3 |
| Missing error handling | 1 | 3 | 2 | 6 |
| **Total** | **5** | **20** | **13** | **38** |

### Critical Defect Examples

**DEF-001 (Critical, Incompleteness):**
CT.ALERT.EXPIRY.1 does not specify what happens if the email server is
unavailable when the alert is due.
**Resolution:** Added CT.ALERT.EXPIRY.6: "If email delivery fails, the
system shall retry 3 times at 1-hour intervals and log the failure.
If all retries fail, shall display the alert in the technician's
dashboard queue."

**DEF-002 (Critical, Ambiguity):**
CT.CATALOG.SEARCH.1 says "partial match" for chemical name but does
not define matching behavior (starts with? contains? fuzzy match?).
**Resolution:** Changed to "contains match, case-insensitive" with
explicit examples: searching "sod" returns "Sodium Hydroxide" and
"Sodium Chloride."

---

## Phase 3: Prototype Validation

**Prototype:** Paper prototype of chemical entry workflow (5 screens)
**User testers:** Maria Santos (Lab Technician), Kim Park (Lab Technician)

### Findings

| Finding | Screen | Impact |
|---------|--------|--------|
| Users expected autofill for chemical name from CAS lookup | Add Chemical | New requirement: CT.CATALOG.ADD.4 (autofill name from CAS) |
| Location field should use a picker, not free text | Add Chemical | Modified CT.CATALOG.ADD.1 (location from registered list) |
| Users wanted to see SDS link immediately after adding | Confirmation | New requirement: CT.CATALOG.VIEW.3 (SDS link on detail page) |
| Confusion about quantity units (mL vs L) | Add Chemical | Modified data dictionary: default unit based on chemical type |

### New Requirements from Prototype: 2

---

## Phase 4: Conceptual Testing

### Test Scenario Walkthrough (6 scenarios)

| Scenario | Requirement | Result |
|----------|------------|--------|
| Add chemical with invalid CAS number | CT.CATALOG.ADD.1 | PASS -- error handling specified |
| Add chemical that already exists | CT.CATALOG.ADD.2 | PASS -- duplicate detection specified |
| Alert for chemical with no assigned technician | CT.ALERT.EXPIRY.1 | FAIL -- fallback to lab manager not specified (found in inspection) |
| Generate EPA report during system maintenance | CT.REPORT.GEN.1 | FAIL -- no availability requirement for report scheduling |
| Search with no results | CT.CATALOG.SEARCH.1 | PASS -- empty state specified |
| Dispose hazardous chemical < 5kg, expired | Decision Table Rule 3 | PASS -- all conditions handled |

### Acceptance Criteria Audit
- 35 requirements reviewed
- 28 had complete acceptance criteria (80%)
- 7 needed additional criteria (added during rework)

---

## Phase 5: Rework and Baseline

### Rework Summary
- 5 Critical defects: all resolved
- 20 Major defects: 18 resolved, 2 accepted with documented rationale
- 13 Minor defects: 10 resolved, 3 deferred to Release 2
- 2 new requirements added from prototype validation
- 7 acceptance criteria sets completed

### Baseline Decision
**Date:** 2025-04-14
**Decision:** BASELINE APPROVED
**Signatories:** Project Sponsor, BA, Lead Developer, EHS Officer
**SRS Version:** 1.1 (37 functional requirements, 8 quality attributes,
13 business rules)

### Validation Metrics
- Defect detection rate: 6.3 defects/hour of meeting time
- Preparation rate: 1.5 pages/hour
- Total defects found: 38 + 4 (prototype) = 42
- Estimated savings: 42 defects * 6 hours average downstream fix cost =
  252 person-hours saved
- Validation investment: ~30 person-hours (preparation + meetings + rework)
- ROI: 8.4x (252 saved / 30 invested)
```

**Why this works:**
- Multiple validation techniques complement each other
- Defects are categorized and tracked to resolution
- Prototype validation found 2 new requirements missed by all other methods
- Conceptual testing caught 2 scenarios the inspection missed
- Metrics demonstrate the ROI of validation
- Formal baseline with signatories creates a controlled starting point
