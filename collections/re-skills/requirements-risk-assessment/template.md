# Requirements Risk Assessment Template

Use this template to document and track requirements engineering risks.

## Template

```markdown
# RE Risk Register: [Project Name]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]
**Assessor:** [Name]
**Assessment Scope:** [Elicitation / Analysis / Specification / Validation / Management / All]

---

## Risk: [RR-ID]

- **Risk Name:** [Short descriptive name]
- **Category:** [Elicitation / Analysis / Specification / Validation / Management]
- **Risk Statement:** IF [specific condition], THEN [specific consequence].
- **Probability:** [High (3) / Medium (2) / Low (1)] -- [brief justification]
- **Impact:** [High (3) / Medium (2) / Low (1)] -- [brief justification]
- **Exposure:** [Probability x Impact score]
- **Affected Requirements:** [Requirement IDs impacted if risk materializes]
- **Mitigation Strategy:** [Avoidance / Mitigation / Transfer / Acceptance]
- **Mitigation Action:** [Specific action to take]
- **Owner:** [Person responsible for mitigation]
- **Deadline:** [Date by which mitigation must be complete]
- **Status:** [Identified / Mitigation In Progress / Mitigated / Materialized / Closed]

*(Repeat for each risk)*

---

## Risk Exposure Summary

| Risk ID | Name | Category | Prob | Impact | Exposure | Status |
|---------|------|----------|------|--------|----------|--------|
| [RR-ID] | [Name] | [Category] | [1-3] | [1-3] | [1-9] | [Status] |

---

## Review Log

| Date | Reviewer | Changes Made |
|------|----------|-------------|
| [YYYY-MM-DD] | [Name] | [What changed in this review cycle] |
```

## Notes
- Use condition-consequence format for every risk statement. "Bad requirements" is not a risk.
- Reassess probability and impact at each project milestone.
- Risks with exposure >= 6 require active mitigation with an assigned owner.
- When a risk materializes, document the actual impact and feed into lessons learned.
- Review the register at least once per sprint or once per project phase gate.
