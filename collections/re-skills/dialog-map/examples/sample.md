# Dialog Map Example

## Example: ChemTrack Dialog Map

```markdown
# Dialog Map: ChemTrack Chemical Inventory System

**Version:** 1.0
**Date:** 2025-04-01

---

## Screen Inventory

| Screen ID | Screen Name | Purpose | Use Cases | Access Roles |
|-----------|------------|---------|-----------|-------------|
| SCR-01 | Login | Authenticate user | -- | All |
| SCR-02 | Dashboard | Summary stats, navigation hub | UC-1 | All authenticated |
| SCR-03 | Chemical Search | Search and filter chemicals | UC-4 | Technician, EHS Officer |
| SCR-04 | Chemical Detail | Display one chemical's full info | UC-4 | Technician, EHS Officer |
| SCR-05 | Add Chemical Form | Enter new chemical data | UC-3 | Technician |
| SCR-06 | Edit Chemical Form | Modify existing chemical | UC-6 | Technician |
| SCR-07 | Confirmation | Success message after action | UC-3, UC-6 | Technician |
| SCR-08 | Dispose Chemical | Record disposal | UC-9 | Technician |
| SCR-09 | Alert Dashboard | View expiration alerts | UC-5 | Technician, EHS Officer |
| SCR-10 | Report Generator | Configure and run reports | UC-7, UC-8 | EHS Officer |

---

## Navigation Paths

### From: Login (SCR-01)

| # | Trigger | Guard | Target | Action |
|---|---------|-------|--------|--------|
| 1 | Submit credentials | Valid | Dashboard (SCR-02) | Create session |
| 2 | Submit credentials | Invalid | Login (SCR-01) | Show error, increment attempts |
| 3 | 5th failed attempt | Attempts >= 5 | Login (SCR-01) | Lock account 30 min |

### From: Dashboard (SCR-02)

| # | Trigger | Guard | Target | Action |
|---|---------|-------|--------|--------|
| 1 | Click "Search" | None | Chemical Search (SCR-03) | None |
| 2 | Click "Add Chemical" | Role=Technician | Add Chemical (SCR-05) | Init form |
| 3 | Click "Alerts" | Role=Tech/EHS | Alert Dashboard (SCR-09) | Load alerts |
| 4 | Click "Logout" | None | Login (SCR-01) | Destroy session |
| 5 | Session timeout (30 min) | Inactive | Login (SCR-01) | Save draft, destroy session |

### From: Add Chemical Form (SCR-05)

| # | Trigger | Guard | Target | Action |
|---|---------|-------|--------|--------|
| 1 | Click "Save" | Valid data | Confirmation (SCR-07) | Validate CAS, save record |
| 2 | Click "Save" | Invalid data | Add Chemical (SCR-05) | Show field errors |
| 3 | Click "Cancel" | None | Dashboard (SCR-02) | Confirm discard if modified |

---

## Dialog Map Diagram (textual)

```
[Start] --> (SCR-01: Login)
  --valid--> (SCR-02: Dashboard)
  --invalid--> (SCR-01) + error

(SCR-02: Dashboard)
  --"Search"--> (SCR-03: Chemical Search)
  --"Add Chemical" [Technician]--> (SCR-05: Add Chemical Form)
  --"Alerts"--> (SCR-09: Alert Dashboard)

(SCR-03) --select--> (SCR-04: Detail) --"Edit"--> (SCR-06) --save--> (SCR-07)
(SCR-05) --save valid--> (SCR-07: Confirmation) --OK--> (SCR-02)
```

---

## Use Case to Screen Mapping

| Use Case | Step | Screen | User Action |
|----------|------|--------|-------------|
| UC-3 | 1. Select "Add Chemical" | SCR-02 | Click button |
| UC-3 | 2. Enter data | SCR-05 | Fill fields |
| UC-3 | 3. Submit | SCR-05 | Click "Save" |
| UC-3 | 4. Confirm | SCR-07 | View success message |
| UC-4 | 1. Navigate to search | SCR-02 | Click "Search" |
| UC-4 | 2. Enter criteria | SCR-03 | Type and filter |
| UC-4 | 3. Select result | SCR-03 | Click row |
| UC-4 | 4. View details | SCR-04 | View record |
```

**Why this works:**
- Every screen has a unique ID, clear purpose, and use case linkage
- Navigation paths include happy paths, errors, cancel, and timeout
- Role-based access is specified as guard conditions
- Back navigation and cancel behavior are explicitly defined
- The use case mapping ensures no step is missing a screen
