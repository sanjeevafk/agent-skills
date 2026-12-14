# Agile Requirements Process Example: ChemTrack Sprint-Based RE

## Context
The ChemTrack chemical inventory management system is being developed using Scrum with 2-week sprints. The university lab management office is the sponsor. The team: 1 Product Owner (Dr. Sarah Chen, Lab Director), 1 BA/Scrum Master, 3 developers, 1 QA.

---

## Phase 1: Initial Vision (Sprint 0, Week 1)

### Lightweight Vision Statement

**For** university laboratory managers and technicians
**who** need to track hazardous chemical inventory, ensure regulatory compliance, and reduce expired chemical waste,
**the** ChemTrack system
**is a** web-based inventory management application
**that** provides real-time stock visibility, automated expiration alerts, and one-click compliance reporting,
**unlike** the current spreadsheet-based tracking process,
**our product** eliminates manual data entry errors and ensures continuous EPA/OSHA compliance without dedicated compliance staff.

### Initial Persona Sketches

| Persona | Goals | Pain Points |
|---------|-------|------------|
| Lab Technician (primary) | Log chemicals quickly, get expiration alerts | Current spreadsheet is slow and error-prone |
| EHS Officer (key stakeholder) | Generate compliance reports on demand | Manual report assembly takes 2+ days |
| Lab Director (sponsor) | Reduce expired chemical waste by 50% | No visibility into inventory across labs |

### Scope Boundaries (Lightweight)

**In scope (Release 1):** Chemical CRUD, expiration alerting, basic compliance reporting, SSO login
**Out of scope (Release 1):** Barcode scanning, procurement integration, multi-campus support
**Decision rationale:** Release 1 focuses on the minimum set that replaces the spreadsheet and satisfies the upcoming EPA audit (3 months away).

---

## Phase 2: Backlog Seeding (Sprint 0, Week 2)

### Epic Identification

| Epic | Business Objective | T-shirt Size |
|------|-------------------|-------------|
| E-1: Chemical Registration | Replace spreadsheet for adding/editing chemicals | L |
| E-2: Expiration Management | Automated alerts to reduce expired waste | M |
| E-3: Compliance Reporting | One-click EPA/OSHA reports | M |
| E-4: User Authentication | SSO integration with university identity | S |

### Initial User Stories (from E-1: Chemical Registration)

```markdown
### US-101: Register New Chemical
- **As a** lab technician
- **I want to** register a new chemical by entering its name, CAS number, quantity, and storage location
- **so that** the inventory is accurate and the chemical can be tracked for compliance

#### Acceptance Criteria:
- Given I am logged in and on the registration page
- When I submit a chemical with valid CAS number, name, quantity, and location
- Then the chemical appears in my lab's inventory within 1 second

### US-102: Validate CAS Number
- **As a** lab technician
- **I want to** have my CAS number validated against PubChem during registration
- **so that** I cannot accidentally register chemicals with incorrect identifiers

### US-103: Edit Chemical Record
- **As a** lab technician
- **I want to** update the quantity or location of an existing chemical
- **so that** the inventory reflects current reality after I move or use chemicals

### US-104: View Lab Inventory
- **As a** lab technician
- **I want to** see all chemicals in my lab sorted by location
- **so that** I can quickly find what I need and spot gaps
```

### INVEST Check (US-101)

| Criterion | Assessment | Pass? |
|-----------|-----------|-------|
| Independent | Can be developed without US-102 (validation can be added later) | Yes |
| Negotiable | CAS number could be optional in first iteration | Yes |
| Valuable | Directly replaces spreadsheet entry — core value | Yes |
| Estimable | Team estimated 5 story points | Yes |
| Small | Single registration form — fits in one sprint | Yes |
| Testable | AC is concrete: submit → appears in inventory | Yes |

---

## Phase 3: Sprint 1 Planning

### Story Selection for Sprint 1

**Sprint Goal:** Lab technicians can register and view chemicals (core CRUD).

| Story | Points | Priority | Rationale |
|-------|--------|----------|-----------|
| US-101: Register New Chemical | 5 | Must | Core value proposition |
| US-103: Edit Chemical Record | 3 | Must | Required for accuracy |
| US-104: View Lab Inventory | 5 | Must | Users need to see what they entered |
| US-401: SSO Login | 3 | Must | Required for all access |
| **Total** | **16** | | **Velocity estimate: 18 pts** |

### Just-in-Time Elaboration (US-101)

Detailed acceptance criteria written during sprint planning:

```markdown
### US-101: Register New Chemical (Elaborated)

#### Acceptance Criteria:
1. Given I am logged in, When I navigate to "Add Chemical," Then I see fields for: Chemical Name, CAS Number, Quantity, Unit, Storage Location, Expiration Date, Hazard Class
2. Given I enter a valid CAS number, When I submit, Then the chemical is saved and appears in my lab inventory
3. Given I leave Chemical Name blank, When I submit, Then I see error "Chemical Name is required"
4. Given I enter quantity ≤ 0, When I submit, Then I see error "Quantity must be positive"
5. Given I submit successfully, Then the system records my username and timestamp as the creator

#### Business Rules:
- BR-101: Every chemical must have a CAS number or an explicit "No CAS" flag
- BR-102: Storage location must reference a valid lab room from the university room database

#### Data Needs:
- Chemical entity: name, CAS_number, quantity, unit, storage_location_id, expiration_date, hazard_class, created_by, created_at
```

---

## Phase 4: Just-in-Time Elaboration (Sprint 2 Preparation)

### Upcoming: Expiration Management (E-2)

During Sprint 1, the BA elaborates Sprint 2 stories while developers build Sprint 1:

```markdown
### US-201: Set Expiration Alert Threshold
- **As a** lab director
- **I want to** configure how many days before expiration an alert is sent (default: 30 days)
- **so that** labs have enough time to use or dispose of expiring chemicals

### US-202: Receive Expiration Alert
- **As a** lab technician
- **I want to** receive an email alert when a chemical in my lab is approaching expiration
- **so that** I can use it, dispose of it, or request a replacement before it expires

### US-203: View Expiring Chemicals Dashboard
- **As an** EHS officer
- **I want to** see a dashboard of all chemicals expiring within 30/60/90 days across all labs
- **so that** I can prioritize disposal actions and ensure compliance
```

### Analysis Model (Just Enough)

For the expiration alerting logic, a state-transition diagram is needed:

```
[Active] --expiration_within_threshold--> [Alert Sent]
[Alert Sent] --chemical_used--> [Consumed]
[Alert Sent] --expiration_date_passed--> [Expired]
[Expired] --disposed--> [Disposed]
[Active] --disposed--> [Disposed]
```

This model was created using `skills/state-modeling/SKILL.md` — it revealed the "Expired" state and "disposed" transitions that weren't in the original stories. Added:

```markdown
### US-204: Mark Chemical as Disposed
- **As a** lab technician  
- **I want to** mark an expired or unused chemical as disposed with a disposal method and date
- **so that** the EHS officer has an audit trail for compliance reporting
```

---

## Phase 5: Continuous Validation

### Sprint 1 Review (Validation)

**Attendees:** Dr. Chen (PO), EHS Officer, 2 Lab Technicians, Dev Team

**Demo Results:**
- US-101 (Register): Accepted. Dr. Chen requested adding hazard pictogram display — added to backlog as US-105.
- US-103 (Edit): Accepted. Minor UI feedback — technician suggested quantity change should show previous value. Added US-106.
- US-104 (View): Accepted with change — sort by expiration date, not location. Story updated.
- US-401 (SSO Login): Accepted.

**New Requirements Discovered During Review:**
- US-105: Display GHS hazard pictogram on chemical record (Could Have — Sprint 4+)
- US-106: Show quantity change history on edit (Should Have — Sprint 3)

**Velocity Actual:** 16 points (matches estimate — good calibration)

### Sprint 1 Retrospective (Process Improvement)

| What worked | What to improve |
|-------------|----------------|
| JIT elaboration kept stories fresh | Need to discover business rules earlier — BR-102 (room database) was found during development |
| PO available for daily questions | State modeling for E-2 should happen before sprint planning, not during |
| Acceptance criteria prevented ambiguity | Need a lightweight data dictionary for shared terms (CAS number, hazard class) |

**Action:** Add one "discovery session" in the last 2 days of each sprint to elaborate next sprint's stories with modeling where needed. Reference `skills/analysis-advisor/SKILL.md` to choose appropriate models.

---

## Key Takeaways

**What stayed the same vs. traditional RE:**
- Vision and scope still needed (just lighter)
- Stakeholder identification still critical
- Business rules still need capturing
- Quality attributes still need specifying (added NFRs in Sprint 3 for response time)
- Traceability still maintained (story → acceptance criteria → test case)

**What changed:**
- No upfront SRS — requirements elaborated just-in-time
- User stories replace full use cases for most features
- State modeling used selectively (only for complex behaviors like expiration lifecycle)
- Validation happens every sprint review, not at a formal gate
- Change control happens via backlog grooming, not CCB process
