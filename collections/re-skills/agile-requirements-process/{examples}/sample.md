# Agile Requirements Process Example

## Example: ChemTrack Agile Requirements Approach

```markdown
# Agile Requirements Plan: ChemTrack
# Chemical Inventory Management System

**Date:** 2025-03-15
**Product Owner:** Dr. Elena Vasquez (EHS Director)
**BA / Scrum Support:** Sarah Chen
**Sprint Length:** 2 weeks
**Team Size:** 4 developers + 1 QA

---

## Phase 1: Initial Vision (Week 1, 3 days)

### Product Vision Statement
"For university chemistry labs who struggle with manual chemical
tracking, ChemTrack is a web-based inventory system that provides
real-time visibility, automated expiration alerts, and one-click
compliance reporting. Unlike the current spreadsheet approach,
ChemTrack prevents safety incidents and reduces EPA report
generation from 2 days to 10 minutes."

### Personas

**Maria the Lab Technician** -- Age 28, PhD candidate. Daily user for logging chemicals and checking expirations. Goal: fast, mobile-friendly entry.

**Tom the EHS Officer** -- Age 45, 15 years in EHS. Weekly user for compliance reports. Goal: automated, accurate reporting.

**Dr. Zhang the Lab Manager** -- Age 52, manages 3 labs. Weekly user for oversight. Goal: real-time inventory dashboard.

### Epics (Prioritized)
1. Chemical Catalog Management (Must Have)
2. Expiration Alert System (Must Have)
3. Compliance Reporting (Must Have)
4. Chemical Disposal Tracking (Should Have)
5. Dashboard and Analytics (Should Have)
6. Barcode/QR Scanning (Could Have -- Release 2)
7. Purchasing Integration (Won't Have -- Release 2+)

---

## Phase 2: Backlog Seeding (Week 1-2, 4 days)

### Story Map (Simplified)

```
Activities:  Add Chemical | Track Expiry | Generate Report | Dispose Chemical
             --------------|--------------|-----------------|------------------
Tasks:       Register      | View alerts  | Select report   | Record disposal
             Search        | Acknowledge  | Configure params| Approve disposal
             Edit          | Snooze       | Export           |
             Delete        |              |                  |
             --------------|--------------|------------------|----- Release 1 line
Stories:     15 stories    | 6 stories    | 7 stories        | 5 stories
             (detailed)    | (detailed)   | (medium detail)  | (placeholder)
```

### Sample Stories with Acceptance Criteria

**CT-US-001: Register a New Chemical**
As Maria (Lab Technician), I want to register a new chemical in the
inventory so that it is tracked from the moment it arrives in the lab.

Acceptance Criteria:
- Given I am on the Add Chemical screen, When I enter a valid CAS
  number, Then the system auto-fills the chemical name from PubChem
- Given I submit a chemical with all required fields, When the record
  is saved, Then I see a confirmation with the assigned inventory ID
- Given I enter a CAS number that already exists in my lab, When I
  submit, Then the system warns me of the duplicate and asks to
  confirm or cancel
- Given I leave a required field empty, When I submit, Then the
  system highlights the missing fields and does not save

**CT-US-007: View Expiration Alerts**
As Maria (Lab Technician), I want to see which chemicals are expiring
within 30 days so that I can dispose of them before they become a
safety hazard.

Acceptance Criteria:
- Given chemicals exist with expiry dates within 30 days, When I
  open the Alerts dashboard, Then I see a list sorted by soonest first
- Given I acknowledge an alert, When I view the list again, Then
  the alert is marked as "Acknowledged" but still visible

### Initial Backlog Summary
- Total stories: 33
- Sprint-ready (full acceptance criteria): 15 (Sprints 1-3)
- Medium detail (story + rough criteria): 10 (Sprints 4-6)
- Placeholder (epic-level): 8 (Sprints 7+)
- Technical enablers: 3 (SSO integration, PubChem API, database setup)

---

## Phase 3: Sprint Planning (Sprint 1 Example)

### Sprint 1 Backlog
| Story | Points | Acceptance Criteria |
|-------|--------|-------------------|
| CT-US-001: Register chemical | 5 | 4 criteria (above) |
| CT-US-002: Search chemicals | 3 | 3 criteria |
| CT-US-003: View chemical detail | 2 | 2 criteria |
| CT-TECH-001: Database setup | 3 | Schema deployed, seeded |
| CT-TECH-002: SSO integration | 5 | Login/logout works |
| **Total** | **18** | **Velocity target: 18-20** |

### Just-in-Time Elaboration During Sprint 1
- Day 3: Developer asks "What fields are required vs. optional?"
  PO and BA create a field spec (10 min, in story comments)
- Day 5: PubChem API returns multiple matches for some CAS numbers.
  PO decides: show top 3, let user select. Criterion added.
- Day 8: QA asks about max chemical name length. BA adds 200-char limit.

---

## Phase 5: Continuous Validation

### Sprint 1 Review
**Attendees:** Dr. Vasquez (PO), Maria Santos, Tom Rivera, dev team
**Demo:** Chemical registration, search, and detail view with SSO login

**Feedback:**
- Maria: "Can I add chemicals from my phone in the stockroom?"
  -> New story CT-US-015: Mobile-responsive chemical entry (added
  to backlog, prioritized for Sprint 3)
- Tom: "The chemical detail page should show the SDS link."
  -> New acceptance criterion added to CT-US-003 for Sprint 2
- Dr. Vasquez: "This is exactly what I envisioned. Approved."

**Sprint 1 Velocity:** 18 points (all 5 stories accepted)

### Sprint 1 Retrospective (Requirements Focus)
- **What worked:** Acceptance criteria were clear. PO available within 2 hours.
- **What to improve:** Elaborate stories 1 sprint ahead, not during the current sprint.
- **Action:** BA will elaborate Sprint N+1 stories during Sprint N refinement (Wednesdays, 1 hour).

### Requirements Metrics After Sprint 3

| Metric | Value |
|--------|-------|
| Stories completed | 14 / 33 (42%) |
| Stories added since start | 4 (from sprint review feedback) |
| Current backlog size | 23 remaining |
| Average stories per sprint | 4-5 |
| PO availability | 60% (target: 50%+) |
| Stories rejected at review | 1 (Sprint 2, insufficient error handling) |
| Projected completion | Sprint 8 (on track) |
```

**Why this works:**
- Initial vision takes 3 days, not 3 weeks -- enough context without over-specifying
- Story map provides the big picture that a flat backlog cannot
- Acceptance criteria are concrete and testable (Given/When/Then format)
- Just-in-time elaboration handles unknowns as they emerge
- Sprint reviews serve as the primary validation mechanism with real users
- New stories from feedback are welcomed, not treated as scope creep
