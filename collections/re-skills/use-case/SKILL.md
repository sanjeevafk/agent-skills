---
name: use-case
description: Write structured use case specifications with triggers, flows, and exceptions. Use when documenting user-system interactions that require detailed behavioral specification beyond what user stories provide.
intent: >-
  Create detailed use case specifications that capture how users interact with a system to achieve specific goals. Each use case documents the actor, preconditions, trigger, normal flow, alternative flows, exceptions, and postconditions. Use this when user stories are insufficient for capturing complex interaction sequences, branching logic, or exception handling -- particularly for systems with regulatory, safety, or high-reliability requirements.
type: component
theme: re-artifacts
best_for:
  - "Documenting complex user-system interactions with multiple paths"
  - "Capturing exception handling and error scenarios systematically"
  - "Specifying behavior for regulated or safety-critical systems"
scenarios:
  - "I need to specify how a pharmacist processes a prescription with all the validation steps and error cases"
  - "The user story is too simple to capture the branching logic -- I need a full use case"
estimated_time: "15-30 min per use case"
---


## Purpose
Create detailed use case specifications that capture how users interact with a system to achieve specific goals. Each use case documents the actor, preconditions, trigger, normal flow, alternative flows, exceptions, and postconditions. Use this when user stories are insufficient for capturing complex interaction sequences, branching logic, or exception handling.

This is not a user story -- it is a more detailed behavioral specification that describes the full conversation between a user and the system, including what happens when things go wrong.

## Key Concepts

### Use Case vs. User Story
Both capture user needs, but at different levels of detail:

| Dimension | User Story | Use Case |
|-----------|-----------|----------|
| Detail level | Brief (1-3 sentences) | Detailed (full flow) |
| Exception handling | Minimal | Comprehensive |
| Format | As a / I want / So that | Structured template with steps |
| Best for | Agile backlogs, conversation starters | Complex flows, regulated systems |
| When to use | Most features | Complex interactions, safety-critical paths |

**Rule of thumb:** Start with user stories. Escalate to use cases when the interaction has 3+ alternative flows or the domain requires detailed exception handling.

### Use Case Anatomy
A use case has these elements:

- **Use Case ID** -- Unique identifier (UC-1, UC-2, etc.)
- **Use Case Name** -- Verb phrase describing the goal (e.g., "Process Prescription")
- **Primary Actor** -- Who initiates the interaction
- **Preconditions** -- What must be true before the use case starts
- **Trigger** -- What event starts the use case
- **Normal Flow** -- The "happy path" step-by-step sequence
- **Alternative Flows** -- Valid variations from the normal flow
- **Exceptions** -- Error conditions and how the system handles them
- **Postconditions** -- What is true after successful completion
- **Business Rules** -- Rules that govern behavior within the use case (reference `skills/business-rule/SKILL.md`)
- **Priority** -- High / Medium / Low
- **Frequency** -- How often this use case occurs

### Levels of Use Cases
- **Summary level (kite)** -- High-level business processes spanning multiple sessions (e.g., "Manage Chemical Inventory")
- **User goal level (sea level)** -- A single user goal in one session (e.g., "Add Chemical to Inventory") -- **most common**
- **Subfunction level (fish)** -- Reusable steps shared across use cases (e.g., "Authenticate User")

### Anti-Patterns
- **The Mega Use Case** -- One use case with 30 steps covering everything. Split into multiple use cases at user goal level.
- **Implementation in Disguise** -- Steps that describe UI widgets ("Click the blue button in the top-right corner"). Keep steps technology-neutral.
- **Missing Exceptions** -- Normal flow only, no alternative or exception handling. This is where most bugs hide.

## Application

Use `template.md` for the full fill-in structure.

### Step 1: Identify Use Cases

Start from your stakeholder analysis and user classes:
1. For each user class, list their goals when interacting with the system
2. Each goal at "sea level" becomes a candidate use case
3. Name each use case with a verb phrase: "Place Order," "Generate Report," "Register New Chemical"

**Identification techniques:**
- Derive from user stories (one complex user story may expand into one use case)
- Derive from event list (each business/signal/temporal event suggests a use case)
- Derive from context diagram (each data flow suggests interactions)
- Ask users: "What do you come to the system to accomplish?"

### Step 2: Write the Normal Flow

Write the happy path as numbered steps:
1. Each step is one actor-system exchange
2. Actor does something, system responds (or vice versa)
3. Keep steps at a consistent level of abstraction
4. Use active voice: "The system displays..." not "The list is displayed"

**Step format:**
```
1. The pharmacist scans the prescription barcode.
2. The system retrieves the prescription details and displays patient name,
   medication, dosage, and prescriber.
3. The pharmacist verifies the patient identity.
4. The system checks for drug interactions against the patient's medication history.
5. The system displays "No interactions found."
6. The pharmacist confirms the prescription fill.
7. The system records the fill, updates inventory, and prints the label.
```

### Step 3: Identify Alternative Flows

For each step in the normal flow, ask:
- "What else could happen here?"
- "What if the user makes a different choice?"
- "What if the data is different?"

Name each alternative flow and reference the step it branches from:
```
Alternative Flow 3a: Patient identity cannot be verified
  At step 3, if the patient cannot provide valid ID:
  3a.1 The pharmacist selects "Hold Prescription"
  3a.2 The system marks the prescription as "Pending Verification"
  3a.3 The use case ends
```

### Step 4: Identify Exceptions

For each step, ask:
- "What could go wrong?"
- "What if the system is unavailable?"
- "What if the data is invalid or missing?"

```
Exception 4a: Drug interaction detected
  At step 4, if the system detects a drug interaction:
  4a.1 The system displays the interaction warning with severity level
  4a.2 The pharmacist reviews the interaction details
  4a.3 The pharmacist contacts the prescriber for authorization
  4a.4 If authorized, the pharmacist enters the override code and
       the use case resumes at step 6
  4a.5 If not authorized, the pharmacist rejects the prescription
       and the use case ends
```

### Step 5: Define Pre and Postconditions

**Preconditions:** What must be true *before* the use case can start. These are not tested by the use case -- they are assumed.
```
Preconditions:
- Pharmacist is logged in with valid credentials
- Prescription exists in the system (entered by intake staff)
```

**Postconditions:** What is guaranteed to be true *after* successful completion.
```
Postconditions:
- Prescription status is "Filled"
- Inventory count for the medication is decremented
- Fill record is logged with pharmacist ID and timestamp
- Label is printed
```

### Step 6: Review the Use Case

Quality checks:
- [ ] Every step has a clear actor (user or system)
- [ ] Normal flow achieves the stated goal
- [ ] All alternative flows are explored (ask "what else?" at each step)
- [ ] All exception flows have defined system behavior (no "TBD" for error handling)
- [ ] Preconditions are things the use case *assumes*, not things it *tests*
- [ ] Postconditions are verifiable outcomes
- [ ] Steps are technology-neutral (no UI-specific language)
- [ ] Use case is at user-goal level (not too high, not too low)

---

## Examples

See `examples/sample.md` for complete use case examples.

Mini example excerpt:

```markdown
**UC-3: Add Chemical to Inventory**
- **Actor:** Lab Technician
- **Trigger:** Technician receives new chemical shipment
- **Normal Flow:**
  1. Technician selects "Add Chemical"
  2. System displays the chemical entry form
  3. Technician enters chemical name, CAS number, quantity, location, expiration date
  4. System validates the CAS number against the chemical database
  5. System confirms the entry and assigns an inventory ID
- **Alternative Flow 3a:** Chemical already exists in inventory
  - System prompts to update quantity instead of creating new entry
- **Exception 4a:** Invalid CAS number
  - System displays error, technician corrects or enters manually
```

## Common Pitfalls

### Pitfall 1: No Exceptions Documented
**Symptom:** Every use case is a sunny-day scenario with no error handling.

**Consequence:** Developers invent error handling at coding time, inconsistently. Testers have no basis for negative test cases.

**Fix:** For every step in the normal flow, ask "what could go wrong?" Document at least 2-3 exceptions per use case.

---

### Pitfall 2: Implementation Details in Steps
**Symptom:** "User clicks the Submit button in the top-right corner of the modal dialog."

**Consequence:** Use case is coupled to a specific UI design. Any UI change invalidates the requirement.

**Fix:** Keep steps technology-neutral: "User submits the form." Let the UI designer decide the mechanism.

---

### Pitfall 3: Too Many Steps
**Symptom:** A single use case with 25+ steps in the normal flow.

**Consequence:** The use case is too complex to review, test, or implement as a unit.

**Fix:** If the normal flow exceeds 10-12 steps, look for natural breakpoints and split into separate use cases. Use "include" relationships for shared subfunctions.

---

### Pitfall 4: Actors Are Systems, Not People
**Symptom:** "The API calls the service" -- actors should be humans or external systems with goals.

**Consequence:** Use cases become system design documents instead of requirements.

**Fix:** Actors should be people (roles) or external systems that have goals. Internal system components are not actors.

## References

### Related Skills
- `skills/user-story-re/SKILL.md` -- Simpler format for capturing user needs; use cases provide more detail
- `skills/business-rule/SKILL.md` -- Business rules referenced within use case steps
- `skills/acceptance-criteria/SKILL.md` -- Acceptance criteria can be derived from use case flows
- `skills/state-modeling/SKILL.md` -- Complex use cases may need state diagrams to model object lifecycles

### External Frameworks
- Alistair Cockburn, *Writing Effective Use Cases* (2000) -- Definitive guide to use case levels and format
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 8: Understanding User Requirements
- Ivar Jacobson, *Object-Oriented Software Engineering* (1992) -- Origin of use case concept

---

**Skill type:** Component
**Dependencies:** References `skills/business-rule/SKILL.md`, `skills/stakeholder-analysis/SKILL.md`
**Used by:** `skills/requirements-analysis-process/SKILL.md`, `skills/srs-document/SKILL.md`
