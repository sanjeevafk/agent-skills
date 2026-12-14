# Data Modeling (ERD) Example

## Example: ChemTrack Entity-Relationship Diagram

```markdown
# Entity-Relationship Diagram: ChemTrack

**Version:** 1.0
**Date:** 2025-04-01
**Notation:** Crow's Foot

---

## Entities

### Chemical
- **Primary Key:** chemical_id
- **Attributes:** chemical_name, CAS_number, quantity, quantity_unit, expiration_date, date_added, SDS_link (optional)

### StorageLocation
- **Primary Key:** location_id (format: Building.Room.Cabinet)
- **Attributes:** building, room, cabinet, storage_type (Ambient/Refrigerated/Freezer/Ventilated), capacity

### Lab
- **Primary Key:** lab_id
- **Attributes:** lab_name, department

### User
- **Primary Key:** user_id
- **Attributes:** name, email, role (Technician/EHS_Officer/Lab_Director/Admin)

### Experiment
- **Primary Key:** experiment_id
- **Attributes:** title, start_date, end_date (optional), status (Planned/Active/Completed/Cancelled)

### ExpirationAlert (Weak Entity -- depends on Chemical)
- **Primary Key:** alert_id
- **Attributes:** alert_type (30-Day/7-Day/Expired), scheduled_date, sent_date, alert_status

---

## Relationships

### Lab -- Chemical
- **Verb Phrase:** Lab stores Chemical
- **Cardinality:** 1:N
- **Participation:** Lab optional (0..N); Chemical mandatory (exactly 1)

### Chemical -- StorageLocation
- **Verb Phrase:** Chemical is stored in StorageLocation
- **Cardinality:** N:1
- **Participation:** Chemical mandatory (exactly 1); StorageLocation optional (0..N)

### User -- Chemical
- **Verb Phrase:** User manages Chemical
- **Cardinality:** 1:N
- **Participation:** User optional (0..N); Chemical mandatory (exactly 1)
- **Business Rule:** Only users with Technician role can manage chemicals

### Chemical -- Experiment (M:N resolved)
- **Verb Phrase:** Chemical is used in Experiment
- **Resolved through:** ExperimentChemical
- **ExperimentChemical attributes:** quantity_used, quantity_unit, date_assigned, assigned_by

### Chemical -- ExpirationAlert
- **Verb Phrase:** Chemical triggers ExpirationAlert
- **Cardinality:** 1:N
- **Participation:** Chemical optional (0..N); Alert mandatory (exactly 1)
- **Deletion Rule:** Delete alerts when chemical is deleted

---

## ERD Diagram (crow's foot textual)

```
Lab ||--o{ Chemical : "stores"
Chemical }|--|| StorageLocation : "is stored in"
User ||--o{ Chemical : "manages"
Chemical ||--o{ ExperimentChemical : "is part of"
Experiment ||--o{ ExperimentChemical : "includes"
Chemical ||--o{ ExpirationAlert : "triggers"
```

Reading: A Lab stores zero or more Chemicals; each Chemical belongs to exactly one Lab.
A Chemical is stored in exactly one StorageLocation. Chemicals and Experiments
relate through ExperimentChemical (M:N resolved). A Chemical triggers zero or
more ExpirationAlerts; each Alert belongs to one Chemical.
```

**Why this works:**
- Every entity has a clear primary key and well-defined attributes
- All relationships have cardinality and participation explicitly stated
- The M:N relationship (Chemical-Experiment) is resolved with an associative entity that has its own attributes
- Weak entity (ExpirationAlert) has its deletion dependency documented
- The ERD can be cross-referenced with the data dictionary for detailed attribute formats
