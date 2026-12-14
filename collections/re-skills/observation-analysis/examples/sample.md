# Observation Session Examples

## Example 1: Complete Observation Record

```markdown
# Observation Session: Chemical Shipment Intake Process

**Observer:** Alex Rivera, Requirements Engineer
**Participant:** Maria Lopez, Lab Technician (3 years experience)
**Date:** 2024-02-03
**Location:** Chemistry Lab A, Building 4, Room 112
**Duration:** 45 minutes (processing 12 chemicals from one shipment)
**Mode:** Passive (first observation of this process)
**Objective:** Understand the end-to-end process for receiving and
  recording new chemicals into inventory.

---

## Observation Log

| Time  | Step | Action | Artifact Used | Notes / Signals |
|-------|------|--------|--------------|----------------|
| 09:10 | 1 | Opens shipping box, removes packing slip | Paper packing slip | Checks chemical count against slip |
| 09:12 | 2 | Visually inspects each bottle for damage | Physical bottles | Checks labels, caps, integrity |
| 09:14 | 3 | Walks to office (60 ft away) | -- | [PAIN] Lab has no computer |
| 09:16 | 4 | Opens inventory spreadsheet | Excel, shared drive | File takes 45 sec to load [DELAY] |
| 09:17 | 5 | Ctrl+F to check if chemical exists | Excel search | [WORKAROUND] No proper search |
| 09:18 | 6 | Types chemical name from packing slip | Excel cell | Copies name exactly as printed |
| 09:19 | 7 | Pauses, walks back to lab | -- | Forgot to note CAS number |
| 09:21 | 8 | Reads CAS number from bottle label | Bottle label | Label is small, hard to read |
| 09:22 | 9 | Walks back to office | -- | Third trip total [PAIN] |
| 09:24 | 10 | Enters CAS number in spreadsheet | Excel cell | No validation -- types manually |
| 09:25 | 11 | Looks up hazard class in SDS binder | Physical SDS binder | [WORKAROUND] Not in spreadsheet |
| 09:28 | 12 | Writes hazard class on sticky note | Sticky note on monitor | [WORKAROUND] No field in spreadsheet |
| 09:29 | 13 | Enters quantity and storage location | Excel cells | Location is free-text, inconsistent |
| 09:30 | 14 | Repeats steps 5-13 for next chemical | -- | ~4 min per chemical average |
| 09:52 | 15 | Emails updated spreadsheet link to safety officer | Email | [HANDOFF] Manual notification |
| 09:55 | -- | Session ends | -- | 12 chemicals processed in 45 min |

## POET Summary

**People:** Lab technician (sole performer for intake). Safety officer
receives notification after completion. Lab manager is not involved in
routine intake.

**Objects:** Paper packing slip, Excel spreadsheet (shared drive),
physical SDS binder, sticky notes, bottle labels, email.

**Environment:** Lab bench has no computer or network access.
Technician must walk to office (60 ft) for data entry. Lab is well-lit
but chemical labels use small fonts. SDS binder is in the lab, not the
office.

**Tasks:** 12 chemicals processed in 45 minutes (~3.75 min each).
Technician made 3 round trips between lab and office.
Estimated 8-10 minutes wasted on walking per shipment.

## Findings

### Workarounds Identified
1. Sticky note for hazard class --> Spreadsheet lacks hazard
   classification field
2. Ctrl+F in spreadsheet to check duplicates --> No proper search
   or duplicate detection
3. Walking to SDS binder for hazard info --> SDS data not integrated
   into inventory system
4. Free-text location entry --> No standardized location codes

### Pain Points Identified
1. Three trips between lab and office per shipment --> No mobile or
   lab-based data entry option (~8 min wasted)
2. Spreadsheet takes 45 seconds to load --> Performance issue with
   shared file (2,000+ rows)
3. CAS number entered manually with no validation --> Error-prone
   (technician mistyped one CAS number, caught it herself)
4. Manual email notification to safety officer --> No automated
   workflow or alert

### Surprises
1. Technician checks for duplicates on every entry (not mentioned in
   interview -- she considers it "obvious")
2. SDS binder is the authoritative source for hazard classification,
   but it is only in the lab, not the office

## Extracted Candidate Requirements

| Req ID | Requirement | Observation Source | Priority |
|--------|------------|-------------------|----------|
| CT.UI.001 | ChemTrack shall provide a mobile-accessible data entry interface for use within the lab | Steps 3, 7, 9 -- walking trips | High |
| CT.INV.003 | ChemTrack shall validate CAS numbers against the PubChem database on entry | Step 10 -- no validation | High |
| CT.INV.012 | Chemical entry form shall include a hazard classification field (GHS categories) | Step 12 -- sticky note workaround | High |
| CT.INV.013 | ChemTrack shall detect and warn when a chemical already exists in inventory | Step 5 -- Ctrl+F workaround | Medium |
| CT.INV.014 | Storage location shall be selected from a predefined list, not free-text | Step 13 -- inconsistent entries | Medium |
| CT.WF.001 | When a new chemical is added, ChemTrack shall notify the safety officer automatically | Step 15 -- manual email | Medium |
```

**Why this works:**
- Timestamped log captures the real sequence and timing
- POET framework covers people, objects, environment, and tasks
- Workarounds are explicitly linked to implied gaps
- Candidate requirements trace to specific observation steps

---

## Example 2: Observation vs. Interview Comparison

```markdown
**What the interview revealed:**
"The shipment intake process is straightforward. I open the box,
check the chemicals, enter them in the spreadsheet. Takes 20 minutes."

**What observation revealed:**
- Process takes 45 minutes (not 20)
- 3 trips between lab and office (not mentioned)
- Duplicate checking via Ctrl+F (not mentioned)
- Hazard class tracked on sticky notes (not mentioned)
- CAS number entered without validation (not mentioned)

**Gap: 6 findings from observation that did not surface in interviews.**
```
