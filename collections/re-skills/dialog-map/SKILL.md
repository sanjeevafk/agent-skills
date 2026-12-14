---
name: dialog-map
description: Create dialog maps to model user-system navigation flows, screen inventories, and transition rules. Use when requirements involve user interfaces and you need to specify how users move between screens.
intent: >-
  Build dialog maps that model the navigation paths users follow through a system's user interface. Use this to create a screen inventory, define transition rules between screens, and discover missing UI requirements by systematically mapping every navigation path from every screen. Dialog maps connect directly to use cases by showing which screens support which use case steps, and they reveal requirements that use cases miss such as back-navigation, error recovery, and help access.
type: component
theme: re-artifacts
best_for:
  - "Modeling user interface navigation flows and screen transitions"
  - "Discovering missing UI requirements through navigation analysis"
  - "Creating a screen inventory linked to use cases"
scenarios:
  - "Requirements describe what users do but not how they navigate between screens"
  - "I need to ensure every use case step has a corresponding screen and every screen is reachable"
  - "The UI team needs a navigation specification before designing wireframes"
estimated_time: "30-60 min for initial dialog map; iterative refinement"
---


## Purpose
Create dialog maps that model how users navigate through a system's user interface. Use this to build a complete screen inventory, define transition rules between screens, and discover missing UI requirements that use cases and user stories typically omit.

This is not a wireframe or visual design -- it is a navigation model showing which screens exist, what actions are available on each screen, and where each action takes the user.

## Key Concepts

### Dialog Map Elements

| Element | Symbol | Description |
|---------|--------|-------------|
| Dialog box / Screen | Rounded rectangle | A distinct screen, page, or dialog the user interacts with |
| Navigation path | Arrow | A transition from one screen to another |
| Action trigger | Label on arrow | User action or system event that causes the transition |
| Decision point | Diamond | A branch based on a condition (e.g., role-based routing) |
| Start point | Filled circle | Entry point into the system or subsystem |
| End point | Bullseye | Exit point (logout, close, completion) |
| Subprocess | Double-bordered rectangle | A group of screens modeled in a separate dialog map |

### Screen Inventory

A screen inventory catalogs every distinct screen in the system:

| Screen ID | Screen Name | Purpose | Parent Screen | Access Roles |
|-----------|------------|---------|---------------|-------------|
| SCR-01 | Login | Authenticate user | None (entry) | All |
| SCR-02 | Dashboard | Show summary and navigation | Login | All authenticated |
| SCR-03 | Chemical Search | Search and filter chemicals | Dashboard | Technician, EHS Officer |

### Transition Rules

Each arrow in the dialog map has a transition rule:

```
From: [Source Screen]
To: [Target Screen]
Trigger: [User action or system event]
Guard: [Condition that must be true]
Action: [What happens during the transition]
```

### Relating Dialog Maps to Use Cases

Each use case step maps to one or more screens:

| Use Case Step | Screen | User Action on Screen |
|--------------|--------|----------------------|
| UC-3 Step 1: Technician selects "Add Chemical" | Dashboard (SCR-02) | Click "Add Chemical" button |
| UC-3 Step 2: System displays entry form | Add Chemical Form (SCR-04) | System navigates to form |
| UC-3 Step 3: Technician enters chemical data | Add Chemical Form (SCR-04) | Fill fields, click "Save" |
| UC-3 Step 4: System validates and saves | Confirmation (SCR-05) | System displays confirmation |

### Why This Works

Dialog maps expose navigation requirements that other techniques miss:
- "What happens when the user presses Back from the confirmation screen?"
- "Can the user navigate directly from Search Results to Edit, or must they go through View first?"
- "Which screens need a Cancel button and where does Cancel go?"
- "What error screens exist and how does the user recover from them?"

### Anti-Patterns
- **Dead-End Screens** -- A screen with no outgoing navigation (user is trapped)
- **Unreachable Screens** -- A screen with no incoming navigation (how does the user get there?)
- **Missing Error Paths** -- Only modeling the happy-path navigation; ignoring validation failures and error recovery
- **Screen Bloat** -- Every minor variation as a separate screen instead of using conditional content on one screen

## Application

Use `template.md` for the fill-in structure.

### Step 1: Inventory Screens from Use Cases

Walk through each use case and list every distinct screen the user interacts with:
- Entry screens (login, landing page)
- Task screens (forms, search, list views)
- Confirmation and result screens
- Error and help screens
- Settings and profile screens

### Step 2: Build the Screen Inventory Table

For each screen, document:
- Unique screen ID
- Descriptive name
- Primary purpose
- Which use cases reference this screen
- Which user roles can access this screen

### Step 3: Map Navigation Paths

For each screen, identify all the ways a user can leave it:
- Primary action (submit, save, search)
- Secondary actions (cancel, back, help)
- System-initiated transitions (timeout, error redirect)
- Role-based routing (admin goes to dashboard A, user goes to dashboard B)

### Step 4: Define Transition Rules

For each navigation path, specify:
- Trigger: What user action or event causes the transition?
- Guard: What conditions must hold? (e.g., form is valid, user has permission)
- Action: What processing occurs during the transition? (e.g., save data, send notification)

### Step 5: Draw the Dialog Map

Arrange screens and arrows:
1. Place the entry point at the top or left
2. Flow primary paths left to right or top to bottom
3. Show alternate and error paths branching off
4. Mark decision points where navigation depends on conditions
5. Ensure every screen has at least one incoming and one outgoing path (except entry and exit)

### Step 6: Validate Completeness

- [ ] Every use case step maps to a screen in the dialog map
- [ ] Every screen has at least one incoming path (except entry)
- [ ] Every screen has at least one outgoing path (except exit)
- [ ] Error and exception flows from use cases have corresponding navigation paths
- [ ] Cancel and Back navigation is defined for every screen where applicable
- [ ] Role-based access is marked on every screen
- [ ] Help access is defined (global or screen-specific)
- [ ] Timeout behavior is specified for screens that handle sensitive data

### Step 7: Derive UI Requirements

For each screen, derive requirements:
```
The system shall display [Screen Name] showing [content].
When the user [action] on [Screen Name], the system shall navigate to [Target Screen].
If [error condition] on [Screen Name], the system shall display [error message] and [recovery path].
```

---

## Examples

See `examples/sample.md` for a complete dialog map specification for ChemTrack.

Mini example (textual representation):

```
[Login] --valid credentials--> [Dashboard]
[Login] --invalid credentials--> [Login] (show error message)
[Dashboard] --click "Add Chemical"--> [Add Chemical Form]
[Dashboard] --click "Search"--> [Chemical Search]
[Add Chemical Form] --submit valid data--> [Confirmation]
[Add Chemical Form] --cancel--> [Dashboard]
[Add Chemical Form] --validation error--> [Add Chemical Form] (show errors)
[Confirmation] --click "OK"--> [Dashboard]
[Chemical Search] --select result--> [Chemical Detail]
[Chemical Detail] --click "Edit"--> [Edit Chemical Form]
[Chemical Detail] --click "Back"--> [Chemical Search]
```

## Common Pitfalls

### Pitfall 1: Only Modeling the Happy Path
**Symptom:** Dialog map shows the ideal navigation sequence but not what happens when the user makes mistakes, cancels, or encounters errors.

**Consequence:** Error recovery screens and navigation are designed ad hoc during development, resulting in inconsistent user experience.

**Fix:** For every screen, ask: "What if the user cancels? What if validation fails? What if authorization fails? What if a timeout occurs?" Add paths for each.

---

### Pitfall 2: No Back Navigation
**Symptom:** Dialog map shows forward navigation but no way to go back.

**Consequence:** Users get frustrated when they cannot return to previous screens. Developers add Back buttons inconsistently.

**Fix:** Explicitly define Back/Cancel navigation for every screen. Specify whether Back means "return to previous screen" or "return to a specific screen."

---

### Pitfall 3: Missing Screen Inventory
**Symptom:** Dialog map is drawn but there is no formal list of screens with IDs, purposes, and role access.

**Consequence:** Screens get duplicated, named inconsistently, or forgotten during implementation.

**Fix:** Maintain a screen inventory table alongside the dialog map. Every screen in the diagram must appear in the inventory.

---

### Pitfall 4: Confusing Dialog Map with Wireframe
**Symptom:** Dialog map includes detailed layout, colors, fonts, and widget placement.

**Consequence:** Time spent on visual design too early; navigation requirements obscured by design details.

**Fix:** Dialog maps show only screens (as labeled boxes) and transitions (as labeled arrows). Visual design comes later, informed by the dialog map. For prototyping, see `skills/prototyping-strategy/SKILL.md`.

## References

### Related Skills
- `skills/use-case/SKILL.md` -- Use case steps map directly to screens in the dialog map
- `skills/prototyping-strategy/SKILL.md` -- Dialog maps inform prototype design and scope
- `skills/srs-document/SKILL.md` -- Dialog maps appear in the SRS analysis models appendix
- `skills/data-modeling/SKILL.md` -- Screens display and manipulate entities from the data model

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 12: A Picture Is Worth 1024 Words (dialog maps)
- Larry Constantine & Lucy Lockwood, *Software for Use* (1999) -- Essential use cases and UI modeling
- Alan Cooper, *About Face* (2014) -- Goal-directed design and navigation patterns

---

**Skill type:** Component
**Dependencies:** References `skills/use-case/SKILL.md`, `skills/data-modeling/SKILL.md`
**Used by:** `skills/prototyping-strategy/SKILL.md`, `skills/srs-document/SKILL.md`
