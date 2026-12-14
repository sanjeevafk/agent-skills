# Data Dictionary Example

## Example: ChemTrack Data Dictionary (Excerpt)

```markdown
# Data Dictionary: ChemTrack

**Version:** 1.0
**Date:** 2025-04-01

---

## Primitive Data Elements

### chemical_name
- **Type:** string
- **Format:** 1-200 characters, Unicode
- **Valid Values:** Must match PubChem database entry or be manually
  verified by EHS officer
- **Example:** "Sodium Hydroxide"
- **Notes:** Common name preferred over IUPAC name for usability

### CAS_number
- **Type:** string
- **Format:** NNN-NN-N where N is a digit (e.g., 3 digits, dash, 2 digits,
  dash, 1 check digit)
- **Valid Values:** Must pass CAS check digit algorithm
- **Example:** "1310-73-2" (Sodium Hydroxide)
- **Notes:** Globally unique identifier assigned by Chemical Abstracts Service

### quantity
- **Type:** decimal(10,2)
- **Valid Values:** >= 0
- **Default:** 0
- **Example:** 2.50
- **Notes:** Always paired with quantity_unit

### quantity_unit
- **Type:** enumeration
- **Valid Values:** ["mL" | "L" | "g" | "kg" | "units"]
- **Default:** "mL"

### storage_location
- **Type:** string
- **Format:** Building.Room.Cabinet (e.g., "B3.204.C12")
- **Valid Values:** Must reference existing location in location registry
- **Example:** "B3.204.C12"

### expiration_date
- **Type:** date
- **Format:** ISO 8601 (YYYY-MM-DD)
- **Valid Values:** Must be a future date at time of entry (system warns
  if within 90 days)
- **Example:** "2026-06-15"

### hazard_class
- **Type:** enumeration
- **Valid Values:** see Hazard Class enumeration below

---

## Data Structures

### chemical_record
```
chemical_record = chemical_name + CAS_number + quantity + quantity_unit +
                  storage_location + expiration_date + hazard_class +
                  (SDS_link) + date_added + added_by +
                  (date_last_modified) + (modified_by)
```
- **Description:** A single chemical container in the inventory
- **Used in:** UC-3 (Add Chemical), UC-4 (Search Catalog), UC-7 (Generate Report)

### expiration_alert
```
expiration_alert = alert_id + chemical_record + alert_type +
                   scheduled_date + sent_date + recipient_email +
                   alert_status
```
- **Description:** A notification record for an upcoming chemical expiration
- **Used in:** UC-5 (Generate Expiration Alert)

### compliance_report
```
compliance_report = report_id + report_type + generated_date +
                    generated_by + reporting_period +
                    1{chemical_record}50000 + regulatory_format
```
- **Description:** A regulatory compliance report covering a time period
- **Used in:** UC-8 (Generate Compliance Report)

---

## Enumerations

### hazard_class
| Value | Display Label | Description |
|-------|--------------|-------------|
| FLAM | Flammable | Flash point below 100F |
| CORR | Corrosive | Causes visible destruction of skin tissue |
| TOXI | Toxic | Harmful if ingested, inhaled, or absorbed |
| OXID | Oxidizer | May cause or intensify fire |
| REAC | Reactive | Unstable, may react violently |
| NONE | Non-hazardous | No special handling required |

### alert_status
| Value | Display Label | Description |
|-------|--------------|-------------|
| PEND | Pending | Alert scheduled but not yet sent |
| SENT | Sent | Alert email delivered successfully |
| FAIL | Failed | Alert delivery failed (retry queued) |
| ACKD | Acknowledged | Recipient confirmed receipt |

---

## CRUD Matrix

|                        | chemical_record | expiration_alert | compliance_report | user_account |
|------------------------|----------------|-----------------|-------------------|-------------|
| Add Chemical (UC-3)    | C              |                 |                   |             |
| Search Catalog (UC-4)  | R              |                 |                   |             |
| Update Chemical (UC-6) | U              |                 |                   |             |
| Dispose Chemical (UC-9)| D              | D               |                   |             |
| Generate Alert (UC-5)  | R              | C               |                   |             |
| Acknowledge Alert      |                | U               |                   |             |
| Generate Report (UC-8) | R              | R               | C                 |             |
| View Report            |                |                 | R                 |             |
| Manage Users           |                |                 |                   | CRUD        |

### CRUD Analysis Findings
- **compliance_report** has no Update or Delete -- reports are immutable once
  generated (regulatory requirement). This is correct.
- **expiration_alert** has no explicit Read-only function listed -- alerts are
  read as part of report generation. Consider adding an "Alert History" view
  (potential missing requirement).
```

**Why this works:**
- Primitives have precise formats and valid value constraints
- Structures use formal notation to show composition
- Enumerations are explicit (no ambiguous "status" field)
- CRUD matrix reveals a potential missing requirement (Alert History view)
- Comments explain design decisions (reports are immutable)
