# Value/Cost/Risk Analysis Template

Use this template to score and prioritize requirements using the Wiegers value/cost/risk model.

## Template

```markdown
# Value/Cost/Risk Priority Analysis: [Project Name]

**Date:** [YYYY-MM-DD]
**Author:** [Name]
**Release:** [Release identifier]
**Weights:** Benefit = [2], Penalty = [1], Cost = [1], Risk = [0.5]

---

## Scoring Panel

### Customer-Side Scorers (Benefit and Penalty)
| Name | Role |
|------|------|
| [Name] | [Role] |

### Development-Side Scorers (Cost and Risk)
| Name | Role |
|------|------|
| [Name] | [Role] |

## Priority Scoring Spreadsheet

| Req ID | Requirement | Benefit | Penalty | Value | Value% | Cost | Cost% | Risk | Risk% | Priority |
|--------|-------------|---------|---------|-------|--------|------|-------|------|-------|----------|
| [ID] | [Description] | [1-9] | [1-9] | [Benefit*2+Penalty] | [%] | [1-9] | [%] | [1-9] | [%] | [Value%/(Cost%+Risk%*0.5)] |
| **Totals** | | | | **[Sum]** | **100%** | **[Sum]** | **100%** | **[Sum]** | **100%** | |

## Priority Tiers

### Tier 1 -- Release [X] (Top 30%)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| [ID]   | [Description] | [Score] |

### Tier 2 -- If capacity allows (Next 40%)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| [ID]   | [Description] | [Score] |

### Tier 3 -- Deferred (Bottom 30%)
| Req ID | Requirement | Priority Score |
|--------|-------------|---------------|
| [ID]   | [Description] | [Score] |

## Manual Overrides

| Req ID | Formula Tier | Override Tier | Rationale |
|--------|-------------|--------------|-----------|
| [ID]   | [Original] | [Adjusted] | [Justification] |

## Sign-Off

| Role | Name | Date | Agreement |
|------|------|------|-----------|
| [Role] | [Name] | [Date] | Agree / Disagree |
```

## Notes
- Scoring anchors: 1=minimal, 3=low, 5=moderate, 7=high, 9=critical.
- Resolve outliers (4+ point spread) through discussion before calculating.
- Always document manual overrides with rationale.
