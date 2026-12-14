# Requirements Development Process Example

## Example: ChemTrack Requirements Development Plan

```markdown
# Requirements Development Plan: ChemTrack
# Chemical Inventory Management System

**Date:** 2025-03-15
**Requirements Lead:** Sarah Chen, BA
**Project Size:** Small-Medium (estimated 35-50 requirements)
**Estimated Timeline:** 5 weeks

---

## Phase 1: Establish Foundation (Week 1, Days 1-3)

### Activity 1.1: Vision and Scope
**Duration:** 1 day
**Participants:** Sarah Chen (BA), Dr. Elena Vasquez (EHS Director /
Sponsor), Alex Kim (Lead Developer)

**Output: Vision and Scope Summary**
- Business Problem: University chemistry labs track chemical inventory
  via spreadsheets. Expired chemicals are missed, causing safety
  incidents. EPA compliance reports take 2 days to compile manually.
- Business Objectives:
  - BO-1: Reduce expired chemical incidents by 80%
  - BO-2: Generate EPA compliance reports in under 10 minutes
  - BO-3: Provide real-time inventory visibility across all labs
- Scope Boundary: Chemical tracking and reporting. NOT purchasing,
  budgeting, or general lab equipment management.

### Activity 1.2: Stakeholder Analysis
**Duration:** 0.5 day

**Stakeholder Register:**
| Class | Representative | Interest | Influence |
|-------|---------------|----------|-----------|
| Lab Technician | Maria Santos | Daily chemical management | High (primary user) |
| EHS Officer | Tom Rivera | Compliance reporting | High (regulatory) |
| Lab Manager | Dr. Wei Zhang | Inventory oversight | Medium |
| IT Admin | Jordan Lee | System administration | Low (support) |
| Project Sponsor | Dr. Elena Vasquez | Budget, strategic alignment | High (authority) |

### Activity 1.3: Context Diagram
**Duration:** 0.5 day
**External Entities:** Lab Technician, EHS Officer, Lab Manager,
PubChem API, University SSO, Label Printer
**Data Flows:** 11 identified (5 inbound, 6 outbound)

### Foundation Decision Gate: PASSED
- [x] Vision approved by Dr. Vasquez
- [x] 5 stakeholder classes identified
- [x] System boundary agreed (6 external entities)
- [x] Google Sheets set up as RM tool with CT.X.Y.Z labeling

---

## Phase 2: Elicit Requirements (Week 1 Day 4 - Week 3)

### Elicitation Strategy
| Stakeholder | Technique | When |
|-------------|-----------|------|
| Maria Santos (Lab Tech) | Interview + Observation | Week 1-2 |
| Tom Rivera (EHS Officer) | Interview | Week 2 |
| Dr. Wei Zhang (Lab Mgr) | Interview | Week 2 |
| All technicians (5) | Questionnaire | Week 2-3 |
| Cross-functional group | Workshop | Week 3 |

### Key Findings from Elicitation
- **Interviews (6 sessions, 8 hours):** 28 initial requirement
  statements. Key discovery: technicians need mobile access.
- **Observation (1 day):** Found 3 workarounds not mentioned in
  interviews (sticky notes for expiry, personal spreadsheet for
  locations, verbal handoff for disposal).
- **Questionnaire (5 respondents):** Confirmed expiration alerts as
  critical (5/5). Barcode scanning split (3/5) -- deferred to Release 2.
- **Workshop (0.5 day):** Resolved conflict between EHS reporting
  format and lab manager dashboard needs.

### Elicitation Decision Gate: PASSED
- [x] All 5 stakeholder classes consulted
- [x] 35 initial requirement statements captured
- [x] Key conflict (reporting vs. dashboard) resolved

---

## Phase 3: Analyze and Model (Week 2-3, overlapping with Phase 2)

### Models Created
| Model | Technique | Coverage |
|-------|-----------|----------|
| 8 use cases | Use Case modeling | All major user tasks |
| 3 process flows | Process Modeling | Chemical lifecycle, disposal, reporting |
| 1 ER diagram | Data Modeling | 6 entities, 15 attributes |
| 2 state diagrams | State Modeling | Chemical lifecycle, change request |
| 3 decision tables | Decision Tables | Disposal rules, alert rules, access permissions |
| 8 quality attributes | Quality Attribute specs | Performance, security, usability, reliability |

### Key Analysis Discovery
Decision table analysis of disposal rules revealed 3 condition
combinations not covered by any elicited requirement. Added
CT.DISP.RULE.4, .5, .6 after confirming with Tom Rivera.

---

## Phase 4: Specify Requirements (Week 3-4)

### SRS Structure
- 37 functional requirements (CT.CATALOG.*, CT.ALERT.*, CT.REPORT.*,
  CT.DISP.*, CT.ADMIN.*)
- 8 quality attribute requirements
- 12 business rules (BR-001 through BR-012)
- Data dictionary: 23 data elements defined
- Acceptance criteria: 37 sets (one per functional requirement)

### Self-Review Results
Checklist review caught 6 issues before formal review:
- 2 ambiguous requirements (rewritten)
- 1 missing error handling case (added)
- 3 acceptance criteria without boundary values (completed)

---

## Phase 5: Validate Requirements (Week 4-5)

### Validation Approach: Formal Inspection + Prototype
- Inspection: 3 sessions, 6 hours total (38 defects found)
- Prototype: Paper prototype of chemical entry workflow (4 findings)
- Conceptual testing: 6 test scenarios walked through (2 gaps found)

### Validation Decision Gate: PASSED (Week 5, Day 2)
- [x] 5 critical defects resolved
- [x] 20 major defects resolved
- [x] Baseline approved by sponsor, BA, dev lead, EHS officer
- SRS Version 1.1: 37 functional requirements baselined

---

## Process Metrics Summary

| Metric | Value |
|--------|-------|
| Total elapsed time | 5 weeks |
| BA effort | 120 person-hours |
| Stakeholder effort | 40 person-hours |
| Requirements produced | 37 functional + 8 quality |
| Defects caught in validation | 42 |
| Estimated downstream savings | 252 person-hours |
| Process ROI | 1.6x (savings / total RE investment) |
```

**Why this works:**
- The plan scales to a small-medium project (5 weeks, not 5 months)
- Phases 2 and 3 overlap -- analysis starts before elicitation finishes
- Multiple elicitation techniques complement each other (observation caught what interviews missed)
- Analysis discovered gaps (3 disposal rule combinations) that elicitation alone missed
- Validation caught 42 defects before development, saving an estimated 252 person-hours
