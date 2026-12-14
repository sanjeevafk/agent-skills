# Business Rule Examples

## Example: E-Commerce Business Rules

```markdown
# Business Rule Catalog: ShopFast E-Commerce Platform

**Version:** 2.1
**Date:** 2025-06-01
**Author:** Alex Kim

---

## BR-001: Self-Approval Prohibition
- **Type:** Constraint
- **Statement:** An employee cannot approve a purchase order that they
  themselves created.
- **Source:** Finance Policy Manual, Section 2.1 (2024-01)
- **Rationale:** Separation of duties to prevent fraud
- **Related Requirements:** FR-22, FR-23
- **Related Use Cases:** UC-5 (Approve Purchase Order)
- **Volatility:** Stable
- **Effective Date:** 2020-01-01

## BR-002: Volume Discount Calculation
- **Type:** Computation
- **Statement:** Volume discount is calculated as:
  - 0-99 units: 0% discount
  - 100-499 units: 5% discount
  - 500-999 units: 10% discount
  - 1000+ units: 15% discount
  Discount applies to the per-unit price, calculated on total order quantity
  per SKU, not across SKUs.
- **Source:** Sales VP directive, email 2024-03-15 (filed in policy repo)
- **Rationale:** Incentivize larger orders without giving away margin on
  small add-on items
- **Related Requirements:** FR-45, FR-46
- **Related Use Cases:** UC-8 (Calculate Order Total)
- **Volatility:** Annual (reviewed each January with Sales VP)
- **Effective Date:** 2024-04-01

## BR-003: Free Shipping Threshold
- **Type:** Action Enabler
- **Statement:** Orders with a subtotal of $75 or more (after discounts,
  before tax) qualify for free standard shipping.
- **Source:** Marketing Policy, updated quarterly
- **Rationale:** Increase average order value
- **Related Requirements:** FR-50
- **Volatility:** Frequent (threshold changes with promotions)
- **Effective Date:** 2025-01-01

## BR-004: Hazardous Material Surcharge
- **Type:** Constraint
- **Statement:** Products flagged as hazardous materials always incur a $25
  shipping surcharge regardless of order subtotal or shipping promotions.
- **Source:** DOT Hazardous Materials Regulation 49 CFR 172
- **Rationale:** Legal compliance for hazmat shipping costs
- **Related Requirements:** FR-51, FR-52
- **Volatility:** Stable (regulatory)
- **Effective Date:** 2019-01-01

---

## Rule Conflict Matrix

| Rule A | Rule B | Conflict | Resolution |
|--------|--------|----------|------------|
| BR-003 | BR-004 | Free shipping vs hazmat surcharge | BR-004 takes precedence. Hazmat surcharge always applies even if order qualifies for free shipping. Free shipping applies to the non-hazmat portion of the order. |
```

**Why this works:**
- Each rule has a precise, testable statement
- Sources are specific (document name, section, date)
- Volatility helps plan review cycles
- The conflict matrix explicitly resolves the BR-003/BR-004 tension
- Computation rules include the exact formula with boundary conditions
