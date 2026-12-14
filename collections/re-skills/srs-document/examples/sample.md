# SRS Document Example

## Example: ChemTrack SRS Excerpt

```markdown
# Software Requirements Specification: ChemTrack

**Version:** 1.2
**Date:** 2025-04-01
**Author:** Sarah Chen, Senior BA
**Status:** Baselined

---

## 1. Introduction

### 1.1 Purpose
This SRS documents the functional and nonfunctional requirements for
ChemTrack, a chemical inventory management system for university
laboratories. The intended audience is the development team, QA team,
and project stakeholders.

### 1.2 Document Conventions
- Requirement IDs follow the pattern: CT.[FEATURE].[FUNCTION].[Number]
- Priority: High (must have for release), Medium (important but deferrable),
  Low (nice to have)
- "Shall" indicates a mandatory requirement

### 1.3 Project Scope
ChemTrack manages chemical inventory for university labs, including
cataloging, expiration tracking, and regulatory compliance reporting.
See Vision and Scope Document v1.0 for full scope definition.

---

## 3. System Features

### 3.1 Chemical Catalog

#### 3.1.1 Description
The chemical catalog allows lab technicians to search, view, add, and
edit chemical records. This feature directly supports BO-1 (reduce
reporting time) and BO-2 (eliminate expired chemicals). Priority: High.

#### 3.1.2 Functional Requirements

**CT.CATALOG.SEARCH.1:** The system shall allow the user to search for
chemicals by any combination of: chemical name (partial match),
CAS number (exact match), storage location, and expiration date range.
- Rationale: Technicians need flexible lookup for daily operations
- Source: Lab Technician user class (Maria Santos)
- Priority: High
- Business Rules: None

**CT.CATALOG.SEARCH.2:** When a search returns results, the system shall
display them sorted by chemical name alphabetically, showing name,
CAS number, quantity, location, and days until expiration.
- Rationale: Consistent display aids rapid identification
- Source: Usability workshop feedback, 2025-02
- Priority: High

**CT.CATALOG.SEARCH.3:** The system shall return search results within
2 seconds for catalogs containing up to 50,000 chemical records.
- Rationale: Technicians search 20-30 times per day; slow search
  disrupts workflow
- Source: Performance requirements workshop
- Priority: High

**CT.CATALOG.ADD.1:** When the user submits a new chemical entry, the
system shall validate the CAS number format (digits and hyphens in
NNN-NN-N pattern) before accepting the record.
- Rationale: Invalid CAS numbers cause regulatory reporting errors
- Source: EHS Compliance Officer (Tom Rivera)
- Priority: High
- Business Rules: BR-008

**CT.CATALOG.ADD.2:** If the user enters a CAS number that already
exists in the inventory, the system shall display the existing record
and prompt "Update existing quantity? (Yes/No)" instead of creating
a duplicate entry.
- Rationale: Duplicate records cause inventory count errors
- Source: Lab Technician user class
- Priority: High

### 3.2 Expiration Alerts

#### 3.2.1 Description
Automated notifications when chemicals approach their expiration date.
Supports BO-2 (eliminate expired chemicals) and BO-4 (reduce safety
incidents). Priority: High.

#### 3.2.2 Functional Requirements

**CT.ALERT.EXPIRY.1:** The system shall send an email alert to the
responsible lab technician when a chemical is 30 days from expiration.
- Priority: High
- Business Rules: BR-011

**CT.ALERT.EXPIRY.2:** The system shall send a second email alert when
a chemical is 7 days from expiration, with subject line marked "URGENT."
- Priority: High

**CT.ALERT.EXPIRY.3:** While a chemical is past its expiration date, the
system shall display that chemical's record with a red "EXPIRED" banner
and prevent it from being assigned to any new experiment.
- Priority: High
- Business Rules: BR-012

---

## 6. Quality Attributes

### 6.1 Performance
**CT.PERF.1:** The system shall display any single page within 3 seconds
under normal load (up to 50 concurrent users).

**CT.PERF.2:** The system shall generate the quarterly EPA compliance
report within 30 seconds for inventories of up to 50,000 records.

### 6.2 Availability
**CT.AVAIL.1:** The system shall be available 99.5% of scheduled
operating hours (Mon-Fri, 7:00-22:00), excluding planned maintenance
windows announced at least 48 hours in advance.

### 6.3 Security
**CT.SEC.1:** The system shall authenticate users via the university's
Active Directory single sign-on.

**CT.SEC.2:** The system shall log all inventory modifications (add,
edit, delete) with user ID, timestamp, and before/after values, and
retain these logs for 7 years per regulatory requirement.
```

**Why this works:**
- Every requirement has a unique, persistent ID
- Requirements use "shall" consistently
- Each requirement is a single, testable statement
- Rationale and source are included for traceability
- Business rules are referenced by ID, not restated
- Quality attributes have quantified targets
- EARS patterns are used (event-driven: "When..."; state-driven: "While...")
