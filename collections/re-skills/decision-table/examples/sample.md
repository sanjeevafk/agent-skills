# Decision Table Examples

## Example 1: Chemical Disposal Authorization

```markdown
# Decision Table: Chemical Disposal Authorization

**Source:** BR-019 (Disposal Approval Rules), BR-020 (Hazmat Documentation)

---

## Conditions and Actions

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 | Rule 5 | Rule 6 | Rule 7 | Rule 8 |
|---|--------|--------|--------|--------|--------|--------|--------|--------|
| **Conditions** | | | | | | | | |
| Chemical is hazardous? | Y | Y | Y | Y | N | N | N | N |
| Quantity > 5 kg? | Y | Y | N | N | Y | Y | N | N |
| Chemical is expired? | Y | N | Y | N | Y | N | Y | N |
| **Actions** | | | | | | | | |
| Require EHS officer approval | X | X | X | X | | | | |
| Require lab director approval | X | X | | | | | | |
| Technician can self-authorize | | | | | X | X | X | X |
| Generate hazmat disposal form | X | X | X | X | | | | |
| Generate standard disposal form | | | | | X | X | X | X |
| Flag for regulatory reporting | X | | X | | | | | |
| Queue for routine disposal | | X | | X | X | X | X | X |
| Priority disposal (immediate) | X | | X | | | | | |

## Completeness Check
- Number of conditions: 3
- Expected rules: 2^3 = 8
- Actual rules: 8
- Missing rules: None
- Contradictions: None

## Key Observations
- Hazardous chemicals always require EHS approval and hazmat forms (Rules 1-4)
- Large hazardous quantities add lab director approval (Rules 1-2)
- Expired hazardous chemicals are flagged for regulatory reporting and
  get priority disposal (Rules 1, 3)
- Non-hazardous chemicals always allow technician self-authorization (Rules 5-8)

## Derived Requirements
- CT.DISP.1: When a chemical is hazardous, the system shall require EHS
  officer approval before processing disposal.
- CT.DISP.2: When a chemical is hazardous and quantity exceeds 5 kg, the
  system shall additionally require lab director approval.
- CT.DISP.3: When disposing a hazardous chemical, the system shall generate
  a hazmat disposal form per EPA requirements.
- CT.DISP.4: When a hazardous chemical is expired, the system shall flag it
  for regulatory reporting and assign priority (immediate) disposal status.
- CT.DISP.5: When a chemical is non-hazardous, the system shall allow the
  lab technician to self-authorize disposal.
```

**Why this works:**
- All 8 combinations are accounted for (2^3 = 8)
- Every rule has at least one action
- Complex interactions are visible (expired + hazardous + large = maximum approval + priority)
- Derived requirements are specific, testable shall-statements

---

## Example 2: Extended-Entry Decision Table

```markdown
# Decision Table: Shipping Cost Calculation

**Source:** BR-003 (Free Shipping), BR-004 (Hazmat Surcharge), BR-022 (International)

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 | Rule 5 | Rule 6 |
|---|--------|--------|--------|--------|--------|--------|
| **Conditions** | | | | | | |
| Order total | < $75 | < $75 | >= $75 | >= $75 | >= $75 | < $75 |
| Destination | Domestic | International | Domestic | International | Domestic | International |
| Contains hazmat? | -- | -- | N | N | Y | -- |
| **Actions** | | | | | | |
| Standard shipping ($5) | X | | | | | |
| International shipping ($15) | | X | | | | X |
| Free shipping | | | X | | | |
| Free domestic + intl surcharge | | | | X | | |
| Hazmat surcharge ($25) | | | | | X | |
| Shipping total formula | $5 | $15 | $0 | $15 | $25 | $15 |

Note: Rules 1-2 and 6 use "--" for hazmat because the order total is
below $75, so shipping is charged regardless. Hazmat surcharge on top
of paid shipping is handled by Rules 1/2/6 + $25 (not shown -- needs
additional rows if hazmat + small order + domestic/intl combos are possible).
```

**This example surfaces a gap:** What about orders < $75 that contain hazardous materials? The current table does not address that scenario. This is exactly the kind of missing requirement that decision tables are designed to expose.
