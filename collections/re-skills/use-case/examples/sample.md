# Use Case Examples

## Example 1: Well-Written Use Case

```markdown
## Use Case UC-3: Process Prescription Fill

**Primary Actor:** Pharmacist
**Priority:** High
**Frequency:** 200-300 times per day across all pharmacy locations
**Status:** Approved

### Description
Pharmacist fills a patient prescription, including drug interaction
checking, inventory management, and label printing.

### Trigger
Pharmacist selects a prescription from the "Ready to Fill" queue.

### Preconditions
- Pharmacist is logged in with valid credentials and active license
- Prescription has been entered by intake staff and is in "Ready to Fill" status
- Pharmacy inventory data is current (synced within last 15 minutes)

### Postconditions
- Prescription status is "Filled"
- Pharmacy inventory is decremented by the dispensed quantity
- Fill record is created with pharmacist ID, timestamp, and lot number
- Label is printed with patient name, medication, dosage, and instructions
- If controlled substance, DEA log is updated

### Normal Flow
1. The pharmacist selects a prescription from the queue.
2. The system displays prescription details: patient name, DOB, medication,
   dosage, prescriber, and refill count.
3. The pharmacist verifies the patient identity against the prescription.
4. The system checks for drug interactions against the patient's active
   medication list.
5. The system displays "No interactions found."
6. The pharmacist selects the medication lot from available inventory.
7. The system verifies sufficient inventory exists for the prescribed quantity.
8. The pharmacist confirms the fill.
9. The system records the fill, decrements inventory, and prints the label.
10. The pharmacist applies the label and places the filled prescription
    in the pickup area.

### Alternative Flows

**3a: Patient requests name/address update**
At step 3, if the patient provides updated information:
1. The pharmacist selects "Update Patient Info."
2. The system displays the editable patient profile.
3. The pharmacist updates the information and saves.
4. Resume at step 3 with updated information displayed.

**6a: Multiple lots available**
At step 6, if multiple lots exist for the medication:
1. The system displays all available lots with expiration dates.
2. The pharmacist selects the lot with the earliest expiration (FEFO).
3. Resume at step 7.

### Exceptions

**4a: Drug interaction detected**
At step 4, if the system detects a potential drug interaction:
1. The system displays interaction warning with severity (Critical/Major/Minor).
2. For Critical severity: The system blocks the fill and requires prescriber
   authorization.
3. The pharmacist contacts the prescriber and records the authorization code.
4. The pharmacist enters the override with authorization code.
5. Resume at step 6.

**7a: Insufficient inventory**
At step 7, if inventory is insufficient for the full quantity:
1. The system displays available quantity vs. prescribed quantity.
2. The pharmacist selects "Partial Fill" and enters the quantity to dispense.
3. The system creates a back-order for the remaining quantity.
4. Resume at step 8 with partial quantity.

**9a: Printer failure**
At step 9, if the label printer is unavailable:
1. The system displays "Printer unavailable" error.
2. The system saves the fill record (prescription is filled regardless).
3. The pharmacist selects an alternate printer or queues for manual printing.
4. Use case ends (fill is recorded, label printing is deferred).

### Business Rules
- BR-7: Controlled substances (Schedules II-V) require DEA log entry
- BR-12: Prescriptions older than 12 months cannot be filled without
  prescriber reauthorization
- BR-15: Maximum refill count varies by medication schedule (non-controlled:
  12 months, Schedule III-V: 6 months, 5 refills max)

### Notes
- This use case assumes the prescription was already validated during intake
  (see UC-1: Enter Prescription).
- Drug interaction checking uses the hospital's DrugInteract API (real-time).
```

**Why this works:**
- Clear actor and trigger
- Normal flow is 10 steps (manageable)
- Alternative flows cover legitimate variations (not errors)
- Exceptions cover system failures and business rule violations
- Postconditions are specific and verifiable
- Business rules are referenced by ID, not inlined

---

## Example 2: Weak Use Case (Anti-Pattern)

```markdown
## Use Case: Fill Prescription

**Actor:** User

### Steps
1. User opens the system
2. User clicks on prescription
3. User fills it
4. System saves
```

**Why this fails:**
- Actor is generic ("User" -- which user class?)
- No preconditions or postconditions
- No trigger
- Steps are too vague ("fills it" -- how?)
- No alternative flows or exceptions
- No business rules referenced
- No error handling at all
