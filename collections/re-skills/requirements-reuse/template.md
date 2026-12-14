# Requirements Reuse Catalog Template

Use this template to document reuse candidates and build an organizational reuse catalog.

## Template

```markdown
# Requirements Reuse Catalog: [Project Name or Organization Name]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]
**Curator:** [Name]

---

## Reuse Source: [Source Project or Catalog Name]

- **Source Location:** [Path or repository URL]
- **Domain:** [Domain of the source system]
- **Domain Similarity:** [High / Medium / Low]
- **Source Quality:** [Reviewed & Tested / Reviewed Only / Unreviewed]
- **Last Updated:** [YYYY-MM-DD]

### Candidate: [Requirement Pattern or Feature Area]

- **Source Requirement IDs:** [Original IDs from source]
- **Applicability:** [Directly applicable / Applicable with modifications / Not applicable]
- **Extent:** [Full set / Partial -- list which requirements]
- **Modification:** [As-is / Parameter change / Structural adaptation]
- **Mechanism:** [Copy into project / Reference shared catalog]
- **Target Requirement IDs:** [New IDs in current project]
- **Changes Made:** [Describe specific modifications, or "None -- as-is reuse"]
- **Context Differences Evaluated:** [List differences checked -- scale, regulation, users]
- **Validation Status:** [Pending review / Reviewed / Validated in new context]

*(Repeat for each reuse candidate)*

---

## Reuse Summary

| Source | Feature Area | Extent | Modification | Mechanism | Target IDs | Status |
|--------|-------------|--------|--------------|-----------|------------|--------|
| [Source] | [Area] | [Full/Partial] | [As-is/Adapted] | [Copy/Ref] | [IDs] | [Status] |

---

## Catalog Contribution (Post-Project)

| Requirement IDs | Feature Area | Reuse Potential | Notes |
|----------------|-------------|-----------------|-------|
| [IDs from this project] | [Area] | [High / Medium] | [Why this is reusable] |
```

## Notes
- Evaluate every candidate individually -- do not bulk-approve an entire SRS section.
- Always check context differences: scale, regulatory environment, user population.
- Mark the source quality level so future reusers know how much validation is needed.
- After project completion, contribute new reusable requirements back to the catalog.
- Tag catalog entries by domain and pattern type for searchability.
