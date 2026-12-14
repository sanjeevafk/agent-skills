---
name: data-modeling
description: Create entity-relationship diagrams (ERDs) to model data entities, attributes, and relationships. Use when requirements involve structured data and you need to visualize how entities relate to each other.
intent: >-
  Build entity-relationship diagrams that identify the key data entities in a system, define their attributes, and specify the relationships (including cardinality and participation constraints) between them. Use this to translate requirements and use cases into a visual data model that exposes missing requirements, clarifies data ownership, and provides a bridge between business understanding and database design. Connects to the data dictionary for detailed attribute definitions.
type: component
theme: re-artifacts
best_for:
  - "Visualizing data entities and their relationships from requirements"
  - "Discovering missing requirements through data structure analysis"
  - "Communicating data architecture to developers and stakeholders"
scenarios:
  - "Requirements mention several data objects but nobody has mapped how they relate to each other"
  - "I need to verify that use cases account for all entity relationships and constraints"
  - "The development team needs a conceptual data model before designing the database"
estimated_time: "45-90 min for initial ERD; iterative refinement"
---


## Purpose
Create entity-relationship diagrams (ERDs) that identify the key data entities, define their attributes, and specify the relationships between them. Use this to translate natural-language requirements and use cases into a formal visual model that exposes hidden assumptions and missing requirements.

This is a conceptual data model, not a physical database schema. It captures what data the system must manage and how pieces of data relate, independent of the technology used to store them.

## Key Concepts

### ERD Notation Styles

**Chen Notation (conceptual, good for stakeholder communication):**

| Symbol | Meaning |
|--------|---------|
| Rectangle | Entity |
| Ellipse | Attribute |
| Diamond | Relationship |
| Line | Connection between entity and relationship |
| Double rectangle | Weak entity (depends on another entity for identity) |
| Underlined attribute | Primary key |

**Crow's Foot Notation (compact, preferred by developers):**

| Symbol | Meaning |
|--------|---------|
| Rectangle | Entity (attributes listed inside) |
| Line with crow's foot (trident) | "Many" side of relationship |
| Line with single bar | "One" side of relationship |
| Circle on line | Optional participation (zero) |
| Bar on line | Mandatory participation (one) |

### Cardinality and Participation

Cardinality defines how many instances of one entity relate to another:

| Cardinality | Meaning | Example |
|-------------|---------|---------|
| 1:1 | One to one | Each lab has exactly one director |
| 1:N | One to many | One lab contains many chemicals |
| M:N | Many to many | Many chemicals can be in many experiments |

Participation defines whether the relationship is mandatory or optional:
- **Total (mandatory):** Every instance must participate (a chemical must belong to a lab)
- **Partial (optional):** An instance may or may not participate (a chemical may or may not be linked to an experiment)

### Identifying Entities from Requirements

Entities are the persistent "things" the system must track. To find them:
1. **Nouns in requirements** -- Chemical, Lab, User, Report, Alert
2. **Subjects and objects in use cases** -- "The technician adds a *chemical*" (chemical is an entity)
3. **Data that has its own identity** -- If it has a unique identifier, it is likely an entity
4. **Data that has its own attributes** -- If you can describe properties of it, it is likely an entity

**Not entities:**
- Attributes of entities (chemical_name is an attribute, not an entity)
- Actions or processes (search, generate, approve)
- Roles that are really attributes of a User entity

### Why This Works

ERDs force you to answer questions that natural-language requirements leave ambiguous:
- "Can a chemical exist without belonging to a storage location?" (participation constraint)
- "Can one alert be for multiple chemicals?" (cardinality)
- "Does a disposed chemical still have a relationship to the lab?" (lifecycle implications)

Every relationship on the ERD implies functional requirements: if Chemical relates to StorageLocation, there must be requirements to create, read, update, and dissolve that relationship.

### Anti-Patterns
- **God Entity** -- One entity (e.g., "Record") with 50 attributes that should be decomposed into multiple entities
- **Missing Relationship Constraints** -- Drawing a line between entities without specifying cardinality or participation
- **Premature Physical Design** -- Including junction tables, foreign keys, or indexes at the conceptual stage
- **Orphan Entities** -- An entity with no relationships to any other entity (why is it in this system?)

## Application

Use `template.md` for the fill-in structure.

### Step 1: Inventory Candidate Entities

Scan requirements documents, use cases, and user stories. List every noun that represents a persistent data object the system manages:
- Objects that users create or manipulate
- Objects the system generates (reports, alerts, logs)
- Reference data (categories, locations, units)
- External entities that the system must track

For ChemTrack: Chemical, StorageLocation, Lab, User, ExpirationAlert, ComplianceReport, HazardClass, Experiment.

### Step 2: Define Attributes for Each Entity

For each entity, list the attributes it possesses. Mark the primary key (unique identifier):
- Use the data dictionary (`skills/data-dictionary/SKILL.md`) for detailed attribute definitions
- At this stage, list attribute names and mark keys; detailed formats belong in the data dictionary

### Step 3: Identify Relationships

For each pair of entities, ask: "Does an instance of Entity A relate to an instance of Entity B?"
- Name the relationship with a verb phrase: Chemical *is stored in* StorageLocation
- Determine cardinality: one chemical is stored in one location (1:1) or one location holds many chemicals (1:N)?
- Determine participation: must every chemical have a storage location (total) or can some be unassigned (partial)?

### Step 4: Resolve Many-to-Many Relationships

M:N relationships often hide an associative entity with its own attributes:
- Chemical M:N Experiment becomes Chemical 1:N ExperimentChemical N:1 Experiment
- ExperimentChemical has its own attributes: quantity_used, date_added_to_experiment

### Step 5: Identify Weak Entities

A weak entity depends on another entity for its identity:
- ExpirationAlert depends on Chemical (no chemical, no alert)
- If the parent is deleted, the weak entity must also be deleted or reassigned

### Step 6: Draw the ERD

Using either Chen or crow's foot notation:
1. Place entities as rectangles
2. Draw relationships between them
3. Label cardinality and participation on each line
4. Mark primary keys and foreign keys (crow's foot) or underline keys (Chen)

### Step 7: Validate Against Use Cases

Walk through each use case and verify:
- [ ] Every data object referenced in use cases has a corresponding entity
- [ ] Every relationship implied by use case steps is captured in the ERD
- [ ] Cardinality matches business rules (e.g., "each chemical must be in exactly one location")
- [ ] Participation constraints match requirements (e.g., "a chemical may optionally link to an SDS")
- [ ] No entity is orphaned (every entity participates in at least one relationship)
- [ ] ERD is consistent with the data dictionary (`skills/data-dictionary/SKILL.md`)

---

## Examples

See `examples/sample.md` for a complete ERD specification for ChemTrack.

Mini example (crow's foot textual representation):

```
Lab ||--o{ Chemical : "stores"
Chemical ||--|| StorageLocation : "is stored in"
Chemical }o--o{ Experiment : "is used in"
Chemical ||--o{ ExpirationAlert : "triggers"
User ||--o{ Chemical : "manages"
```

Reading: A Lab stores zero or more Chemicals. A Chemical is stored in exactly one StorageLocation. A Chemical can be used in zero or more Experiments, and an Experiment can use zero or more Chemicals. A Chemical triggers zero or more ExpirationAlerts.

## Common Pitfalls

### Pitfall 1: Skipping Cardinality Analysis
**Symptom:** ERD shows entities connected by lines but no cardinality or participation markings.

**Consequence:** Developers must guess relationship constraints. One developer assumes 1:1, another assumes 1:N. The database design is inconsistent.

**Fix:** Every relationship line must have cardinality (1:1, 1:N, M:N) and participation (mandatory/optional) specified on both ends.

---

### Pitfall 2: God Entity
**Symptom:** One entity has 30+ attributes covering multiple concepts (chemical info, storage info, alert info, audit info all in one entity).

**Consequence:** High coupling, difficult maintenance, unclear ownership.

**Fix:** Decompose into separate entities. If a group of attributes can have its own identity and lifecycle, it is a separate entity.

---

### Pitfall 3: Ignoring M:N Resolution
**Symptom:** ERD shows a direct M:N relationship between two entities with no associative entity.

**Consequence:** Attributes that belong to the relationship (quantity_used, date_assigned) have nowhere to live.

**Fix:** Resolve M:N into two 1:N relationships through an associative entity. Add relationship-specific attributes to the associative entity.

---

### Pitfall 4: ERD-Data Dictionary Disconnect
**Symptom:** ERD shows entities and attributes but the data dictionary defines different or additional elements.

**Consequence:** Two sources of truth that contradict each other.

**Fix:** ERD entities and attributes must map one-to-one with data dictionary entries. Review both together. See `skills/data-dictionary/SKILL.md`.

## References

### Related Skills
- `skills/data-dictionary/SKILL.md` -- Detailed attribute definitions for every entity and attribute in the ERD
- `skills/use-case/SKILL.md` -- Use cases identify entities and relationships through actor-system interactions
- `skills/srs-document/SKILL.md` -- ERD appears in the SRS as part of the analysis models appendix
- `skills/state-modeling/SKILL.md` -- State models capture lifecycle behavior of key entities in the ERD

### External Frameworks
- Peter Chen, "The Entity-Relationship Model -- Toward a Unified View of Data" (1976) -- Original ERD notation
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 13: Specifying Data Requirements
- Gordon Everest, "Basic Data Structure Models Explained with a Common Example" (1976) -- Crow's foot notation origins

---

**Skill type:** Component
**Dependencies:** References `skills/data-dictionary/SKILL.md`, `skills/use-case/SKILL.md`
**Used by:** `skills/srs-document/SKILL.md`, `skills/requirements-analysis-process/SKILL.md`
