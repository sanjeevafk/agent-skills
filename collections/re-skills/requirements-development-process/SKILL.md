---
name: requirements-development-process
description: Orchestrate the complete requirements development lifecycle from vision through validation. Use when starting a new project or feature set and need a structured end-to-end requirements process.
intent: >-
  Guide requirements engineers through the complete requirements development lifecycle -- from establishing the project foundation (vision, stakeholders, scope) through elicitation, analysis, specification, and validation. This is the meta-workflow that orchestrates all four subdisciplines of requirements engineering: Elicitation, Analysis, Specification, and Validation. Use this when starting a new project or major feature set and need a structured process that ties together all the individual RE skills into a coherent end-to-end approach. Includes decision points between phases, iteration guidance, and timeline estimates for different project sizes.
type: workflow
theme: re-process
best_for:
  - "Planning the complete requirements effort for a new project"
  - "Orchestrating multiple RE techniques into a coherent process"
  - "Ensuring no critical requirements activities are skipped"
scenarios:
  - "I am starting a new project and need to plan the entire requirements development effort"
  - "Our requirements process is ad-hoc and we keep missing steps -- I need a structured approach"
  - "I need to estimate how long the requirements phase will take for different project sizes"
estimated_time: "2-16 weeks depending on project size"
---


## Purpose
Orchestrate the complete requirements development lifecycle from initial vision through validated, baselined requirements. This is the meta-workflow that coordinates all four subdisciplines of requirements engineering into a coherent, phased process.

The four subdisciplines are:
1. **Elicitation** -- Discovering what stakeholders need
2. **Analysis** -- Modeling and refining what was discovered
3. **Specification** -- Documenting requirements precisely
4. **Validation** -- Confirming requirements are correct, complete, and feasible

These subdisciplines are not sequential stages. They interleave and iterate. This workflow provides the structure for that iteration while ensuring no critical activity is skipped.

## Key Concepts

### The Requirements Development Lifecycle

```
Phase 1          Phase 2         Phase 3          Phase 4          Phase 5          Phase 6
Establish   -->  Elicit     -->  Analyze     -->  Specify     -->  Validate    -->  Iterate
Foundation       Requirements    & Model          Requirements     Requirements     & Refine
                      ^              |                 |                |
                      |              v                 v                |
                      +---------feedback loops---------+               |
                      +---------------------------------------------->-+
```

### Timeline Estimates by Project Size

| Phase | Small (< 50 reqs) | Medium (50-200 reqs) | Large (200+ reqs) |
|-------|-------------------|---------------------|-------------------|
| Phase 1: Foundation | 2-3 days | 1-2 weeks | 2-3 weeks |
| Phase 2: Elicitation | 3-5 days | 2-4 weeks | 4-8 weeks |
| Phase 3: Analysis | 2-3 days | 1-3 weeks | 3-6 weeks |
| Phase 4: Specification | 3-5 days | 2-3 weeks | 3-6 weeks |
| Phase 5: Validation | 1-2 days | 1-2 weeks | 2-4 weeks |
| Phase 6: Iteration | Continuous | Continuous | Continuous |
| **Total** | **2-3 weeks** | **7-14 weeks** | **14-27 weeks** |

Note: Phases 2-4 overlap significantly. Elicitation, analysis, and specification happen in parallel, not sequence.

### Why This Works
- **Completeness:** Every critical RE activity is included -- nothing is accidentally skipped
- **Flexibility:** The phases iterate and overlap; this is not a rigid waterfall sequence
- **Traceability:** Each phase produces artifacts that feed the next, creating a traceable chain from business need to testable requirement
- **Scalability:** Timeline estimates and activity depth scale to project size
- **Orchestration:** Individual skills are powerful alone; this workflow multiplies their value by connecting them in context

### Anti-Patterns
- **Big Requirements Up Front (BRUF)** -- Trying to complete all phases perfectly before any development begins. Requirements are perishable; develop them in increments aligned with delivery.
- **Skipping the Foundation** -- Jumping straight to elicitation without establishing vision, scope, and stakeholder agreement. Every subsequent activity lacks context.
- **Analysis Paralysis** -- Spending so long modeling and analyzing that requirements are never specified. Analysis serves specification, not the reverse.
- **Specification Without Validation** -- Writing a 200-page SRS and throwing it over the wall to development without formal review. The most expensive requirements defects are the ones nobody catches.

## Application

### Phase 1: Establish Foundation (2 days - 3 weeks)

**Goal:** Align all stakeholders on what the project is trying to achieve, who is involved, and what is in scope.

**Activity 1.1: Create Vision and Scope Document**
- Participants: BA, Project Sponsor, key stakeholders
- Duration: 1-3 days
- Technique: `skills/vision-and-scope/SKILL.md`
- Define business objectives, success metrics, major features, scope boundaries
- Output: Vision and Scope document

**Activity 1.2: Identify and Analyze Stakeholders**
- Participants: BA, Project Manager
- Duration: 0.5-2 days
- Technique: `skills/stakeholder-analysis/SKILL.md`
- Identify all stakeholder classes, their interests, influence, and requirements authority
- Output: Stakeholder register with communication plan

**Activity 1.3: Create Context Diagram**
- Participants: BA, Technical Lead
- Duration: 0.5-1 day
- Technique: `skills/context-diagram/SKILL.md`
- Define system boundary, external entities, and data flows
- Output: Context diagram showing all interfaces

**Activity 1.4: Establish Requirements Infrastructure**
- Participants: BA, Project Manager
- Duration: 0.5-1 day
- Set up the requirements management tool, define labeling conventions, attribute schema
- Output: Requirements repository ready for use

**Decision Point:** Is the Foundation complete?
- [ ] Vision and Scope approved by sponsor
- [ ] All stakeholder classes identified
- [ ] System boundary defined and agreed
- [ ] Requirements infrastructure ready
- If YES: proceed to Phase 2. If NO: resolve gaps before eliciting requirements.

---

### Phase 2: Elicit Requirements (3 days - 8 weeks)

**Goal:** Discover stakeholder needs, expectations, and constraints through structured elicitation techniques.

**Activity 2.1: Plan Elicitation Strategy**
- Participants: BA
- Duration: 0.5-1 day
- Technique: `skills/elicitation-technique-selector/SKILL.md`
- Select appropriate techniques for each stakeholder class and requirement type
- Output: Elicitation plan (who, what technique, when)

**Activity 2.2: Conduct Stakeholder Interviews**
- Participants: BA, individual stakeholders
- Duration: 1-3 weeks (multiple sessions)
- Technique: `skills/elicitation-interview/SKILL.md`
- One-on-one interviews with key stakeholder representatives
- Output: Interview notes, initial requirement statements

**Activity 2.3: Observe Users in Context**
- Participants: BA, end users
- Duration: 1-5 days
- Technique: `skills/observation-analysis/SKILL.md`
- Observe current workflows, pain points, workarounds
- Output: Observation findings, workflow descriptions

**Activity 2.4: Distribute Questionnaires**
- Participants: BA, broader stakeholder group
- Duration: 1-2 weeks (design + collection)
- Technique: `skills/questionnaire-design/SKILL.md`
- Reach stakeholders not available for interviews; validate interview findings
- Output: Quantified stakeholder preferences and priorities

**Activity 2.5: Conduct Requirements Workshops**
- Participants: BA (facilitator), cross-functional stakeholder group
- Duration: 1-3 days per workshop
- Technique: `skills/requirements-elicitation-workshop/SKILL.md`
- Collaborative elicitation for complex or cross-functional requirements
- Output: Collaboratively developed requirements, resolved conflicts

**Decision Point:** Is Elicitation sufficient?
- [ ] All stakeholder classes have been consulted
- [ ] Major feature areas have requirements coverage
- [ ] No known stakeholder groups have been missed
- [ ] Key conflicts identified (even if not yet resolved)
- If YES: proceed to Phase 3 (while continuing elicitation for areas with gaps). If NO: schedule additional elicitation sessions for uncovered areas.

---

### Phase 3: Analyze and Model (2 days - 6 weeks)

**Goal:** Refine raw elicitation outputs into structured, analyzed requirements using appropriate modeling techniques.

**Activity 3.1: Develop Use Cases or User Stories**
- Participants: BA, stakeholders (for review)
- Duration: 1-3 weeks
- Technique: `skills/use-case/SKILL.md` or `skills/user-story-re/SKILL.md`
- Model user-system interactions at the task level
- Output: Use case specifications or user story set with acceptance criteria

**Activity 3.2: Model Business Processes**
- Participants: BA, domain experts
- Duration: 0.5-2 weeks
- Technique: `skills/process-modeling/SKILL.md`
- Map current-state and future-state business processes
- Output: Process flow diagrams, swimlane diagrams

**Activity 3.3: Model Data Structures**
- Participants: BA, Technical Lead
- Duration: 0.5-2 weeks
- Technique: `skills/data-modeling/SKILL.md`
- Identify data entities, attributes, and relationships
- Output: Entity-relationship diagrams, data element definitions

**Activity 3.4: Model System States**
- Participants: BA, Technical Lead
- Duration: 0.5-1 week
- Technique: `skills/state-modeling/SKILL.md`
- Model lifecycle states for key domain objects
- Output: State-transition diagrams

**Activity 3.5: Define Decision Logic and Dialog Flows**
- Participants: BA, domain experts, UX Designer
- Duration: 0.5-1 week
- Techniques: `skills/decision-table/SKILL.md`, `skills/dialog-map/SKILL.md`
- Use `skills/analysis-advisor/SKILL.md` to select which models apply
- Capture complex business rules as decision tables; map dialog sequences for key interactions
- Output: Decision tables, dialog map diagrams

**Activity 3.6: Define Quality Attributes**
- Participants: BA, Technical Lead, stakeholders
- Duration: 0.5-1 week
- Technique: `skills/quality-attribute/SKILL.md`
- Specify performance, security, usability, reliability, and other nonfunctional requirements
- Output: Quantified quality attribute specifications

**Decision Point:** Is Analysis sufficient?
- [ ] Major use cases or user stories documented
- [ ] Key business processes modeled
- [ ] Data model covers all identified data elements
- [ ] Complex business rules captured in decision tables
- [ ] Quality attributes specified with measurable targets
- If YES: proceed to Phase 4. If NO: continue analysis for incomplete areas (may require additional elicitation -- loop back to Phase 2).

---

### Phase 4: Specify Requirements (3 days - 6 weeks)

**Goal:** Document requirements in a structured, precise, reviewable format.

**Activity 4.1: Write the SRS Document**
- Participants: BA
- Duration: 1-4 weeks
- Technique: `skills/srs-document/SKILL.md`
- Organize requirements into a structured document following a standard template
- Output: Draft SRS document

**Activity 4.2: Write Individual Requirements**
- Participants: BA
- Duration: Continuous throughout Phase 4
- Technique: `skills/writing-requirements/SKILL.md`
- Write clear, testable, atomic requirement statements
- Apply quality criteria: unambiguous, complete, consistent, verifiable, traceable
- Output: Well-written requirement statements within the SRS

**Activity 4.3: Complete the Data Dictionary**
- Participants: BA, Technical Lead
- Duration: 0.5-2 weeks
- Technique: `skills/data-dictionary/SKILL.md`
- Define every data element referenced in requirements
- Output: Data dictionary with types, formats, constraints, valid values

**Activity 4.4: Write Acceptance Criteria**
- Participants: BA, QA Lead
- Duration: 1-2 weeks
- Technique: `skills/acceptance-criteria/SKILL.md`
- Define testable acceptance criteria for each functional requirement
- Output: Acceptance criteria linked to requirements

**Activity 4.5: Self-Review Using Checklist**
- Participants: BA
- Duration: 0.5-1 day
- Technique: `skills/specification-review-checklist/SKILL.md`
- Review the SRS against quality criteria before formal review
- Output: Self-reviewed SRS with issues corrected

**Decision Point:** Is the Specification ready for validation?
- [ ] SRS follows the standard template
- [ ] All requirements have unique IDs
- [ ] All TBDs are resolved or explicitly flagged
- [ ] Data dictionary is complete for referenced elements
- [ ] Acceptance criteria exist for all functional requirements
- [ ] Self-review checklist passed
- If YES: proceed to Phase 5. If NO: address specification gaps.

---

### Phase 5: Validate Requirements (1 day - 4 weeks)

**Goal:** Confirm requirements are correct, complete, feasible, and aligned with stakeholder expectations before baselining.

**Activity 5.1: Select Validation Approach**
- Participants: BA
- Duration: 0.5 day
- Technique: `skills/requirements-review-advisor/SKILL.md`
- Choose the appropriate review formality level (informal, walkthrough, inspection)
- Output: Validation plan

**Activity 5.2: Conduct Formal Review**
- Participants: BA, reviewers (developers, QA, stakeholders)
- Duration: 1-5 days
- Technique: `skills/requirements-review-advisor/SKILL.md`
- Formal inspection or walkthrough of the SRS
- Output: Defect log with categorized issues

**Activity 5.3: Conceptual Testing**
- Participants: BA, QA Lead
- Duration: 0.5-2 days
- Technique: `skills/requirements-testing/SKILL.md`
- Test requirements with scenarios before code exists
- Output: Test scenario results, gaps identified

**Activity 5.4: Prototype Validation**
- Participants: BA, UX Designer, end users
- Duration: 1-5 days (if applicable)
- Technique: `skills/prototyping-strategy/SKILL.md`
- Validate UI and workflow requirements with prototypes
- Output: Prototype findings, requirement modifications

**Activity 5.5: Validation Process Orchestration**
- Participants: BA (process lead)
- Duration: Continuous through Phase 5
- Technique: `skills/requirements-validation-process/SKILL.md`
- Coordinate all validation activities, track defects, manage rework
- Output: Validation report, rework assignments

**Decision Point:** Are requirements ready for baseline?
- [ ] All critical defects resolved
- [ ] All major defects resolved or accepted with rationale
- [ ] Stakeholders approve the requirements
- [ ] Traceability verified (every requirement traces to a business objective)
- If YES: baseline requirements and hand off to management. If NO: rework and re-validate (may loop back to Phases 2-4 for significant gaps).

---

### Phase 6: Iterate and Refine (Continuous)

**Goal:** Manage ongoing requirements evolution through iteration and continuous improvement.

**Activity 6.1: Baseline and Hand Off**
- Participants: BA, CCB
- Duration: 0.5-1 day
- Baseline the validated requirements
- Hand off to requirements management process
- Transition: `skills/requirements-management-process/SKILL.md` takes over ongoing management

**Activity 6.2: Support Development and Iterate**
- Participants: BA, Development Team
- Duration: Ongoing
- Answer developer questions; provide clarifications that do not change behavior
- For incremental delivery, repeat Phases 2-5 for each iteration's scope (each iteration is faster because the foundation exists)

**Activity 6.3: Continuous Process Improvement**
- Participants: BA, Project Team
- Duration: End of each phase or release
- Collect metrics: defects found per phase, rework effort, stakeholder satisfaction
- Identify process improvements and update templates for the next cycle

---

## Examples

See `examples/sample.md` for a complete requirements development process plan.

## Common Pitfalls

### Pitfall 1: Skipping Phase 1
**Symptom:** The team starts interviewing stakeholders without establishing vision, scope, or stakeholder analysis.

**Consequence:** Elicitation lacks context. Different stakeholders assume different project goals. Scope discussions happen during every interview.

**Fix:** Spend 2-5 days on Phase 1. The vision and scope document and stakeholder analysis pay for themselves many times over by focusing all subsequent work.

---

### Pitfall 2: Sequential Thinking
**Symptom:** The team insists on completing all elicitation before starting any analysis, and all analysis before any specification.

**Consequence:** Long delays before any written requirements exist. Analysis insights that should redirect elicitation arrive too late.

**Fix:** Start analysis as soon as the first elicitation results arrive. Start specifying as soon as the first analysis models stabilize. The phases overlap; only the emphasis shifts.

---

### Pitfall 3: Skipping Validation
**Symptom:** The SRS is written and immediately baselined without formal review, testing, or prototype validation.

**Consequence:** Requirements defects propagate to design and code, costing 10-100x more to fix later.

**Fix:** Phase 5 is not optional. Even a lightweight walkthrough catches significant defects. For critical systems, use formal inspection.

---

### Pitfall 4: No Iteration After Baseline
**Symptom:** Requirements are baselined and the BA moves to other projects. Developers have questions but nobody is available to answer them.

**Consequence:** Developers make assumptions. Assumptions become defects. The investment in requirements work is partially wasted.

**Fix:** Plan for ongoing BA involvement during development. Budget 10-20% of the BA's time for clarification support and change processing after baseline.

---

### Pitfall 5: One-Size-Fits-All Process
**Symptom:** A small 30-requirement project follows the same process as a 500-requirement regulated system.

**Consequence:** Overhead kills velocity on small projects. Stakeholders resist the requirements process because it feels disproportionate.

**Fix:** Scale the process to the project. Use the timeline estimates in this workflow to right-size each phase. Small projects may combine phases; large projects may add sub-phases.

## References

### Related Skills Orchestrated by This Workflow

**Phase 1 -- Foundation:**
- `skills/vision-and-scope/SKILL.md`
- `skills/stakeholder-analysis/SKILL.md`
- `skills/context-diagram/SKILL.md`

**Phase 2 -- Elicitation:**
- `skills/elicitation-interview/SKILL.md`
- `skills/observation-analysis/SKILL.md`
- `skills/questionnaire-design/SKILL.md`
- `skills/elicitation-technique-selector/SKILL.md`
- `skills/requirements-elicitation-workshop/SKILL.md`

**Phase 3 -- Analysis:**
- `skills/use-case/SKILL.md`
- `skills/user-story-re/SKILL.md`
- `skills/process-modeling/SKILL.md`
- `skills/data-modeling/SKILL.md`
- `skills/state-modeling/SKILL.md`
- `skills/decision-table/SKILL.md`
- `skills/dialog-map/SKILL.md`
- `skills/analysis-advisor/SKILL.md`
- `skills/quality-attribute/SKILL.md`

**Phase 4 -- Specification:**
- `skills/srs-document/SKILL.md`
- `skills/writing-requirements/SKILL.md`
- `skills/data-dictionary/SKILL.md`
- `skills/acceptance-criteria/SKILL.md`
- `skills/specification-review-checklist/SKILL.md`

**Phase 5 -- Validation:**
- `skills/requirements-review-advisor/SKILL.md`
- `skills/requirements-testing/SKILL.md`
- `skills/prototyping-strategy/SKILL.md`
- `skills/requirements-validation-process/SKILL.md`

**Phase 6 -- Handoff:**
- `skills/requirements-management-process/SKILL.md`

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapters 3, 5-19
- IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK)* -- Requirements Life Cycle Management
- IEEE 29148:2018 -- Systems and software engineering: Life cycle processes -- Requirements engineering

---

**Skill type:** Workflow (Meta)
**Dependencies:** None -- this is the top-level orchestration workflow
**Orchestrates:** 23 skills across all four RE subdisciplines
