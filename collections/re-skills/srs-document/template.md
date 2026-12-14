# SRS Document Template

Use this template to create a Software Requirements Specification.

## Provenance
Adapted from the SRS template in *Software Requirements, Third Edition* by Karl Wiegers and Joy Beatty, based on IEEE 830 / ISO/IEC/IEEE 29148.

## Template

```markdown
# Software Requirements Specification: [Project Name]

**Version:** [x.y]
**Date:** [YYYY-MM-DD]
**Author:** [Name]
**Status:** [Draft | Under Review | Approved | Baselined]

---

## 1. Introduction

### 1.1 Purpose
[Describe the purpose of this SRS and its intended audience.]

### 1.2 Document Conventions
[Describe labeling conventions, priority definitions, and formatting standards.]
- Requirement IDs: [Scheme used, e.g., PRODUCT.FEATURE.FUNCTION.N]
- Priority levels: High / Medium / Low
- "Shall" = mandatory; "Should" = desirable; "Will" = statement of fact

### 1.3 Project Scope
[Brief summary of the project scope. Reference the Vision and Scope document.]

### 1.4 References
- [Vision and Scope Document, version X]
- [Use Case Document, version X]
- [Business Rule Catalog, version X]
- [Applicable standards]

---

## 2. Overall Description

### 2.1 Product Perspective
[How this system fits into its environment. Include system context diagram.]

### 2.2 User Classes and Characteristics
[Summary of user classes from stakeholder analysis.]

| User Class | Priority | Description | Technical Skill | Frequency |
|-----------|----------|-------------|-----------------|-----------|
| [Name] | Favored/Disfavored | [Description] | [Level] | [Frequency] |

### 2.3 Operating Environment
[Hardware, OS, database, browser, network requirements.]

### 2.4 Design and Implementation Constraints
[Technology mandates, standards, reuse requirements.]

### 2.5 Assumptions and Dependencies
- [Assumption 1]
- [Dependency 1]

---

## 3. System Features

### 3.1 [Feature Name]

#### 3.1.1 Description
[What this feature does. Priority: High/Medium/Low.]

#### 3.1.2 Functional Requirements

**[PRODUCT.FEATURE.FUNCTION.1]:** The system shall [requirement].
- Rationale: [Why]
- Source: [Who]
- Priority: [H/M/L]
- Business Rules: [BR-IDs]

*(Repeat for each requirement within this feature)*

*(Repeat Section 3.x for each system feature)*

---

## 4. Data Requirements

### 4.1 Logical Data Model
[Entity-Relationship Diagram or class diagram]

### 4.2 Data Dictionary
[See skills/data-dictionary for format]

### 4.3 Reports
[Report specifications]

### 4.4 Data Acquisition, Integrity, Retention, and Disposal
[Data validation rules, retention periods, disposal requirements]

---

## 5. External Interface Requirements

### 5.1 User Interfaces
[UI requirements -- not wireframes, but behavioral and accessibility requirements]

### 5.2 Hardware Interfaces
[Connections to hardware devices]

### 5.3 Software Interfaces
[APIs, databases, third-party system integrations]

### 5.4 Communications Interfaces
[Protocols, data formats, encryption]

---

## 6. Quality Attributes
[Quantified non-functional requirements. See skills/quality-attribute.]

### 6.1 Performance
### 6.2 Security
### 6.3 Availability
### 6.4 Usability
### 6.5 Reliability
### 6.6 Scalability

---

## 7. Internationalization and Localization Requirements
[Language, currency, date format, cultural adaptation requirements]

---

## 8. Other Requirements
[Any requirements not covered above]

---

## Appendix A: Glossary
[Domain-specific terms and definitions]

## Appendix B: Analysis Models
[DFDs, state diagrams, decision tables, etc.]
```

## Notes
- Every requirement must have a unique, persistent ID.
- Every requirement must use "shall" for mandatory behavior.
- Each requirement should be a single, atomic, testable statement.
- Do not include requirements you cannot verify.
