# Data Modeling (ERD) Template

Use this template to document entity-relationship diagrams at the conceptual level.

## Template

```markdown
# Entity-Relationship Diagram: [Project Name]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]
**Notation:** [Chen / Crow's Foot]

---

## Entities

### [Entity Name]
- **Description:** [What this entity represents]
- **Primary Key:** [Unique identifier]
- **Attributes:**
  | Attribute | Type | Required? | Description |
  |-----------|------|-----------|-------------|
  | [name] | [type] | Yes/No | [meaning] |

*(Repeat for each entity)*

---

## Relationships

### [Entity A] -- [Entity B]
- **Verb Phrase:** [Entity A] [verb] [Entity B]
- **Cardinality:** [1:1 / 1:N / M:N]
- **Participation A:** [Mandatory/Optional] (min: [0/1], max: [1/N])
- **Participation B:** [Mandatory/Optional] (min: [0/1], max: [1/N])
- **Associative Entity (if M:N):** [Name, if applicable]

*(Repeat for each relationship)*

---

## Weak Entities

### [Weak Entity Name]
- **Depends on:** [Owner entity]
- **Partial Key:** [Identifying attribute within owner]
- **Deletion Rule:** [Cascade / restrict]

---

## ERD Diagram (textual)

```
[Entity A] ||--o{ [Entity B] : "[verb]"
```

## Validation Checklist

- [ ] Every entity has a primary key
- [ ] Every relationship has cardinality and participation on both ends
- [ ] M:N relationships are resolved with associative entities
- [ ] No orphan entities
- [ ] ERD is consistent with data dictionary
```

## Notes
- This is a conceptual model, not a physical database schema.
- Cross-reference with the data dictionary for detailed attribute definitions.
