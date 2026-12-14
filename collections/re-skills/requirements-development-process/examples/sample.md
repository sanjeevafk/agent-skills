# Requirements Development Process Example: ChemTrack Release 1

## Context
The university's Environment, Health & Safety (EHS) office is sponsoring a new chemical inventory management system — ChemTrack. The current spreadsheet-based tracking is error-prone, cannot generate compliance reports, and has caused two EPA audit findings in the past year. The project team consists of a BA/Scrum Master (Mark Torres), a Product Owner (Dr. Sarah Chen, Lab Director), a Lead Developer (Priya Patel), a QA Lead (Tom Wright), and an EHS domain expert (Dr. James Lee).

This example traces ChemTrack Release 1 through all six phases of the requirements development process.

---

## Phase 1: Establish Foundation (Week 1-2)

### Activity 1.1: Vision and Scope Document

**Using `skills/vision-and-scope/SKILL.md`:**

**Business Objectives:**

| ID | Objective | Success Metric | Timeframe |
|----|-----------|---------------|-----------|
| BO-1 | Eliminate EPA audit findings related to chemical tracking | Zero findings in next annual audit | 12 months |
| BO-2 | Reduce expired chemical waste by 50% | Waste disposal cost drops from $48K to $24K/year | 18 months |
| BO-3 | Cut compliance report preparation from 2 days to 10 minutes | Time-to-report measured by EHS officer | 6 months post-launch |

**Vision Statement:**
For university laboratory managers and technicians who need to track hazardous chemical inventory, ensure regulatory compliance, and reduce expired chemical waste, ChemTrack is a web-based inventory management application that provides real-time stock visibility, automated expiration alerts, and one-click compliance reporting, unlike the current spreadsheet-based process, which is error-prone and cannot generate audit-ready reports.

**Scope Boundaries:**

| In Scope (Release 1) | Out of Scope (Release 1) |
|-----------------------|--------------------------|
| Chemical CRUD operations | Barcode scanning |
| Expiration alerting | Procurement integration |
| Basic compliance reporting | Multi-campus support |
| SSO login via university IdP | Mobile application |
| Single-campus deployment | Chemical disposal workflow |

**Decision Rationale:** Release 1 scope is the minimum set that replaces the spreadsheet and satisfies the upcoming EPA audit (3 months away). Barcode scanning and procurement integration are deferred to Release 2.

### Activity 1.2: Stakeholder Analysis

**Using `skills/stakeholder-analysis/SKILL.md`:**

| Stakeholder Class | Representative | Interest | Influence | Requirements Authority |
|-------------------|---------------|----------|-----------|----------------------|
| Lab Technician (primary user) | Prof. Rodriguez | Quick chemical logging, fewer errors | Medium | Approves usability requirements |
| EHS Officer (key stakeholder) | Dr. James Lee | Compliance reports, audit readiness | High | Approves compliance requirements |
| Lab Director (sponsor) | Dr. Sarah Chen | Waste reduction, cost savings, ROI | High | Final approval on all requirements |
| IT Operations | Kevin Park | Deployment, maintenance, SSO integration | Medium | Approves technical constraints |
| University Provost (executive) | Dean Morrison | Regulatory compliance, risk reduction | High (indirect) | Informed only — delegates to Dr. Chen |

**Communication Plan:**
- Dr. Chen: Weekly 1:1 with BA; attends all sprint reviews
- Dr. Lee: Bi-weekly domain sessions; reviews all compliance requirements
- Prof. Rodriguez: Sprint reviews + 2 usability feedback sessions
- Kevin Park: Monthly architecture check-in; reviews all infrastructure requirements

### Activity 1.3: Context Diagram

**Using `skills/context-diagram/SKILL.md`:**

```
                    +------------------+
                    | University SSO   |
                    | (SAML IdP)       |
                    +--------+---------+
                             |
                    Auth tokens, user roles
                             |
+------------------+         v          +------------------+
| Lab Technician   |<----> +-------+ <---->| EHS Officer     |
| - register chem  |       |       |       | - run reports   |
| - update qty     |       | Chem  |       | - view alerts   |
| - view inventory |       | Track |       +------------------+
+------------------+       |       |
                           +---+---+       +------------------+
+------------------+           ^           | PubChem API      |
| Lab Director     |<--------->|           | (CAS validation) |
| - view dashboard |           +---------->+------------------+
| - config alerts  |           |
+------------------+           v
                    +------------------+
                    | Email System     |
                    | (SMTP gateway)   |
                    +------------------+
```

**External Entities and Data Flows Identified:**
1. Lab Technician → ChemTrack: Chemical data (name, CAS#, quantity, location)
2. ChemTrack → Lab Technician: Inventory views, expiration alerts
3. EHS Officer → ChemTrack: Report parameters (date range, lab, hazard class)
4. ChemTrack → EHS Officer: Compliance reports, alert summaries
5. Lab Director → ChemTrack: Alert threshold configuration
6. ChemTrack → Lab Director: Dashboard data, waste metrics
7. University SSO ↔ ChemTrack: SAML assertions, user roles
8. ChemTrack → PubChem API: CAS number validation requests
9. PubChem API → ChemTrack: Chemical name, hazard data
10. ChemTrack → Email System: Alert notifications

### Activity 1.4: Requirements Infrastructure

- **Tool:** Requirements tracked in a shared repository with unique IDs
- **ID Convention:** REQ-{category}-{number} (e.g., REQ-FR-101, REQ-NFR-201, REQ-BR-301)
- **Attributes per requirement:** ID, Title, Description, Type, Priority, Source, Status, Rationale, Acceptance Criteria
- **Baseline process:** CCB approval required for baseline changes (see `skills/change-control-process/SKILL.md`)

### Phase 1 Decision Point

- [x] Vision and Scope approved by Dr. Chen (signed off Week 1, Day 4)
- [x] All 5 stakeholder classes identified and analyzed
- [x] System boundary defined — 5 external entities, 10 data flows
- [x] Requirements infrastructure ready — ID convention, attribute schema, repository set up

**Result:** Foundation complete. Proceed to Phase 2.

---

## Phase 2: Elicit Requirements (Week 2-5)

### Activity 2.1: Elicitation Strategy

**Using `skills/elicitation-technique-selector/SKILL.md`:**

| Stakeholder | Technique | Rationale |
|-------------|-----------|-----------|
| Dr. Chen (Sponsor) | Interview | 1:1 deep dive on business objectives, success metrics |
| Dr. Lee (EHS) | Interview + Document Analysis | Domain expertise + existing EPA regulations |
| Prof. Rodriguez (Technician) | Observation + Interview | See current workflow before asking questions |
| All Lab Technicians (12 people) | Questionnaire | Too many for individual interviews; validate findings at scale |
| Cross-functional group | Requirements Workshop | Resolve conflicting priorities between labs and EHS |

### Activity 2.2: Stakeholder Interviews (Selected Highlights)

**Interview: Dr. James Lee (EHS Officer), Week 2**

Key findings:
- EPA requires monthly chemical disposition reports by hazard class
- OSHA requires Safety Data Sheet (SDS) accessibility within 30 seconds for any chemical on-site
- Current spreadsheet cannot generate reports by hazard class — EHS officer manually categorizes
- Audit trail needed: who registered what chemical, who updated quantities, when

**Interview: Prof. Rodriguez (Lab Technician), Week 3**

Key findings:
- Technicians register 50+ chemicals per month per lab
- Biggest pain point: typing CAS numbers (12+ digits, error-prone)
- Wants to see "chemicals near me" — location-based inventory view
- Expiration alerts should go to the person who registered the chemical, not the lab director

### Activity 2.3: Observation (Week 3)

**Using `skills/observation-analysis/SKILL.md`:**

Observed Prof. Rodriguez registering 8 chemicals over 45 minutes:

| Observation | Implication |
|-------------|-------------|
| Technician looks up CAS number on PubChem website, then types it into spreadsheet | Auto-validation against PubChem would eliminate manual lookup |
| Technician checks neighboring shelf to verify storage location code | System should present valid locations from a known list, not free text |
| Technician skips expiration date for 3 of 8 chemicals ("I'll add it later") | System should require expiration date or explicit "no expiration" flag |
| Technician writes disposal notes in a separate paper log | Disposal tracking should be integrated into the system |

### Activity 2.4: Questionnaire (Week 4)

**Using `skills/questionnaire-design/SKILL.md`:**

Distributed to all 12 lab technicians across 4 labs. 10 responses received (83% response rate).

Key quantitative findings:
- Average time to register one chemical: 4.2 minutes (range: 2-8 minutes)
- 92% want automated expiration alerts (email preferred by 70%, in-app by 30%)
- 80% report making CAS number entry errors "sometimes" or "often"
- Top 3 desired features: (1) Expiration alerts, (2) Search by chemical name, (3) Location-based view

### Activity 2.5: Requirements Workshop (Week 5)

**Using `skills/requirements-elicitation-workshop/SKILL.md`:**

**Participants:** Dr. Chen, Dr. Lee, Prof. Rodriguez, Priya Patel, Mark Torres (facilitator)

**Conflicts Resolved:**
1. **Alert recipients:** Dr. Chen wanted alerts to go to lab directors. Technicians wanted alerts to go to the registering technician. Resolution: Alerts go to the registering technician with a CC to the lab director. Configurable per lab.
2. **Hazard class source:** Dr. Lee wanted manual hazard class entry for accuracy. Technicians wanted auto-population from PubChem. Resolution: Auto-populate from PubChem, but allow EHS officer to override.
3. **Report granularity:** Dr. Lee needs reports by lab, by hazard class, and by date range. Dr. Chen needs summary dashboard across all labs. Resolution: Both views needed — detailed for EHS, summary for management.

### Phase 2 Decision Point

- [x] All 5 stakeholder classes consulted (interviews, observation, questionnaire, workshop)
- [x] All 4 epic areas have requirements coverage (Registration, Expiration, Compliance, Auth)
- [x] No known stakeholder groups missed
- [x] 3 conflicts identified and resolved in workshop

**Result:** Sufficient elicitation for Release 1 scope. Proceed to Phase 3 (continue eliciting for edge cases during analysis).

---

## Phase 3: Analyze and Model (Week 4-7, overlapping with Phase 2)

### Activity 3.1: Use Cases

**Using `skills/use-case/SKILL.md`:**

**UC-1: Register New Chemical** (fully specified)

| Element | Description |
|---------|-------------|
| Actor | Lab Technician |
| Trigger | Technician receives a new chemical shipment |
| Precondition | Technician is authenticated and authorized for their lab |
| Normal Flow | 1. Technician selects "Register Chemical" 2. System presents registration form 3. Technician enters chemical name and CAS number 4. System validates CAS number against PubChem 5. System auto-populates hazard class and GHS pictogram 6. Technician enters quantity, unit, storage location, expiration date 7. System validates all fields 8. System saves the chemical record with creator and timestamp 9. System confirms registration and displays updated inventory |
| Alternative Flow 4a | CAS number not found in PubChem → System warns technician; allows manual entry with "Unverified" flag |
| Alternative Flow 6a | Technician selects "No Expiration" → System records chemical with null expiration; excluded from expiration alerts |
| Exception Flow 7a | Duplicate CAS + Location detected → System warns "This chemical already exists at this location. Update quantity instead?" |
| Postcondition | Chemical record exists in inventory with all required fields |
| Business Rules | BR-101, BR-102, BR-103 |

Additional use cases specified: UC-2 (Edit Chemical), UC-3 (View Inventory), UC-4 (Generate Compliance Report), UC-5 (Configure Alert Threshold), UC-6 (Dispose Chemical)

### Activity 3.2: Process Modeling

**Using `skills/process-modeling/SKILL.md`:**

**Chemical Registration Process (Future State):**

```
[Receive Shipment] → [Open Registration Form] → [Enter Name + CAS]
    → [System Validates CAS via PubChem]
        → {Valid?}
            YES → [Auto-populate Hazard Info] → [Enter Qty, Location, Expiry]
                → [System Validates All Fields]
                    → {Valid?}
                        YES → [Save Record] → [Show Confirmation]
                        NO  → [Show Errors] → [Correct Fields] → (loop)
            NO  → [Warn: Unverified] → [Manual Entry Option]
                → [Enter Qty, Location, Expiry] → ...
```

### Activity 3.3: Data Modeling

**Using `skills/data-modeling/SKILL.md`:**

**Core Entities:**

```
[Chemical]──────1:N──────[QuantityChange]
    │                         │
    │ CAS_number (UK)         │ changed_by (FK→User)
    │ name                    │ old_quantity
    │ hazard_class            │ new_quantity
    │ ghs_pictogram           │ change_date
    │ created_by (FK→User)    │ reason
    │ created_at              │
    │                         │
    ├──────N:1──────[StorageLocation]
    │                   │ room_code
    │                   │ building
    │                   │ lab_name
    │
    ├──────N:1──────[User]
    │                   │ university_id
    │                   │ name
    │                   │ role
    │                   │ lab_id (FK)
    │
    └──────0:N──────[DisposalRecord]
                        │ disposal_date
                        │ disposal_method
                        │ disposed_by (FK→User)
                        │ notes
```

### Activity 3.4: State Modeling

**Using `skills/state-modeling/SKILL.md`:**

**Chemical Lifecycle:**

```
                              ┌──────────────────────┐
                              │                      │
[Registered] ──time passes──> [Alert Sent] ──used──> [Consumed]
     │                            │
     │                            │ ──expiry passed──> [Expired]
     │                                                    │
     │                                                    │ ──disposed──> [Disposed]
     │                                                    │
     ├──────────used────────────────────────────────> [Consumed]
     │
     └──────────disposed───────────────────────────> [Disposed]
```

**States revealed by modeling that weren't in original elicitation:**
- "Alert Sent" state — needed to prevent duplicate alerts
- "Consumed" vs. "Disposed" — different endpoints with different audit implications
- Transition from "Registered" directly to "Disposed" — chemical may be disposed before expiration

### Activity 3.5: Decision Logic

**Using `skills/decision-table/SKILL.md`:**

**Alert Escalation Logic:**

| Days Before Expiry | Chemical Hazard Level | Alert Recipient | Alert Frequency |
|--------------------|-----------------------|-----------------|-----------------|
| ≤ 30 | Any | Registering technician | Weekly |
| ≤ 14 | High | Technician + Lab Director + EHS | Daily |
| ≤ 14 | Low/Medium | Technician + Lab Director | Every 3 days |
| ≤ 7 | Any | Technician + Lab Director + EHS | Daily |
| 0 (expired) | Any | Lab Director + EHS | Daily until disposed |

### Activity 3.6: Quality Attributes

**Using `skills/quality-attribute/SKILL.md`:**

| ID | Attribute | Scale | Goal | Stretch | Fail |
|----|-----------|-------|------|---------|------|
| QA-1 | Response Time | Seconds to render page | 2s | 1s | > 5s |
| QA-2 | Availability | % uptime during business hours (7am-7pm) | 99.5% | 99.9% | < 99% |
| QA-3 | CAS Validation Speed | Seconds to validate via PubChem | 3s | 1s | > 10s |
| QA-4 | Report Generation | Seconds to generate monthly compliance report | 30s | 10s | > 120s |
| QA-5 | Concurrent Users | Simultaneous active users supported | 50 | 100 | < 20 |
| QA-6 | SDS Access Time | Seconds from search to SDS display | 5s | 2s | > 30s (OSHA violation) |

### Phase 3 Decision Point

- [x] 6 use cases documented (covering all Release 1 features)
- [x] Registration process modeled (current-state and future-state)
- [x] Data model covers 5 entities with relationships and cardinality
- [x] Chemical lifecycle state model created — revealed 3 previously undiscovered states/transitions
- [x] Alert escalation logic captured in decision table
- [x] 6 quality attributes specified with Planguage scales, goals, and fail thresholds

**Result:** Analysis sufficient. Proceed to Phase 4.

---

## Phase 4: Specify Requirements (Week 6-8)

### Activity 4.1: SRS Document Structure

**Using `skills/srs-document/SKILL.md`:**

**SRS Table of Contents:**
1. Introduction (purpose, scope, definitions, references)
2. Overall Description (product perspective, user classes, operating environment, constraints)
3. External Interface Requirements (user interfaces, hardware, software, communication)
4. Functional Requirements
   - 4.1 Chemical Registration (REQ-FR-101 through REQ-FR-112)
   - 4.2 Chemical Editing (REQ-FR-201 through REQ-FR-208)
   - 4.3 Inventory Viewing (REQ-FR-301 through REQ-FR-310)
   - 4.4 Expiration Management (REQ-FR-401 through REQ-FR-415)
   - 4.5 Compliance Reporting (REQ-FR-501 through REQ-FR-509)
   - 4.6 User Authentication (REQ-FR-601 through REQ-FR-605)
5. Nonfunctional Requirements (REQ-NFR-001 through REQ-NFR-012)
6. Data Dictionary
7. Appendices (context diagram, state models, decision tables)

**Total:** 42 functional requirements + 12 nonfunctional requirements = 54 requirements

### Activity 4.2: Sample Requirements (Selected)

**Using `skills/writing-requirements/SKILL.md`:**

**REQ-FR-101: Register Chemical with CAS Validation**
When a lab technician submits a chemical registration form with a CAS number, the system shall validate the CAS number against the PubChem API and auto-populate the chemical name, hazard class, and GHS pictogram from the PubChem response.

- **Priority:** Must Have
- **Source:** Dr. Lee (interview, Week 2), Prof. Rodriguez (observation, Week 3)
- **Rationale:** Eliminates manual CAS lookup and reduces data entry errors (observed in 80% of technicians per questionnaire)
- **Acceptance Criteria:** See AC-101

**REQ-FR-402: Send Expiration Alert Email**
When a chemical's expiration date is within the configured alert threshold (default: 30 days), the system shall send an email alert to the registering technician with the chemical name, CAS number, location, expiration date, and days remaining.

- **Priority:** Must Have
- **Source:** Questionnaire (92% of technicians requested), Workshop conflict resolution (Week 5)
- **Rationale:** BO-2 (reduce expired waste by 50%)
- **Acceptance Criteria:** See AC-402

**REQ-NFR-006: SDS Access Time**
Under normal operating conditions with up to 50 concurrent users, the system shall display the Safety Data Sheet for any chemical within 5 seconds of the user initiating a search.

- **Priority:** Must Have
- **Source:** Dr. Lee (OSHA 29 CFR 1910.1200 requires "immediate" SDS access)
- **Rationale:** OSHA compliance — failure threshold is 30 seconds (QA-6)
- **Acceptance Criteria:** 95th percentile response time ≤ 5 seconds measured over 1 month

### Activity 4.3: Data Dictionary (Selected Entries)

**Using `skills/data-dictionary/SKILL.md`:**

| Element | Type | Format | Valid Values | Constraints | Source |
|---------|------|--------|-------------|-------------|--------|
| CAS_number | String | NNNNN-NN-N (up to 10 digits with hyphens) | Valid CAS registry numbers | Validated against PubChem; unique per chemical | PubChem API |
| hazard_class | Enum | String | {Flammable, Oxidizer, Corrosive, Toxic, Irritant, Health Hazard, Environmental Hazard, Compressed Gas, Explosive} | GHS classification; one or more per chemical | PubChem API or EHS manual entry |
| quantity | Decimal | NNN.NN | > 0 | Must be positive; updated on every use/addition | Lab Technician input |
| unit | Enum | String | {mL, L, g, kg, oz, lb} | Must pair logically with chemical state | Lab Technician selection |
| storage_location_id | Foreign Key | String | Valid room codes from university room database | Must reference active lab room | University Facilities API |
| expiration_date | Date | YYYY-MM-DD | Any future date, or NULL | NULL requires explicit "No Expiration" flag | Lab Technician or manufacturer label |

### Activity 4.4: Acceptance Criteria (Selected)

**Using `skills/acceptance-criteria/SKILL.md`:**

**AC-101: Register Chemical with CAS Validation**

| # | Given | When | Then |
|---|-------|------|------|
| 1 | I am logged in as a lab technician | I submit a registration form with CAS number "7732-18-5" | The system auto-populates: Name="Water", Hazard Class="None", saves the record, and shows confirmation within 3 seconds |
| 2 | I am logged in as a lab technician | I submit a registration form with CAS number "0000-00-0" (invalid) | The system displays "CAS number not found in PubChem" and allows manual entry with "Unverified" flag |
| 3 | I am logged in as a lab technician | I submit a registration form with CAS "7664-39-3" and location "Room 201" where this CAS already exists | The system warns "This chemical already exists at this location. Update quantity instead?" |
| 4 | I am logged in as a lab technician | I submit a registration form with quantity = 0 | The system displays "Quantity must be positive" |
| 5 | PubChem API is unavailable | I submit a registration form with any CAS number | The system displays "Validation service unavailable — you may enter details manually" with "Unverified" flag |

### Activity 4.5: Self-Review

**Using `skills/specification-review-checklist/SKILL.md`:**

| Check | Result | Notes |
|-------|--------|-------|
| Every requirement has a unique ID | Pass | REQ-FR-101 through REQ-FR-605, REQ-NFR-001 through REQ-NFR-012 |
| No requirement uses vague terms (adequate, user-friendly, etc.) | Pass | Reviewed all 54 requirements; replaced "quickly" with "within 2 seconds" in REQ-NFR-001 |
| Every functional requirement has acceptance criteria | Pass | AC-101 through AC-605 |
| All TBDs resolved | 2 remaining | TBD-1: Exact PubChem API rate limit (Kevin Park investigating). TBD-2: University room database API endpoint (awaiting IT). |
| Data dictionary covers all data elements in requirements | Pass | 24 data elements defined |
| No contradictions between requirements | Pass | Cross-referenced alert recipient logic (REQ-FR-402 consistent with decision table) |
| Traceability to business objectives | Pass | All requirements trace to BO-1, BO-2, or BO-3 |

### Phase 4 Decision Point

- [x] SRS follows standard template (7 sections)
- [x] All 54 requirements have unique IDs
- [x] 2 TBDs remain — flagged with owners and deadlines
- [x] Data dictionary complete (24 elements)
- [x] Acceptance criteria exist for all 42 functional requirements
- [x] Self-review checklist passed (1 issue found and fixed)

**Result:** Specification ready for validation. Proceed to Phase 5.

---

## Phase 5: Validate Requirements (Week 8-9)

### Activity 5.1: Validation Approach

**Using `skills/requirements-review-advisor/SKILL.md`:**

| Validation Activity | Technique | Participants | Duration |
|--------------------|-----------|--------------|---------| 
| SRS Review | Formal walkthrough (not full Fagan — medium project size) | All stakeholders + Dev + QA | 2 sessions, 2 hours each |
| Compliance Requirements | Expert review by Dr. Lee | Dr. Lee + Mark Torres | 1 session, 1 hour |
| Conceptual Testing | Scenario-based testing | QA Lead + BA | 1 day |
| UI Validation | Paper prototype walkthrough | 3 Lab Technicians | Half day |

### Activity 5.2: Formal Walkthrough Results

**Session 1: Functional Requirements (REQ-FR-101 through REQ-FR-415)**

| Defect ID | Requirement | Issue | Severity | Resolution |
|-----------|-------------|-------|----------|------------|
| D-001 | REQ-FR-108 | Missing: What happens when a chemical is transferred between labs? | Major | Added REQ-FR-113: Transfer Chemical Between Labs |
| D-002 | REQ-FR-301 | "Sorted by location" — but what sort order within a location? | Minor | Clarified: alphabetical by chemical name within each location |
| D-003 | REQ-FR-402 | Alert email has no link back to the chemical record in ChemTrack | Minor | Added: alert email includes deep link to chemical detail page |
| D-004 | REQ-FR-501 | Report does not include chemicals with "No Expiration" flag | Major | Clarified: report includes ALL chemicals; "No Expiration" chemicals shown in separate section |

**Session 2: Nonfunctional + External Interfaces (REQ-NFR-001 through REQ-NFR-012)**

| Defect ID | Requirement | Issue | Severity | Resolution |
|-----------|-------------|-------|----------|------------|
| D-005 | REQ-NFR-003 | PubChem API timeout: 3s goal, but no fallback if PubChem is slow | Major | Added: if PubChem response > 3s, allow manual entry with "Validation Pending" status; retry in background |
| D-006 | Missing | No requirement for data backup/recovery | Major | Added REQ-NFR-013: Daily automated backup with 4-hour RPO |

**Walkthrough Metrics:**
- Total defects found: 6
- Major: 4, Minor: 2
- Defect density: 6 / 54 = 11% (within acceptable range for first review)

### Activity 5.3: Conceptual Testing

**Using `skills/requirements-testing/SKILL.md`:**

**Test Scenario: Chemical Expiration Lifecycle**

| Step | Action | Expected Result | Requirement Verified |
|------|--------|-----------------|---------------------|
| 1 | Register chemical with expiration 30 days from today | Chemical saved in "Registered" state | REQ-FR-101 |
| 2 | Wait until 30 days before expiry (= today) | Alert email sent to technician | REQ-FR-402 |
| 3 | Wait until 14 days before expiry, chemical is High hazard | Alert sent to technician + director + EHS, daily | REQ-FR-403 + Decision Table |
| 4 | Chemical expires (expiry date reached) | State changes to "Expired"; daily alerts to director + EHS | REQ-FR-410 |
| 5 | Technician marks chemical as disposed | State changes to "Disposed"; disposal record created | REQ-FR-412 |

**Gaps Found During Testing:**
- No requirement specifies what happens when the technician marks an expired chemical as "still usable" (some chemicals are stable past expiration). Added REQ-FR-414: "Extend Expiration with EHS Approval."

### Activity 5.4: Paper Prototype Walkthrough

**Using `skills/prototyping-strategy/SKILL.md`:**

Tested paper mockups of the registration form and inventory view with 3 lab technicians.

**Findings:**

| Screen | Feedback | Action |
|--------|----------|--------|
| Registration Form | "I need to see hazard pictograms while I'm entering, not after" | Amended REQ-FR-101: Show pictogram preview in real-time as CAS is validated |
| Inventory View | "Can I filter by hazard class? I need to find all flammables for cabinet checks" | Added REQ-FR-311: Filter inventory by hazard class |
| Inventory View | "The location codes mean nothing to me — show building + room name" | Amended REQ-FR-301: Display "Building Name — Room Name" instead of location code |

### Phase 5 Decision Point

- [x] All critical defects resolved (D-001 through D-006 fixed)
- [x] All major defects resolved — 4 major defects, all addressed
- [x] Stakeholders approve: Dr. Chen signed off after Session 2 rework
- [x] Traceability verified: all 58 requirements (54 original + 4 added during validation) trace to BO-1, BO-2, or BO-3

**Result:** Requirements ready for baseline. Proceed to Phase 6.

---

## Phase 6: Iterate and Refine (Week 9+)

### Activity 6.1: Baseline and Handoff

**Baseline Summary:**
- **Total baselined requirements:** 58 (46 functional + 12 nonfunctional)
- **Baseline date:** End of Week 9
- **Approved by:** Dr. Sarah Chen (Product Owner), Dr. James Lee (EHS domain)
- **Handoff to:** `skills/requirements-management-process/SKILL.md` for ongoing change control

**Post-Baseline Governance:**
- All changes go through CCB (see `skills/change-control-process/SKILL.md`)
- BA (Mark Torres) allocated 15% time for developer support and change processing
- Traceability maintained using `skills/requirements-traceability/SKILL.md`

### Activity 6.2: Development Support

During Sprint 1 development, 8 clarification requests received:
- 6 resolved without requirement changes (intent was clear; phrasing needed explanation)
- 2 required minor requirement updates (processed as fast-track CRs)

### Activity 6.3: Process Improvement Retrospective

| What Worked | What to Improve |
|-------------|-----------------|
| Observation revealed 4 insights not covered by interviews | Start observation earlier (Week 1 instead of Week 3) |
| State modeling revealed 3 missing requirements | Apply state modeling to more domain objects, not just chemicals |
| Paper prototypes caught 3 UI issues cheaply | Do prototype validation earlier, in parallel with specification |
| Questionnaire reached all 12 technicians efficiently | Add open-ended questions to capture unexpected needs |
| Workshop resolved 3 stakeholder conflicts in one session | Schedule 2 workshops instead of 1 — first for discovery, second for conflict resolution |

**Metrics Summary:**

| Metric | Value |
|--------|-------|
| Total requirements baselined | 58 |
| Requirements added during validation | 4 (7% growth) |
| Defects found in walkthrough | 6 |
| Defects found in conceptual testing | 1 |
| Defects found in prototype validation | 3 |
| Total validation defects | 10 |
| Defect density | 10 / 54 = 18.5% (pre-validation) |
| Post-validation defect density | TBD (tracked during development) |
| Elapsed time (Phase 1 start to baseline) | 9 weeks |
| BA effort | ~320 hours (8 hours/day × 40 days) |

---

## Key Takeaways

1. **The foundation paid for itself:** The 2-week investment in vision, stakeholders, and context diagram meant every subsequent activity had clear boundaries and known audiences.

2. **Overlapping phases prevented bottlenecks:** Analysis started in Week 4 while elicitation continued through Week 5. Specification started in Week 6 while analysis wrapped up in Week 7. No idle time.

3. **Modeling found hidden requirements:** State modeling revealed 3 missing states/transitions. The decision table for alert escalation revealed a gap in "expired but still usable" handling. These would have been found much more expensively during development or testing.

4. **Validation was high-ROI:** 10 defects found across 3 validation techniques. At an estimated cost of $500/defect to fix in requirements vs. $5,000-$50,000 in production, validation saved $45,000-$495,000 in downstream costs.

5. **Scale appropriately:** ChemTrack is a medium-sized project (~58 requirements). The 9-week timeline aligns with the "7-14 weeks" estimate from the workflow. Larger projects would need more formality; smaller projects could compress further.
