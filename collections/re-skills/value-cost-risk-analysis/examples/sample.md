# Value/Cost/Risk Analysis Example

## Example: ChemTrack Lab Inventory System -- Release 1 Prioritization

```markdown
# Value/Cost/Risk Priority Analysis: ChemTrack

**Date:** 2025-04-01
**Author:** Sarah Chen (Business Analyst)
**Release:** Release 1 (3-month timebox)
**Weights:** Benefit = 2, Penalty = 1, Cost = 1, Risk = 0.5

---

## Scoring Panel

### Customer-Side Scorers (Benefit and Penalty)
| Name | Role |
|------|------|
| Maria Santos | Lab Technician (Product Champion) |
| Dr. James Lee | Lab Director |
| Tom Rivera | EHS Compliance Officer |

### Development-Side Scorers (Cost and Risk)
| Name | Role |
|------|------|
| Sarah Chen | Technical Lead |
| David Kim | Senior Developer |

---

## Priority Scoring Spreadsheet

| Req ID | Requirement | Benefit | Penalty | Value | Value% | Cost | Cost% | Risk | Risk% | Priority |
|--------|-------------|---------|---------|-------|--------|------|-------|------|-------|----------|
| FR-01 | Add/edit/delete chemical records | 9 | 9 | 27 | 9.3% | 5 | 5.9% | 2 | 3.2% | 1.24 |
| FR-05 | Chemical search with filters | 9 | 7 | 25 | 8.6% | 3 | 3.5% | 2 | 3.2% | 1.69 |
| FR-08 | Barcode scanning for entry | 6 | 3 | 15 | 5.2% | 7 | 8.2% | 6 | 9.7% | 0.40 |
| FR-12 | Expiration date alerting | 8 | 9 | 25 | 8.6% | 4 | 4.7% | 3 | 4.8% | 1.21 |
| FR-15 | Regulatory compliance reports | 7 | 9 | 23 | 7.9% | 6 | 7.1% | 4 | 6.5% | 0.76 |
| FR-18 | Dashboard for lab directors | 5 | 2 | 12 | 4.1% | 5 | 5.9% | 3 | 4.8% | 0.49 |
| FR-22 | Hazard classification display | 8 | 8 | 24 | 8.3% | 3 | 3.5% | 2 | 3.2% | 1.63 |
| FR-25 | Chemical disposal tracking | 7 | 7 | 21 | 7.2% | 4 | 4.7% | 3 | 4.8% | 1.01 |
| FR-28 | Bulk import from spreadsheet | 5 | 4 | 14 | 4.8% | 6 | 7.1% | 5 | 8.1% | 0.43 |
| FR-30 | Mobile-friendly interface | 4 | 2 | 10 | 3.4% | 7 | 8.2% | 7 | 11.3% | 0.25 |
| FR-33 | SDS document linking | 7 | 6 | 20 | 6.9% | 4 | 4.7% | 2 | 3.2% | 1.09 |
| FR-35 | Location/storage tracking | 8 | 7 | 23 | 7.9% | 5 | 5.9% | 3 | 4.8% | 0.95 |
| FR-38 | User role management | 6 | 5 | 17 | 5.9% | 4 | 4.7% | 2 | 3.2% | 0.94 |
| FR-40 | Procurement integration | 5 | 3 | 13 | 4.5% | 8 | 9.4% | 8 | 12.9% | 0.29 |
| FR-42 | Audit trail logging | 7 | 8 | 22 | 7.6% | 5 | 5.9% | 3 | 4.8% | 0.91 |
| **Totals** | | **101** | **89** | **291** | **100%** | **76** | **100%** | **55** | **100%** | |

---

## Priority Tiers

### Tier 1 -- Release 1 Must-Build (Top 5 by priority score)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| FR-05 | Chemical search with filters | 1.69 |
| FR-22 | Hazard classification display | 1.63 |
| FR-01 | Add/edit/delete chemical records | 1.24 |
| FR-12 | Expiration date alerting | 1.21 |
| FR-33 | SDS document linking | 1.09 |

### Tier 2 -- Release 1 if Capacity Allows (Next 6)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| FR-25 | Chemical disposal tracking | 1.01 |
| FR-35 | Location/storage tracking | 0.95 |
| FR-38 | User role management | 0.94 |
| FR-42 | Audit trail logging | 0.91 |
| FR-15 | Regulatory compliance reports | 0.76 |
| FR-18 | Dashboard for lab directors | 0.49 |

### Tier 3 -- Deferred to Release 2 (Bottom 4)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| FR-28 | Bulk import from spreadsheet | 0.43 |
| FR-08 | Barcode scanning for entry | 0.40 |
| FR-40 | Procurement integration | 0.29 |
| FR-30 | Mobile-friendly interface | 0.25 |

---

## Manual Overrides

| Req ID | Formula Tier | Override Tier | Rationale |
|--------|-------------|--------------|-----------|
| FR-15 | Tier 2 | Tier 1 | Regulatory compliance reports are required by state EPA. Despite high cost, non-delivery results in compliance violation. Penalty score of 9 reflects this, but cost pulls down the formula result. |
| FR-42 | Tier 2 | Tier 1 | Audit trail logging is required for regulatory compliance (linked to FR-15). Cannot generate valid compliance reports without audit data. |

**Adjusted Tier 1:** FR-05, FR-22, FR-01, FR-12, FR-33, FR-15, FR-42 (7 requirements)

---

## Sign-Off

| Role | Name | Date | Agreement |
|------|------|------|-----------|
| Product Champion (Tech) | Maria Santos | 2025-04-02 | Agree |
| Lab Director | Dr. James Lee | 2025-04-02 | Agree -- notes preference for FR-18 in Tier 1 but accepts rationale |
| EHS Officer | Tom Rivera | 2025-04-02 | Agree -- confirms FR-15 and FR-42 overrides are essential |
| Technical Lead | Sarah Chen | 2025-04-03 | Agree |
| Project Manager | Mike Johnson | 2025-04-03 | Agree |
```

**Why this works:**
- All four dimensions (benefit, penalty, cost, risk) are scored by appropriate stakeholders
- The formula produces a defensible ranking that mostly aligns with intuition
- Two manual overrides are documented with clear rationale (regulatory requirements)
- Stakeholder sign-off records agreement and any dissenting notes
- Tier structure maps directly to release planning decisions
