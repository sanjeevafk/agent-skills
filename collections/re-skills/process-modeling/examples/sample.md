# Process Model Examples

## Example 1: ChemTrack Chemical Intake Process (Swim-Lane)

```markdown
# Process Model: Chemical Shipment Intake

**Process ID:** PM-001
**Status:** Reviewed
**Author:** Alex Rivera
**Date:** 2024-02-10

## Actors (Swimlanes)

| Lane | Actor / Role | Responsibility |
|------|-------------|----------------|
| 1 | Lab Technician | Receives shipment, inspects, enters data |
| 2 | ChemTrack System | Validates data, checks duplicates, notifies |
| 3 | Safety Officer | Reviews and approves hazardous chemicals |

## Trigger
Chemical shipment arrives at the lab receiving area.

## Process Flow -- Normal

| Step | Swimlane | Action | Output |
|------|----------|--------|--------|
| 1 | Lab Technician | Receive shipment and inspect packaging | Inspection passed |
| 2 | Lab Technician | Enter chemical name, CAS number, quantity, location, expiration | Form populated |
| 3 | ChemTrack System | Validate CAS number against PubChem | Validation result |
| D1 | ChemTrack System | DECISION: CAS valid? | Yes --> Step 4, No --> E1 |
| 4 | ChemTrack System | Check for duplicate chemical in inventory | Duplicate check |
| D2 | ChemTrack System | DECISION: Duplicate found? | Yes --> A1, No --> Step 5 |
| 5 | ChemTrack System | Assign inventory ID and save record | Record saved |
| D3 | ChemTrack System | DECISION: Hazardous? | Yes --> Step 6, No --> Step 8 |
| 6 | ChemTrack System | Notify Safety Officer | Email sent |
| 7 | Safety Officer | Review and approve hazard classification | Approval recorded |
| 8 | ChemTrack System | Set status to "Active" | Complete |

## Alternative Flow: Duplicate Found (at D2)

| Step | Swimlane | Action |
|------|----------|--------|
| A1 | ChemTrack System | Display duplicate warning |
| A2 | Lab Technician | Choose "Update Existing" or "Create New" |

## Exception: Invalid CAS (at D1)

| Step | Swimlane | Action |
|------|----------|--------|
| E1 | ChemTrack System | Display "Invalid CAS Number" error |
| E2 | Lab Technician | Correct CAS or save with "Unverified" status |

## Handoffs

| From | To | What | At Step |
|------|----|------|---------|
| Lab Technician | ChemTrack System | Chemical data | Step 2 to 3 |
| ChemTrack System | Safety Officer | Hazard notification | Step 6 |
| Safety Officer | ChemTrack System | Approval decision | Step 7 to 8 |

## Derived Requirements

| Req ID | Requirement Statement | Source |
|--------|----------------------|--------|
| CT.INV.001 | Provide entry form for name, CAS, quantity, location, expiration | Step 2 |
| CT.INV.003 | Validate CAS number against PubChem within 3 seconds | Step 3 |
| CT.INV.007 | Allow saving with "Unverified" status if CAS invalid | Exception E2 |
| CT.INV.013 | Detect and warn about duplicate chemicals by CAS number | Step 4, D2 |
| CT.WF.001 | Notify Safety Officer when hazardous chemical is added | Handoff Step 6 |
| CT.SEC.010 | Only Safety Officer role can approve hazard classifications | Swimlane 3 |
```

**Why this works:**
- Clear swimlane assignments show who does what
- Three decision points with all branches defined
- Exception path provides graceful degradation
- Seven requirements derived from a single process model

---

## Example 2: Weak Process Model (Anti-Pattern)

```markdown
| Step | Action |
|------|--------|
| 1 | Technician selects chemical for disposal |
| 2 | System generates disposal form |
| 3 | Safety Officer approves |
| 4 | Technician disposes of chemical |
| 5 | System updates inventory |
```

**Why this fails:**
- No swimlanes -- unclear responsibilities
- No decisions -- what if Safety Officer rejects?
- No exception handling
- No handoffs identified
- No derived requirements
