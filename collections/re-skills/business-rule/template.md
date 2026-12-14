# Business Rule Template

Use this template to document individual business rules.

## Template

```markdown
# Business Rule Catalog: [Project Name]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]
**Author:** [Name]

---

## Business Rule: [BR-ID]

- **Rule Name:** [Short descriptive name]
- **Type:** [Fact / Constraint / Action Enabler / Inference / Computation]
- **Statement:** [The rule in precise, unambiguous natural language]
- **Source:** [Where this rule comes from -- policy document, regulation, SME name]
- **Rationale:** [Why this rule exists]
- **Related Requirements:** [FR-IDs that implement this rule]
- **Related Use Cases:** [UC-IDs that reference this rule]
- **Volatility:** [Stable / Annual / Frequent]
- **Effective Date:** [When this rule takes or took effect]
- **Last Reviewed:** [Date of last validation with source]

*(Repeat for each business rule)*

---

## Rule Conflict Matrix

| Rule A | Rule B | Conflict | Resolution |
|--------|--------|----------|------------|
| [BR-ID] | [BR-ID] | [Description] | [Which takes precedence and why] |
```

## Notes
- Every rule needs a source. "Everyone knows this" is not a source.
- Classify by type to make the catalog navigable (filter by Constraint, Computation, etc.).
- Review high-volatility rules at least quarterly.
- When a rule changes, update the rule first, then trace to affected requirements.
