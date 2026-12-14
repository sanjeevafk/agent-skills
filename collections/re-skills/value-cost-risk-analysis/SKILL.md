---
name: value-cost-risk-analysis
description: Prioritize requirements using a multi-factor value/cost/risk model with relative scoring. Use when stakeholders disagree on priority or when simple ranking fails to capture trade-offs.
intent: >-
  Guide requirements engineers through the Wiegers value/cost/risk priority model to produce a defensible, quantitative prioritization of requirements. Uses relative benefit and penalty scoring (1-9 scale), cost and risk estimation, and a priority formula that balances value against implementation difficulty. Use this when stakeholders argue about what to build first, when gut-feel prioritization leads to political battles, or when you need a transparent basis for release planning decisions.
type: component
theme: re-artifacts
best_for:
  - "Resolving stakeholder disagreements about requirement priority"
  - "Producing a defensible, quantitative basis for release planning"
  - "Balancing business value against implementation cost and technical risk"
scenarios:
  - "Three stakeholder groups each insist their features are highest priority -- I need an objective framework"
  - "We have 40 requirements but can only deliver 20 in Release 1 -- how do we choose?"
  - "Management wants a data-driven justification for what we included and excluded"
estimated_time: "45-90 min"
---


## Purpose
Guide requirements engineers through the Wiegers value/cost/risk priority model to produce a defensible, quantitative prioritization of requirements. This model replaces subjective "high/medium/low" rankings with a multi-factor scoring system that makes trade-offs explicit and traceable.

This is not a popularity contest or a voting exercise. It is a structured analysis that forces stakeholders to consider both the value of having a feature and the cost and risk of building it.

## Key Concepts

### The Four Scoring Dimensions

Each requirement is scored on four dimensions using a 1-9 relative scale:

- **Relative Benefit (1-9)** -- How much the customer or business benefits if this requirement is included. Score 9 for maximum benefit; score 1 for minimal benefit.
- **Relative Penalty (1-9)** -- How much the customer or business suffers if this requirement is *not* included. Score 9 for severe penalty (regulatory violation, competitive loss); score 1 for negligible impact.
- **Relative Cost (1-9)** -- How expensive this requirement is to implement relative to other requirements. Score 9 for most expensive; score 1 for least expensive.
- **Relative Risk (1-9)** -- How much technical risk or uncertainty this requirement carries. Score 9 for highest risk (new technology, unclear feasibility); score 1 for well-understood implementation.

### The Priority Formula

```
Value% = (Benefit × benefit_weight + Penalty × penalty_weight) / Total_Value × 100
Cost%  = Cost / Total_Cost × 100
Risk%  = Risk / Total_Risk × 100

Priority = Value% / (Cost% × cost_weight + Risk% × risk_weight)
```

Default weights: benefit_weight = 2, penalty_weight = 1, cost_weight = 1, risk_weight = 0.5

Higher priority scores indicate requirements that deliver more value relative to their cost and risk.

### Why This Works

- **Separates value from difficulty** -- A high-value requirement that is also high-cost may rank lower than a moderate-value, low-cost requirement
- **Makes penalty visible** -- Requirements with high penalty scores (regulatory, safety) surface even if their benefit score is moderate
- **Configurable weights** -- Adjust benefit/penalty/cost/risk weights to reflect organizational priorities
- **Transparent and auditable** -- Every score is recorded; stakeholders can see why a requirement ranked where it did

### Stakeholder Scoring Process

1. Identify 3-5 representative stakeholders (use `skills/stakeholder-analysis/SKILL.md`)
2. Benefit and penalty scores come from **customer-side** stakeholders
3. Cost and risk scores come from **development-side** stakeholders
4. Each stakeholder scores independently first, then the group discusses outliers
5. Use the average or consensus score after discussion

### Anti-Patterns
- **Democracy Voting** -- Letting all stakeholders vote on all dimensions. Customers should not estimate cost; developers should not score business benefit.
- **Anchor Bias** -- Showing one stakeholder's scores before others score. Collect scores independently first.
- **False Precision** -- Treating the priority number as an exact ranking. Use it to identify tiers (high/medium/low), not to argue whether priority 2.31 beats priority 2.28.

## Application

Use `template.md` for the full scoring spreadsheet structure.

### Step 1: Select Requirements to Prioritize

Choose a manageable set (10-30 requirements). These should be at the same level of abstraction -- do not mix epics with detailed requirements. For ChemTrack, this might be the feature-level requirements from the SRS.

### Step 2: Identify Scorers

Assign scoring responsibilities:
- **Benefit and Penalty:** Product champion, business analyst, key customer representatives
- **Cost and Risk:** Technical lead, senior developers, architect

### Step 3: Score Independently

Each scorer rates every requirement on their assigned dimensions (1-9 scale). Provide these anchoring guidelines:

| Score | Meaning |
|-------|---------|
| 1 | Minimal -- negligible impact or effort |
| 3 | Low -- minor impact or effort |
| 5 | Moderate -- noticeable impact or effort |
| 7 | High -- significant impact or effort |
| 9 | Critical -- maximum impact or effort |

### Step 4: Resolve Outliers

When scores for a single requirement vary by 4+ points across scorers:
1. Display the scores anonymously
2. Ask the high and low scorers to explain their reasoning
3. Discuss until the group converges (within 2 points)
4. Record the consensus score and the rationale

### Step 5: Calculate Priorities

Apply the priority formula. Sort requirements by priority score descending. Example calculation for ChemTrack:

```
Requirement: Chemical expiration alerting (FR-12)
Benefit = 8, Penalty = 9, Cost = 4, Risk = 3

Value  = (8 × 2) + (9 × 1) = 25
Cost%  = 4 / 85 × 100 = 4.7%
Risk%  = 3 / 62 × 100 = 4.8%

Priority = (25 / 290 × 100) / (4.7 × 1 + 4.8 × 0.5)
         = 8.62 / 7.1
         = 1.21
```

### Step 6: Interpret Results

- **Top tier (highest 30%)** -- Strong candidates for Release 1
- **Middle tier (next 40%)** -- Candidates for Release 1 if capacity allows, otherwise Release 2
- **Bottom tier (lowest 30%)** -- Defer to Release 2 or later

Do not blindly follow the numbers. Review the tiers with stakeholders and adjust if the formula produced a result that violates a known constraint (e.g., a regulatory requirement scored low because of high cost but must be in Release 1).

### Step 7: Document and Communicate

Record the full scoring spreadsheet, the weights used, and any manual overrides with rationale. This becomes the basis for release planning discussions.

---

## Examples

See `examples/sample.md` for a complete value/cost/risk analysis.

Mini example excerpt:

```markdown
| Req ID | Requirement         | Benefit | Penalty | Cost | Risk | Value | Value% | Cost% | Risk% | Priority |
|--------|---------------------|---------|---------|------|------|-------|--------|-------|-------|----------|
| FR-12  | Expiration alerting | 8       | 9       | 4    | 3    | 25    | 8.6%   | 4.7%  | 4.8%  | 1.21     |
| FR-05  | Chemical search     | 9       | 7       | 3    | 2    | 25    | 8.6%   | 3.5%  | 3.2%  | 1.69     |
| FR-18  | Barcode scanning    | 6       | 3       | 7    | 6    | 15    | 5.2%   | 8.2%  | 9.7%  | 0.40     |
```

FR-05 ranks highest: high value, low cost and risk. FR-18 ranks lowest: moderate value, high cost and risk.

## Common Pitfalls

### Pitfall 1: Letting Developers Score Business Value
**Symptom:** Cost and benefit scores come from the same people.

**Consequence:** Technical preferences masquerade as business priorities. Interesting technical work scores high; boring but critical features score low.

**Fix:** Enforce role separation. Customer-side stakeholders score benefit and penalty; development-side stakeholders score cost and risk.

---

### Pitfall 2: Scoring at Mixed Abstraction Levels
**Symptom:** An epic ("Regulatory Compliance Module") is scored alongside a detailed requirement ("Date format validation").

**Consequence:** Epics dominate because they naturally score higher on both benefit and cost. Detailed requirements are drowned out.

**Fix:** Decompose to a consistent level before scoring. All items should represent roughly similar-sized pieces of functionality.

---

### Pitfall 3: Ignoring the Penalty Dimension
**Symptom:** Only benefit is scored; penalty is left blank or scored uniformly.

**Consequence:** Requirements driven by risk avoidance (regulatory compliance, safety) are undervalued because their benefit may appear moderate while their penalty for exclusion is severe.

**Fix:** Always score both benefit and penalty. Penalty captures "what bad thing happens if we do not do this?" which is a distinct dimension from "what good thing happens if we do this?"

---

### Pitfall 4: Treating Priority Scores as Absolute
**Symptom:** "The formula says FR-18 is priority 0.40, so it is out."

**Consequence:** Dependencies, regulatory mandates, or strategic considerations are overridden by a formula that cannot capture all context.

**Fix:** Use priority scores to create tiers using the formula, then apply expert judgment within tiers. The formula is a decision-support tool, not a decision-making tool.

---

### Pitfall 5: Never Revisiting Priorities
**Symptom:** Prioritization done once at project start, never updated.

**Consequence:** Market changes, technical discoveries, or stakeholder changes invalidate the original scores.

**Fix:** Reprioritize at each release boundary or when significant new information emerges.

## References

### Related Skills
- `skills/stakeholder-analysis/SKILL.md` -- Identifies the scorers for benefit/penalty dimensions
- `skills/moscow-prioritization/SKILL.md` -- Simpler prioritization alternative; can be used to validate results
- `skills/requirements-status-tracking/SKILL.md` -- Tracks implementation status of prioritized requirements
- `skills/vision-and-scope/SKILL.md` -- Business objectives provide context for benefit scoring

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 16: First Things First: Setting Requirement Priorities
- Karl Wiegers, "First Things First: Prioritizing Requirements," *Software Development* (1999)

---

**Skill type:** Component
**Dependencies:** References `skills/stakeholder-analysis/SKILL.md`
**Used by:** `skills/moscow-prioritization/SKILL.md`, `skills/requirements-status-tracking/SKILL.md`
