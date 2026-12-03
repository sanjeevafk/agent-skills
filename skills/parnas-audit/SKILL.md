---
name: parnas-audit
description: First-principles architecture audit and modular redesign grounded in Parnas (1972) information hiding. Separates essential from accidental complexity, audits modules by the single decision each hides, eliminates semi-duplicated types and format conversions, and designs out compensating code. Use when asked to run /parnas-audit, review architecture from first principles, separate essential vs accidental complexity, reduce types and conversions, or redesign module boundaries.
metadata:
  author: sanjeevafk <230678117+sanjeevafk@users.noreply.github.com>
---

# Parnas Architecture Audit (`parnas-audit`)

Audit a codebase scope from first principles using **David Parnas (1972)** (*On the Criteria To Be Used in Decomposing Systems into Modules*): decompose by **decisions that can change**, not by execution steps, and eliminate accidental complexity and compensating code.

> **Safety Gate:** Default to a **read-only architectural report** first. Never execute a broad rewrite without user approval and a passing baseline test suite.

---

## 1. Ground Rules & Mindset

1. **Cartesian Reset**: Do not assume existing modules, wrappers, layers, or types exist for a real product need. Treat the codebase as yours to maintain going forward and justify every concept from the product requirements up.
2. **Information Hiding (Parnas 1972)**: A module earns its boundary only by hiding **one design decision or volatile secret** (e.g., storage engine, wire protocol, pricing rule, external SDK) behind a narrow, stable interface. Flag step-based decompositions (`fetch -> parse -> format -> save`) that leak internal representations across files.
3. **Essential vs. Accidental Complexity**:
   - **Essential**: Required by the domain, physics, or product behavior.
   - **Accidental**: Created by past design choices, premature abstractions, wrapper layers, or split representations.
4. **Core Type Alignment**: Minimize the total count of types, concepts, and notions. Hunt semi-duplicated types (`Input` / `DTO` / `Model` / `Payload` / `View` clones) and boilerplate conversions between formats.

---

## 2. Audit Workflow

### Step 1: Scope & Product Baseline
- Inspect only the requested scope (`<scope>` or target directory/module).
- State the actual **product need** in 2–4 concrete sentences before reading implementation details deeply.
- Identify the test or verification command that proves existing behavior works.

### Step 2: Module-by-Decision Inventory
For every module or major file in scope, determine:
- **Decision hidden**: What single volatile decision or data structure does it encapsulate?
- **Boundary leaks**: Where do callers depend on internal representation, ordering, or format details?
- **Verdict**: `Keep` (hides a real volatile decision), `Merge` (temporal/pass-through split), or `Delete` (no real decision hidden).

### Step 3: Type & Concept Consolidation
- List semi-duplicated types representing the same domain entity across layers.
- Map format-conversion glue (`to_dto`, `from_row`, adapter mappers) that exists solely because modules disagree on shapes.
- Propose the **minimal core type model** that removes conversions without breaking trust boundaries (external HTTP/CLI/DB edges stay validated).

### Step 4: Compensating Code & Redesign
Find all **compensating code**—code written to patch, normalize, retry, or defend against an earlier flawed design:
- For each piece, specify the **root redesign** under which that code would never have been written.
- **No compensating code survives** in the target design; propose deleting or collapsing the root cause even if it reshapes multiple modules, and justify any departure from the current approach.

---

## 3. Required Report Format

Present findings cleanly in this exact structure:

1. **Product Need & Core Type Model**: Essential complexity vs. accidental complexity found; proposed minimal types/concepts.
2. **Modules & Decisions Hidden**: Table mapping `Module | Decision Hidden | Leaks / Step-Split? | Verdict`.
3. **Compensating Code & Redesigns**: Each band-aid cited by `file:line`, why it exists, and the redesign that eliminates it.
4. **Deletion & Refactor Plan**: Exact files, types, wrappers, and functions to delete or merge, plus verification plan.

Wait for explicit user confirmation before applying edits or rewrites. After approved changes, verify with the project's test suite and inspect `git diff` to confirm reduced concept count and zero regressions.
