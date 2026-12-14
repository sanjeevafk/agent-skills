# Requirements Reuse Example

## Example: ChemTrack Reuse Assessment

```markdown
# Requirements Reuse Catalog: ChemTrack Chemical Inventory System

**Version:** 1.0
**Date:** 2025-04-05
**Curator:** Sarah Chen

---

## Reuse Source: LabManager v2 (Biology Department, 2023)

- **Source Location:** //shared/projects/labmanager-v2/docs/SRS-v3.2.docx
- **Domain:** Laboratory equipment and consumables inventory
- **Domain Similarity:** High (same university, similar inventory management)
- **Source Quality:** Reviewed & Tested (system in production 18 months)
- **Last Updated:** 2023-11-15

### Candidate: Audit Trail (FR-090 through FR-095)

- **Source Requirement IDs:** FR-090, FR-091, FR-092, FR-093, FR-094, FR-095
- **Applicability:** Directly applicable
- **Extent:** Full set (all 6 requirements)
- **Modification:** Parameter change -- retention from 3 years to 7 years
- **Mechanism:** Copy into project (different retention requirement)
- **Target Requirement IDs:** CT.AUDIT.1 through CT.AUDIT.6
- **Changes Made:**
  - FR-091 retention period: 3 years -> 7 years (EPA chemical record rules)
  - FR-094 audit export format: CSV -> CSV and PDF (added PDF for EHS)
- **Context Differences Evaluated:**
  - Scale: Similar (200 users vs 150 users) -- no change needed
  - Regulatory: Chemical records have stricter retention than equipment -- addressed
  - Users: Same university SSO -- no change needed
- **Validation Status:** Reviewed by EHS officer

### Candidate: User Notification (FR-110 through FR-116)

- **Source Requirement IDs:** FR-110, FR-111, FR-112, FR-113, FR-114, FR-115, FR-116
- **Applicability:** Applicable with modifications
- **Extent:** Partial (FR-110, FR-111, FR-113, FR-114 only)
- **Modification:** Structural adaptation -- chemical-specific alert types
- **Mechanism:** Copy into project
- **Target Requirement IDs:** CT.NOTIFY.1 through CT.NOTIFY.4
- **Changes Made:**
  - FR-110 notification trigger: "equipment calibration due" ->
    "chemical expiration approaching" with 45-day and 7-day thresholds
  - FR-111 notification channel: email only -> email + in-app dashboard
  - FR-113 escalation: supervisor after 48 hours -> EHS officer after
    24 hours (safety-critical context)
  - FR-114 acknowledgment: optional -> mandatory for hazardous chemicals
- **Context Differences Evaluated:**
  - Safety criticality: Higher for chemicals than equipment -- escalation tightened
  - Regulatory: Chemical expiration has legal implications -- mandatory ack added
  - User workflow: Lab techs check dashboard daily -- added in-app channel
- **Validation Status:** Pending review with lab managers

---

## Reuse Source: Requirement Patterns (Withall)

- **Source Location:** Organization pattern library
- **Domain:** Cross-domain patterns
- **Domain Similarity:** N/A (generic patterns)
- **Source Quality:** Published and peer-reviewed
- **Last Updated:** N/A (reference material)

### Candidate: Authorization Pattern

- **Source Requirement IDs:** AUTH-PATTERN-01 (from pattern library)
- **Applicability:** Directly applicable
- **Extent:** Full pattern
- **Modification:** Parameter instantiation
- **Mechanism:** Copy into project (instantiate pattern parameters)
- **Target Requirement IDs:** CT.AUTH.1 through CT.AUTH.5
- **Changes Made:**
  - Role set: {Lab Technician, Lab Manager, EHS Officer,
    Department Admin, System Admin}
  - Permission model: Feature-level (not field-level)
  - Authentication: Delegated to university SSO (no local auth)
- **Context Differences Evaluated:** Standard authorization needs, no special concerns
- **Validation Status:** Validated (standard pattern, well-tested)

---

## Reuse Summary

| Source | Feature Area | Extent | Modification | Mechanism | Target IDs | Status |
|--------|-------------|--------|--------------|-----------|------------|--------|
| LabManager v2 | Audit Trail | Full | Parameter change | Copy | CT.AUDIT.1-6 | Reviewed |
| LabManager v2 | Notification | Partial | Structural | Copy | CT.NOTIFY.1-4 | Pending |
| Pattern Library | Authorization | Full | Parameter | Copy | CT.AUTH.1-5 | Validated |

---

## Catalog Contribution (Post-Project)

| Requirement IDs | Feature Area | Reuse Potential | Notes |
|----------------|-------------|-----------------|-------|
| CT.DISPOSE.1-5 | Hazardous Disposal Workflow | Medium | University-specific but applicable to other lab systems |
| CT.ALERT.EXPIRY.1-5 | Expiration Alerting | High | Generic time-based alerting with configurable thresholds |
| CT.CHEM.VALIDATE.1-3 | CAS Number Validation | High | Standard chemical ID validation, reusable for any chemical system |
```

**Why this works:**
- Each reuse candidate is evaluated on all three dimensions (extent, modification, mechanism)
- Context differences are explicitly checked, not assumed away
- Source quality is noted so reviewers know how much re-validation is needed
- Modifications are specific (not "adapted for our needs" but "retention 3 -> 7 years")
- Post-project catalog contribution ensures the reuse library grows with each project
- Mix of sources (past project + pattern library) shows both reuse strategies
