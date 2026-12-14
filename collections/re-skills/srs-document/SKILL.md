---
name: srs-document
description: Build a Software Requirements Specification using a structured template with labeled requirements, data dictionary, and external interfaces. Use when a project requires a formal, baselined requirements document.
intent: >-
  Guide requirements engineers through creating a complete Software Requirements Specification (SRS) document that organizes functional requirements by system feature, documents data requirements, external interfaces, quality attributes, and constraints. Use this when the project demands a formal, reviewable, traceable requirements baseline -- particularly for regulated, contracted, or large-scale systems where informal documentation is insufficient.
type: component
theme: re-artifacts
best_for:
  - "Creating a formal requirements baseline for a project"
  - "Organizing requirements for regulatory or contractual compliance"
  - "Structuring requirements for large systems with multiple subsystems"
scenarios:
  - "My client requires a formal SRS before approving the design phase"
  - "I need to organize 200+ requirements into a coherent, reviewable document"
estimated_time: "4-8 hours (full document); 30-60 min per section"
---


## Purpose
Guide requirements engineers through creating a complete Software Requirements Specification (SRS) that organizes functional requirements by system feature, documents data requirements, external interfaces, quality attributes, and constraints. Use this when the project demands a formal, reviewable, traceable requirements baseline.

This is not a vision document or user story backlog -- it is the definitive specification of *what the system shall do*, organized for review, traceability, and implementation.

## Key Concepts

### What Is an SRS?
An SRS documents:
- **Functional requirements** -- What the system does (organized by feature)
- **Data requirements** -- What data the system stores, processes, and reports
- **External interface requirements** -- How the system connects to users, hardware, other systems, and communications
- **Quality attributes** -- Non-functional requirements (performance, security, usability, etc.)
- **Constraints** -- Design and implementation restrictions

### SRS Organization Strategies

| Strategy | Best For | Example |
|----------|----------|---------|
| **By system feature** | Most projects | "Chemical catalog," "Expiration alerts," "Reporting" |
| **By stimulus/response** | Real-time or embedded systems | "When sensor detects threshold, system triggers alarm" |
| **By use case** | User-interaction-heavy systems | One SRS section per use case |
| **By user class** | Systems with distinct user populations | "Lab technician requirements," "Manager requirements" |
| **By object** | Data-intensive systems | "Customer object," "Order object" |

**Recommendation:** Organize by system feature for most projects. It maps naturally to development and test planning.

### Requirements Labeling

Every requirement needs a unique, persistent identifier. Three approaches:

1. **Sequence numbers** -- FR-1, FR-2, FR-3 (simple, no hierarchy)
2. **Hierarchical numbers** -- 3.2.1, 3.2.2 (shows structure, fragile with insertions)
3. **Hierarchical textual tags** -- CHEMTRACK.CATALOG.SEARCH.1 (self-documenting, verbose)

**Recommendation:** Use hierarchical textual tags for large projects (self-documenting when referenced in design/test documents). Use sequence numbers for small projects.

### Requirement Writing with "Shall"
- **Shall** = mandatory requirement
- **Should** = desirable but not mandatory (use sparingly)
- **Will** = statement of fact about the environment, not a requirement
- **Must** = constraint or regulatory obligation (equivalent to shall)

### The EARS Template
The Easy Approach to Requirements Syntax provides five patterns:

| Pattern | Template | When to Use |
|---------|----------|-------------|
| **Ubiquitous** | The [system] shall [action] | Always-true behavior |
| **Event-driven** | When [trigger], the [system] shall [action] | Response to events |
| **State-driven** | While [state], the [system] shall [action] | Behavior during a condition |
| **Unwanted behavior** | If [condition], then the [system] shall [action] | Error/exception handling |
| **Optional** | Where [feature is included], the [system] shall [action] | Configurable features |

### Anti-Patterns
- **The Novel** -- An SRS written as prose paragraphs. Unstructured, untraceable, unreviewable.
- **Copy-Paste Requirements** -- Duplicating requirements across sections. One change, multiple updates.
- **Ambiguous Shall Statements** -- "The system shall provide a user-friendly interface." Untestable.

## Application

Use `template.md` for the full fill-in structure.

### Step 1: Document Introduction and Context

**1.1 Purpose** -- Who the SRS is for and what it covers.

**1.2 Document Conventions** -- Requirement labeling scheme, priority definitions, formatting standards.

**1.3 Project Scope** -- Brief summary (reference `skills/vision-and-scope/SKILL.md` for detail).

**1.4 References** -- Vision and scope doc, use case doc, business rule catalog, standards.

### Step 2: Write Overall Description

**2.1 Product Perspective** -- How this system fits in its environment. Include a system context diagram (see `skills/context-diagram/SKILL.md`).

**2.2 User Classes and Characteristics** -- Summary from stakeholder analysis (see `skills/stakeholder-analysis/SKILL.md`).

**2.3 Operating Environment** -- Hardware, OS, database, browser requirements.

**2.4 Design and Implementation Constraints** -- Technology mandates, standards compliance, reuse requirements.

**2.5 Assumptions and Dependencies** -- What is assumed true but not verified; external dependencies.

### Step 3: Specify System Features (Functional Requirements)

For each major feature:

```markdown
### 3.x [Feature Name]

#### 3.x.1 Description
[What this feature does and its priority]

#### 3.x.2 Functional Requirements

[FEATURE.FUNCTION.1]: The system shall [requirement statement].
  - Rationale: [Why this requirement exists]
  - Source: [Who requested or requires this]
  - Dependencies: [Other requirements this depends on]
  - Priority: [High / Medium / Low]
  - Business Rules: [BR-IDs that apply]

[FEATURE.FUNCTION.2]: When [trigger], the system shall [action].
  - ...
```

**Quality checks for each requirement:**
- [ ] Uses "shall" for mandatory requirements
- [ ] Is a single, atomic statement (one "shall" per requirement)
- [ ] Is testable (a tester could verify it)
- [ ] Is unambiguous (only one reasonable interpretation)
- [ ] Traces to a business objective or user need
- [ ] Does not dictate design (states *what*, not *how*)

### Step 4: Document Data Requirements

**4.1 Logical Data Model** -- Entity-Relationship Diagram showing key entities and relationships (see `skills/data-dictionary/SKILL.md`).

**4.2 Data Dictionary** -- Definitions of all data elements.

**4.3 Reports** -- Specifications for system-generated reports.

**4.4 Data Integrity** -- Rules for data validation, referential integrity, and retention.

### Step 5: Specify External Interface Requirements

**5.1 User Interfaces** -- Screen layout guidelines, navigation, accessibility requirements. Not wireframes -- those are design. Focus on requirements (e.g., "The system shall comply with WCAG 2.1 Level AA").

**5.2 Hardware Interfaces** -- Connections to hardware devices (printers, scanners, sensors).

**5.3 Software Interfaces** -- APIs, database connections, third-party integrations.

**5.4 Communications Interfaces** -- Protocols, data formats, encryption requirements.

### Step 6: Specify Quality Attributes

Reference `skills/quality-attribute/SKILL.md` for detailed guidance. Include quantified requirements for:
- Performance (response time, throughput)
- Security (authentication, authorization, encryption)
- Availability (uptime targets)
- Usability (task success rates, learnability)
- Reliability (MTBF, error rates)
- Scalability (user counts, data volumes)

### Step 7: Document Constraints

- Technology constraints (mandated platforms, languages)
- Standards compliance (ISO, HIPAA, PCI-DSS)
- Regulatory requirements
- Business constraints (budget, timeline, reuse mandates)

### Step 8: Review and Baseline

- Conduct formal inspection (see `skills/requirements-validation-process/SKILL.md`)
- Resolve all TBDs before baselining
- Establish version control and change control procedures (see `skills/requirements-management-process/SKILL.md`)
- Obtain stakeholder sign-off

---

## Examples

See `examples/sample.md` for an SRS excerpt.

Mini example:

```markdown
### 3.1 Chemical Catalog

#### 3.1.1 Description
The chemical catalog allows lab technicians to search, view, add, and
edit chemical records in the inventory. Priority: High.

#### 3.1.2 Functional Requirements

CHEMTRACK.CATALOG.SEARCH.1: The system shall allow the user to search
for chemicals by name, CAS number, location, or expiration date range.

CHEMTRACK.CATALOG.SEARCH.2: The system shall display search results
within 2 seconds for catalogs of up to 50,000 chemical records.

CHEMTRACK.CATALOG.ADD.1: When the user submits a new chemical entry,
the system shall validate the CAS number against the PubChem database
and reject entries with invalid CAS numbers.
```

## Common Pitfalls

### Pitfall 1: Requirements Written as Design
**Symptom:** "The system shall use a PostgreSQL database with a chemicals table having columns: name VARCHAR(255), cas_number CHAR(12)..."

**Consequence:** The SRS dictates design decisions that should be left to developers.

**Fix:** State the *what*: "The system shall store chemical records including name, CAS number, quantity, location, and expiration date." Let the design specify *how*.

---

### Pitfall 2: Unresolved TBDs at Baseline
**Symptom:** "The system shall support TBD concurrent users" or "Performance target: TBD."

**Consequence:** Developers make assumptions. Those assumptions may be wrong and expensive to fix.

**Fix:** Track TBDs as action items. Every TBD must have an owner and a deadline. Do not baseline with unresolved TBDs.

---

### Pitfall 3: Gold-Plating the SRS
**Symptom:** 500-page document with every conceivable detail for a small project.

**Consequence:** Nobody reads it. Nobody maintains it. It becomes shelfware.

**Fix:** Right-size the SRS to the project. A 20-requirement project does not need a 200-page document. Use only the sections that add value.

---

### Pitfall 4: No Unique Requirement IDs
**Symptom:** Requirements are numbered by section (1, 2, 3) and renumbered when sections change.

**Consequence:** Traceability breaks. Test cases, design docs, and change requests reference stale IDs.

**Fix:** Use persistent, unique identifiers that never change once assigned, even if requirements are deleted or reordered.

## References

### Related Skills
- `skills/vision-and-scope/SKILL.md` -- Upstream document that feeds Section 1 and 2
- `skills/stakeholder-analysis/SKILL.md` -- Feeds user class descriptions
- `skills/use-case/SKILL.md` -- Use cases elaborate system features
- `skills/business-rule/SKILL.md` -- Rules referenced by functional requirements
- `skills/quality-attribute/SKILL.md` -- Detailed quality attribute specification
- `skills/data-dictionary/SKILL.md` -- Data requirements and definitions
- `skills/context-diagram/SKILL.md` -- System context diagram for Section 2.1
- `skills/requirements-traceability/SKILL.md` -- Traceability matrix for SRS requirements
- `skills/requirements-validation-process/SKILL.md` -- Formal review of the SRS

### External Frameworks
- IEEE 830-1998 / ISO/IEC/IEEE 29148:2018 -- SRS standard templates
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 10: Documenting the Requirements
- Alistair Mavin et al., "Easy Approach to Requirements Syntax (EARS)" (2009) -- EARS templates

---

**Skill type:** Component
**Dependencies:** References most other component skills as inputs
**Used by:** `skills/requirements-validation-process/SKILL.md`, `skills/requirements-management-process/SKILL.md`
