# Requirements Testing Example

## Example: ChemTrack Test Case Derivation

```markdown
# Requirements Test Cases: ChemTrack

**Version:** 1.0
**Date:** 2025-04-01
**Source Documents:** ChemTrack SRS v1.0, Use Case Document v1.0

---

## Fit Criteria Review

| Requirement ID | Original Text | Problem | Fit Criterion Added |
|---------------|--------------|---------|-------------------|
| CT-QA-01 | "The system shall respond quickly to search queries" | "Quickly" is subjective | "Search results display within 3 seconds for queries returning up to 1000 records on a standard network connection" |
| CT-QA-03 | "The system shall be easy for lab technicians to use" | "Easy" is subjective | "A new lab technician with no prior training can complete the Add Chemical task within 5 minutes using only on-screen instructions" |
| CT-QA-05 | "The system shall handle large inventories" | "Large" is undefined | "The system shall support 50,000 chemical records with no degradation in search response time beyond the 3-second threshold" |
| CT-FR-15 | "The system shall display appropriate error messages" | "Appropriate" is vague | "Each error message shall identify the field in error, describe the problem, and suggest corrective action" |

---

## Test Cases from Use Cases

### Use Case: UC-3 (Add Chemical)

**Main Flow Test:**
| Test ID | Step | Given | When | Then |
|---------|------|-------|------|------|
| TC-UC3-01 | Main flow | User is logged in as Technician; on Dashboard | User clicks "Add Chemical," fills all required fields with valid data (name: "Acetone," CAS: "67-64-1," qty: 2.5, unit: L, location: B3.204.C12, expiry: 2027-01-15, hazard: FLAM), clicks Save | System validates CAS against database, saves record, displays confirmation with chemical_id, returns to Dashboard |

**Alternate Flow Tests:**
| Test ID | Alternate Flow | Given | When | Then |
|---------|---------------|-------|------|------|
| TC-UC3-02 | CAS not in database | User fills form with CAS "99999-99-9" | User clicks Save | System displays "CAS number not found in PubChem. Verify the number or request EHS officer approval for manual entry." Record is not saved. |
| TC-UC3-03 | Duplicate CAS + location | Chemical with CAS "67-64-1" already exists in B3.204.C12 | User adds another with same CAS and location | System displays warning: "A chemical with this CAS number already exists at this location. Add as separate container?" User can confirm or cancel. |

**Exception Flow Tests:**
| Test ID | Exception | Given | When | Then |
|---------|-----------|-------|------|------|
| TC-UC3-04 | Session timeout during entry | User has partially filled form, inactive 30 min | System timeout fires | System saves form as draft, redirects to Login with message "Session expired. Your draft has been saved." |
| TC-UC3-05 | Insufficient permissions | User logged in as Lab Director (not Technician) | User navigates to Add Chemical | System displays "You do not have permission to add chemicals. Contact your lab technician." |

---

## Test Cases from Functional Requirements

### Requirement: CT-FR-12
"The system shall prevent users from assigning a chemical to an experiment
if the chemical's expiration date is earlier than the experiment's start date."

| Test ID | Type | Given | When | Then |
|---------|------|-------|------|------|
| TC-FR12-01 | Positive (rule enforced) | Chemical "Acetone" expires 2026-01-15; Experiment starts 2026-02-01 | User assigns Acetone to experiment | System rejects: "Chemical expires (2026-01-15) before experiment starts (2026-02-01). Select a chemical with a later expiration date." |
| TC-FR12-02 | Negative (rule not triggered) | Chemical "Acetone" expires 2026-06-15; Experiment starts 2026-02-01 | User assigns Acetone to experiment | System accepts assignment. Chemical appears in experiment's chemical list. |
| TC-FR12-03 | Boundary (same day) | Chemical expires 2026-02-01; Experiment starts 2026-02-01 | User assigns chemical to experiment | **REQUIREMENT GAP:** Original requirement says "earlier than" -- does same-day count? Recommended resolution: accept same-day (expiration means end of day). |
| TC-FR12-04 | Boundary (one day before) | Chemical expires 2026-01-31; Experiment starts 2026-02-01 | User assigns chemical | System rejects (expires 1 day before start). |
| TC-FR12-05 | Edge case (no expiration) | Chemical has no expiration date (non-expiring reagent) | User assigns chemical | **REQUIREMENT GAP:** Does the rule apply when there is no expiration date? Recommended: skip the check. |

### Requirement: CT-FR-07
"The system shall display up to 50 search results per page with pagination."

| Test ID | Type | Given | When | Then |
|---------|------|-------|------|------|
| TC-FR07-01 | Positive | 120 chemicals match search | User searches | System displays first 50 results, shows "Page 1 of 3," and pagination controls |
| TC-FR07-02 | Boundary (exactly 50) | 50 chemicals match search | User searches | System displays 50 results, shows "Page 1 of 1," no "Next" button |
| TC-FR07-03 | Boundary (51 results) | 51 chemicals match | User searches | System displays 50 results on page 1, "Page 1 of 2," "Next" enabled |
| TC-FR07-04 | Boundary (0 results) | No chemicals match | User searches | System displays "No chemicals match your criteria" with suggestion to modify search |
| TC-FR07-05 | Boundary (1 result) | 1 chemical matches | User searches | System displays 1 result, "Page 1 of 1" |

---

## Test Cases from Business Rules

### Business Rule: BR-04 "Hazard-Compatible Storage"
"Flammable chemicals (FLAM) shall not be stored in the same cabinet as
oxidizer chemicals (OXID)."

| Test ID | Condition | Expected Outcome |
|---------|----------|-----------------|
| TC-BR04-01 | Add FLAM chemical to cabinet with no OXID | System accepts. Chemical saved to location. |
| TC-BR04-02 | Add FLAM chemical to cabinet that already has OXID chemical | System rejects: "Cannot store flammable chemical in cabinet B3.204.C12: oxidizer (Potassium Permanganate) is already stored there." |
| TC-BR04-03 | Add OXID chemical to cabinet that already has FLAM chemical | System rejects (symmetric rule enforcement). |
| TC-BR04-04 | Add FLAM chemical to empty cabinet | System accepts. |
| TC-BR04-05 | Move FLAM chemical to cabinet with OXID via Edit | System rejects with same message as TC-BR04-02. |

---

## Requirements Gaps Found

| Gap ID | Source | Description | Suggested Resolution |
|--------|--------|-------------|---------------------|
| GAP-01 | TC-FR12-03 | Same-day expiration ambiguity | Define "earlier than" to mean strictly before the date (same-day is allowed) |
| GAP-02 | TC-FR12-05 | Non-expiring chemicals not addressed | Add: "If a chemical has no expiration date, the expiration check shall be skipped" |
| GAP-03 | TC-UC3-03 | Duplicate chemical handling undefined | Add requirement for duplicate detection and user confirmation workflow |
| GAP-04 | TC-BR04-05 | Storage compatibility not checked on Edit/Move | Extend BR-04 to cover chemical relocation, not just initial storage |

---

## Acceptance Test Summary

| Feature / UC | Total Tests | Critical | High | Medium | Low |
|-------------|------------|----------|------|--------|-----|
| UC-3 (Add Chemical) | 5 | 2 | 2 | 1 | 0 |
| CT-FR-12 (Expiration Check) | 5 | 1 | 2 | 2 | 0 |
| CT-FR-07 (Pagination) | 5 | 0 | 2 | 3 | 0 |
| BR-04 (Hazard Storage) | 5 | 3 | 2 | 0 | 0 |
| **Total** | **20** | **6** | **8** | **6** | **0** |
```

**Why this works:**
- Fit criteria replaced every vague term with measurable thresholds
- Tests cover main flow, alternate flows, exception flows, and boundary conditions
- Each test has concrete Given/When/Then with specific values, not generic descriptions
- Boundary tests actively probed the requirements and found 4 gaps
- Requirements gaps are documented with suggested resolutions for the requirements author
- The acceptance test summary gives stakeholders a clear picture of test scope and priority
