# Requirements Analysis Process Example

## Example: ChemTrack Analysis Session Output

```markdown
# Requirements Analysis: Chemical Catalog Feature

**Date:** 2025-03-28
**Analyst:** Sarah Chen
**Input:** Discovery Workshop notes (2025-03-25), Tom Rivera interview
(2025-03-26), Maria Santos observation session (2025-03-27)

---

## Phase 1: Classification of Elicitation Outputs

### Functional Requirements (Draft)
- Search chemicals by name, CAS, location, date
- Add new chemical records
- Update chemical quantities
- Dispose of chemicals with logging
- Generate expiration alerts
- Generate compliance reports

### Business Rules Identified
- BR-008: CAS number must be validated (format check)
- BR-011: Alert timing at 30 days before expiration
- BR-012: Expired chemicals cannot be used in experiments

### Data Requirements
- Chemical record fields: name, CAS, quantity, unit, location,
  expiration, hazard class, SDS link
- Alert record: chemical ref, type, date, recipient, status
- Report record: type, period, format, content

### Open Questions
- Q1: Can a chemical be transferred between labs? (Need to confirm with
  Dr. Lee)
- Q2: What happens to alert history after disposal? (Need EHS input)
- Q3: Is there a maximum number of chemicals per location? (Physical
  constraint?)

---

## Phase 2: Visual Models Created

### State Model: Chemical Record
[See skills/state-modeling/examples/sample.md for the full model]
States: Active, Expiring Soon, Expired, Disposed, Transferred
Events: add, thirty_day_mark, expiration_passed, dispose, transfer, renew

Key finding from state table: Need to define what happens when someone
tries to "renew" an expired chemical (answer: must dispose first, cannot
renew -- business rule BR-013 created).

### Decision Table: Disposal Authorization
[See skills/decision-table/examples/sample.md for the full table]
3 conditions (hazardous?, >5kg?, expired?) -> 8 rules

Key finding: Discovered need for BR-019 (hazardous disposal approval)
and BR-020 (hazmat documentation requirement) -- not mentioned in any
elicitation session.

---

## Phase 3: Decomposed Requirements

From stakeholder statement "I need to know when chemicals expire":

| ID | Requirement | Source | Business Rule |
|----|------------|--------|---------------|
| CT.ALERT.EXPIRY.1 | Shall send email 30 days before expiration | Maria Santos | BR-011 |
| CT.ALERT.EXPIRY.2 | Shall send urgent email 7 days before expiration | Maria Santos | BR-011 |
| CT.ALERT.EXPIRY.3 | While expired, shall display red EXPIRED banner | Tom Rivera | BR-012 |
| CT.ALERT.EXPIRY.4 | If expired, shall prevent assignment to experiments | Tom Rivera | BR-012 |
| CT.ALERT.EXPIRY.5 | Shall log all alerts in audit trail | Tom Rivera | BR-025 |

---

## Phase 4: Data Analysis

### CRUD Matrix Findings

| Missing Operation | Entity | Finding |
|-------------------|--------|---------|
| No Read-only for alerts | expiration_alert | Need an "Alert History" view |
| No Update for reports | compliance_report | Reports are immutable (correct, regulatory) |
| No Delete for users | user_account | University SSO manages accounts. Correct. |

New requirement discovered: CT.ALERT.HISTORY.1 -- System shall provide
an alert history view showing all sent alerts with date, recipient, and
acknowledgment status.

---

## Phase 5: Conflicts Resolved

| Conflict | Stakeholder A | Stakeholder B | Resolution |
|----------|--------------|--------------|------------|
| Alert timing | Tom (30 days) | Maria (14 days is enough) | 30 days adopted (EHS procurement cycle requires it). Maria agreed after seeing the disposal timeline. |
| Expired chemical handling | Dr. Lee (allow use with override) | Tom (no exceptions) | Tom wins (regulatory). No override permitted for expired chemicals per EPA rules. |

---

## Phase 6: Completeness Check

- [x] All context diagram data flows have requirements
- [x] State table fully populated (5 states x 8 events = 40 cells)
- [x] CRUD matrix complete -- 1 new requirement discovered
- [x] Decision table complete (8/8 rules for disposal)
- [x] All 3 user classes have use cases
- [x] Error handling specified for all normal flow steps
- [ ] Quality attributes pending (scheduled for next week)
- [x] Open questions: 2 of 3 resolved, Q3 deferred to Release 2

### Total New Requirements Discovered Through Analysis: 7
(Not mentioned in any elicitation session -- found through modeling)
```

**Why this works:**
- Systematic classification turns messy notes into organized categories
- Visual models (state table, decision table) discovered 7 requirements
  that no stakeholder mentioned
- Conflicts are documented with clear resolution and rationale
- CRUD matrix found a missing feature (alert history view)
- Completeness check provides a concrete quality gate
