---
name: business-rule
description: Document business rules as structured, traceable specifications separate from functional requirements. Use when capturing organizational policies, regulations, calculations, or constraints that govern system behavior.
intent: >-
  Identify, classify, and document business rules that constrain or govern system behavior. Business rules exist independently of any software system -- they are organizational policies, regulations, mathematical formulas, and domain constraints that must be reflected in requirements. Use this to separate the enduring business logic from the transient software implementation, ensuring rules are maintained, traced, and consistently applied across multiple features.
type: component
theme: re-artifacts
best_for:
  - "Capturing organizational policies that affect system behavior"
  - "Documenting regulatory or compliance rules separately from features"
  - "Creating a traceable catalog of calculations and constraints"
scenarios:
  - "Our pricing has complex discount rules based on volume, customer tier, and contract terms"
  - "Regulatory rules change often and I need them separate from requirements so I can update without rewriting the whole SRS"
estimated_time: "10-20 min per rule"
---


## Purpose
Identify, classify, and document business rules that constrain or govern system behavior. Business rules exist independently of any software system -- they are organizational policies, regulations, mathematical formulas, and domain constraints. Use this to separate the enduring business logic from transient implementation details, ensuring rules are maintained, traced, and consistently applied across multiple features and use cases.

This is not a requirements specification -- it is a reference catalog. Business rules feed into functional requirements, use cases, and acceptance criteria but live in their own managed collection.

## Key Concepts

### What Is a Business Rule?
A business rule is a statement that defines or constrains some aspect of the business. It exists whether or not software is built. Examples:
- "Orders over $10,000 require VP approval" (policy)
- "Sales tax is 8.25% in Texas" (fact)
- "A customer with 3 consecutive late payments is classified as high-risk" (inference)
- "Shipping cost = base rate + (weight * per-pound rate) + surcharge" (computation)

### Business Rule Taxonomy

| Type | Definition | Example |
|------|-----------|---------|
| **Fact** | A statement that is always true in the domain | "A purchase order must reference exactly one supplier" |
| **Constraint** | A restriction on what the system or users can do | "An employee cannot approve their own expense report" |
| **Action Enabler** | A condition that triggers or permits an action | "If inventory drops below reorder point, generate purchase order" |
| **Inference** | A rule that derives new facts from existing ones | "A customer with order total > $50K/year qualifies for Gold tier" |
| **Computation** | A mathematical formula or algorithm | "Discount = base_price * tier_discount_rate * volume_multiplier" |

### Business Rules vs. Requirements
- **Business rule:** "Orders over $10,000 require VP approval" (policy statement)
- **Functional requirement:** "The system shall route orders exceeding $10,000 to the VP approval queue and shall not process them until VP approval is recorded" (system behavior implementing the rule)

The business rule is the *why*. The requirement is the *what the system does about it*.

### Origin of Business Rules
Business rules come from:
- Company policies and procedures
- Government regulations and industry standards
- Contractual obligations
- Domain knowledge (how the business works)
- Management decisions

### Anti-Patterns
- **Embedding rules in code** -- Rules scattered across source code files with no central catalog. When the rule changes, developers hunt through code to find all instances.
- **Rules inside requirements** -- Business rules mixed into SRS text. When a rule changes, you update multiple requirements instead of one rule.
- **Undocumented rules** -- "Everyone just knows" that orders over $10K need VP approval. Until someone new joins.

## Application

Use `template.md` for the fill-in structure.

### Step 1: Identify Business Rules

During elicitation, listen for:
- "We always..." / "We never..."
- "The policy is..."
- "By law, we must..."
- "The formula for X is..."
- "If X happens, then Y must..."
- "Only people with role X can do Y"

Sources to mine:
- Company policy manuals
- Regulatory documents
- Existing system documentation
- Domain expert interviews
- Current business process descriptions

### Step 2: Classify Each Rule

For each identified rule, determine its type (Fact, Constraint, Action Enabler, Inference, or Computation) and assign a unique ID:

```
BR-001 [Constraint]: An employee cannot approve their own expense report.
BR-002 [Computation]: Sales tax = subtotal * jurisdiction_tax_rate.
BR-003 [Action Enabler]: When inventory quantity falls below the reorder
       point, the system shall generate a purchase requisition.
BR-004 [Inference]: A customer is classified as "Premium" if their
       rolling 12-month purchase total exceeds $100,000.
BR-005 [Fact]: Every product belongs to exactly one product category.
```

### Step 3: Document Each Rule

For each business rule, capture:

- **Rule ID** -- Unique identifier (BR-001, BR-002, etc.)
- **Rule Name** -- Short descriptive name
- **Type** -- Fact / Constraint / Action Enabler / Inference / Computation
- **Statement** -- The rule in precise natural language
- **Source** -- Where this rule comes from (policy doc, regulation, SME)
- **Rationale** -- Why this rule exists
- **Related Requirements** -- Which functional requirements implement this rule
- **Related Use Cases** -- Which use cases reference this rule
- **Volatility** -- How often this rule changes (Stable / Annual / Frequent)
- **Effective Date** -- When this rule takes effect (important for regulatory rules)

### Step 4: Validate Rules

For each rule, verify:
- [ ] The rule is stated precisely (no ambiguity)
- [ ] The source is authoritative
- [ ] The rule does not conflict with other rules
- [ ] Stakeholders agree on the rule's correctness
- [ ] The volatility assessment is realistic

### Step 5: Trace Rules to Requirements

Create a traceability cross-reference:
- Each business rule should trace forward to at least one functional requirement
- Each functional requirement that implements a business rule should trace back to it
- When a business rule changes, the trace tells you exactly which requirements to update

---

## Examples

See `examples/sample.md` for a complete business rule catalog.

Mini example excerpt:

```markdown
### BR-007: Late Payment Classification
- **Type:** Inference
- **Statement:** A customer with 3 or more consecutive invoices unpaid
  past 30 days is classified as "Payment Risk."
- **Source:** Finance Policy Manual, Section 4.3 (updated 2024-01)
- **Rationale:** Triggers credit review before processing new orders
- **Related Requirements:** FR-42, FR-43
- **Volatility:** Annual (reviewed each fiscal year)

### BR-012: Controlled Substance Logging
- **Type:** Constraint
- **Statement:** Every dispensation of a Schedule II-V controlled substance
  must be logged in the DEA register within 24 hours of dispensation.
- **Source:** DEA 21 CFR 1304 (federal regulation)
- **Rationale:** Federal law compliance; violation can result in license revocation
- **Related Requirements:** FR-88, FR-89, FR-90
- **Volatility:** Stable (regulatory, changes infrequently)
```

## Common Pitfalls

### Pitfall 1: Rules Buried in Requirements
**Symptom:** A functional requirement says "The system shall not allow employees to approve their own expense reports because company policy prohibits self-approval."

**Consequence:** The rule ("no self-approval") is tangled with the implementation. If the policy changes, you hunt through the SRS to find it.

**Fix:** Separate: BR-001 states the rule; FR-55 states what the system does about it; FR-55 references BR-001.

---

### Pitfall 2: Ambiguous Rule Statements
**Symptom:** "Large orders need manager approval."

**Consequence:** What is "large"? $1,000? $10,000? Which manager? The developer guesses.

**Fix:** Be precise: "Orders exceeding $10,000 require approval from the department VP or higher, recorded in the system before the order can be submitted to the supplier."

---

### Pitfall 3: Conflicting Rules
**Symptom:** BR-003 says "Free shipping for orders over $100" and BR-015 says "Hazardous materials always incur a $25 shipping surcharge."

**Consequence:** What happens when someone orders $150 of hazardous material? Nobody knows until it hits production.

**Fix:** Review rules pairwise for conflicts. Document precedence: "BR-015 takes precedence over BR-003 for hazardous materials."

---

### Pitfall 4: No Volatility Tracking
**Symptom:** All rules are treated as permanent.

**Consequence:** Regulatory rules change annually but nobody reviews them. The system falls out of compliance.

**Fix:** Tag each rule with volatility (Stable / Annual / Frequent) and schedule reviews accordingly.

## References

### Related Skills
- `skills/use-case/SKILL.md` -- Business rules are referenced within use case steps
- `skills/srs-document/SKILL.md` -- Business rules are documented as a section of the SRS
- `skills/decision-table/SKILL.md` -- Complex business rules with multiple conditions can be expressed as decision tables
- `skills/requirements-traceability/SKILL.md` -- Rules trace to functional requirements

### External Frameworks
- Business Rules Group, *Defining Business Rules: What Are They Really?* (2000)
- Ronald Ross, *Principles of the Business Rule Approach* (2003)
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 9: Playing by the Rules

---

**Skill type:** Component
**Dependencies:** None (foundational skill)
**Used by:** `skills/use-case/SKILL.md`, `skills/srs-document/SKILL.md`, `skills/decision-table/SKILL.md`
