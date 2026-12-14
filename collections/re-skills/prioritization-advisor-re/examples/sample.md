# Prioritization Advisor Example

## Example: ChemTrack Prioritization

```markdown
## Context
ChemTrack project has 35 functional requirements for Release 1.
Three key stakeholders: EHS Officer, Lab Director, Lab Technician
product champion. Some cost data available from development team.
Goal: Scope the first release within a 4-month timeline.

## Selection Answers

**Q1:** Medium set (35 requirements)
**Q2:** Small group (3 stakeholders)
**Q3:** Some data (relative cost estimates, general value sense)
**Q4:** Scope a release (determine in/out for Release 1)

## Recommended Approach: In/Out + MoSCoW

### Step 1: In/Out for Release 1 (30 min)
Quick binary pass with all 3 stakeholders:
- IN for Release 1: 28 requirements
- OUT (defer to Release 2+): 7 requirements
  - FE-4 (Barcode scanning) -- hardware procurement not ready
  - FE-6 (Dashboard) -- lower value, deferred
  - CT.CATALOG.ADD.3 (Bulk CSV import) -- no business objective trace
  - 4 reporting enhancements -- not needed until Year 2

### Step 2: MoSCoW within "IN" set (90 min)

| Category | Count | Requirements |
|----------|-------|-------------|
| **Must Have** | 15 (54%) | Core chemical catalog (CRUD), CAS validation, 30-day expiration alerts, EPA compliance report generation, SSO authentication, audit trail logging |
| **Should Have** | 8 (29%) | 7-day urgent alerts, advanced search (multi-criteria), usage logging, expired chemical blocking |
| **Could Have** | 5 (18%) | Configurable alert timing, export to CSV, duplicate detection, print labels, departmental rollup reports |
| **Won't Have (this release)** | 0 | (Already filtered in the In/Out step) |

### Constraint Check
Must-Have = 54% of total "In" requirements (15/28)
Available capacity estimate: ~20 requirements worth of effort in 4 months
Must-Have at 54% = comfortable fit, with room for all Should-Have items

### Result
Development priority order:
1. All Must-Have requirements (Sprint 1-3)
2. Should-Have requirements in value order (Sprint 3-4)
3. Could-Have requirements if capacity allows (Sprint 4)

### Stakeholder Agreement
All three stakeholders signed off. One disagreement resolved:
- EHS Officer wanted "configurable alert timing" as Must-Have
- Resolution: Default 30-day timing is Must-Have; configurability
  is Could-Have (configurable adds complexity, fixed 30-day meets
  regulatory requirements)
```

**Why this works:**
- Two-pass approach (In/Out then MoSCoW) is appropriate for medium sets
- Must-Have constraint (54% < 60%) ensures the exercise produced real decisions
- Stakeholder disagreement is documented with resolution
- Result maps to sprint planning directly
