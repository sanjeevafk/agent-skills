# State Modeling Example

## Example: Chemical Record Lifecycle

```markdown
# State Model: Chemical Record

**Date:** 2025-04-01
**Author:** Sarah Chen

---

## States

| State | Description | Entry Condition | Terminal? |
|-------|-------------|-----------------|-----------|
| Active | Chemical is in inventory and safe to use | Added by technician, CAS validated | No |
| Expiring Soon | Chemical is approaching expiration date | 30 days before expiration date | No |
| Expired | Chemical has passed expiration date, unsafe | Expiration date has passed | No |
| Disposed | Chemical has been physically removed and logged | Technician records disposal | Yes |
| Transferred | Chemical moved to another institution | Transfer approval completed | Yes |

## Events

| Event | Description | Source |
|-------|-------------|--------|
| add_chemical | New chemical entry submitted and validated | Lab Technician |
| thirty_day_mark | Calendar date reaches 30 days before expiration | System (timer) |
| expiration_passed | Calendar date passes chemical's expiration date | System (timer) |
| dispose | Technician records physical disposal of chemical | Lab Technician |
| transfer | Chemical transferred to another institution | Lab Director |
| renew | Chemical's expiration date is extended (re-certified) | Lab Technician |
| update_quantity | Quantity used or added | Lab Technician |
| generate_report | Compliance report requested | EHS Officer |

## State Table

| State \ Event | add_chemical | thirty_day_mark | expiration_passed | dispose | transfer | renew | update_quantity | generate_report |
|--------------|-------------|----------------|-------------------|---------|----------|-------|----------------|----------------|
| Active | error: duplicate | -> Expiring Soon / send alert email | -> Expired / send urgent alert, block usage | -> Disposed / log disposal, update inventory | -> Transferred / log transfer, notify EHS | error: not near expiry | update qty / log change | include in report / read-only |
| Expiring Soon | error: duplicate | -- (already notified) | -> Expired / send urgent alert, block usage | -> Disposed / log disposal, update inventory | -> Transferred / log transfer, notify EHS | -> Active / update expiration date, clear alert | update qty / log change | include in report with warning flag |
| Expired | error: duplicate | -- (past expiry) | -- (already expired) | -> Disposed / log disposal, update inventory | error: cannot transfer expired | error: must dispose expired chemicals | error: cannot use expired chemical | include in report with violation flag |
| Disposed | error | error | error | error: already disposed | error: already disposed | error: already disposed | error: already disposed | include in report as disposed |
| Transferred | error | error | error | error: not in inventory | error: already transferred | error: not in inventory | error: not in inventory | include in report as transferred |

## Derived Requirements

| Requirement ID | State | Event | Requirement |
|---------------|-------|-------|-------------|
| CT.STATE.1 | Active | thirty_day_mark | When a chemical is Active and 30 days from expiration, the system shall change its state to Expiring Soon and send an alert email to the assigned technician |
| CT.STATE.2 | Active | expiration_passed | When a chemical is Active and its expiration date passes, the system shall change its state to Expired, send an urgent alert, and prevent the chemical from being assigned to experiments |
| CT.STATE.3 | Expiring Soon | renew | When an Expiring Soon chemical is re-certified, the system shall update its expiration date, change state to Active, and clear the pending alert |
| CT.STATE.4 | Expired | renew | If a technician attempts to renew an Expired chemical, the system shall reject the action and display "Expired chemicals must be disposed. Renewal is not permitted." |
| CT.STATE.5 | Expired | update_quantity | If a technician attempts to use an Expired chemical, the system shall reject the action and display "Cannot use expired chemicals. Please dispose and order replacement." |
| CT.STATE.6 | Any | dispose | When a chemical in any non-terminal state is disposed, the system shall record the disposal with technician ID, timestamp, and disposal method, update inventory count, and set state to Disposed |
```

**Why this works:**
- Every cell in the state table is filled (no missing requirements)
- Error conditions are explicit with specific error messages
- Terminal states (Disposed, Transferred) have no valid outgoing transitions
- Derived requirements are written in testable "shall" format
- The model exposes rules like "expired chemicals cannot be renewed" that might not surface in use case analysis
