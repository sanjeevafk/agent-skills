---
name: change-control-process
description: Establish and operate a change control process for requirements changes. Use when projects lack a structured way to evaluate, approve, and track requirement modifications after baselining.
intent: >-
  Guide requirements engineers through establishing a Change Control Board (CCB), defining a change request lifecycle, receiving and classifying proposed changes, performing impact analysis, making disposition decisions, and verifying implemented changes. This workflow prevents uncontrolled scope creep while ensuring legitimate changes are evaluated fairly and implemented reliably. Use this when changes are either rubber-stamped without analysis or blocked without evaluation, both of which damage projects.
type: workflow
theme: re-process
best_for:
  - "Establishing a change control board and governance structure"
  - "Processing change requests from submission through verification"
  - "Measuring and controlling requirements volatility"
scenarios:
  - "We baselined requirements but changes keep arriving with no process to evaluate them"
  - "Scope creep is killing our schedule but stakeholders say every change is critical"
  - "I need to set up a CCB for a new project"
estimated_time: "4-8 hours for initial setup; 1-2 hours per change request"
---


## Purpose
Establish and operate a disciplined change control process that evaluates proposed requirements changes, makes informed accept/reject/defer decisions, and tracks changes through implementation and verification.

Change is inevitable. The goal is not to prevent change but to make change visible, evaluated, and deliberate. Uncontrolled change is the leading cause of project failure. Overly rigid change control that blocks all modifications is the second leading cause. This workflow finds the balance.

## Key Concepts

### Change Request Lifecycle

```
Submitted -> Evaluated -> Approved  -> Implemented -> Verified -> Closed
                       -> Rejected  -> Closed
                       -> Deferred  -> (Re-evaluated next release)
```

| State | Meaning | Owner |
|-------|---------|-------|
| **Submitted** | Change proposed, awaiting triage | Requester |
| **Evaluated** | Impact analysis complete, awaiting CCB decision | Business Analyst |
| **Approved** | CCB accepted; scheduled for implementation | Project Manager |
| **Rejected** | CCB declined with documented rationale | CCB Chair |
| **Deferred** | Accepted in principle but postponed to a future release | CCB Chair |
| **Implemented** | Code changes complete and unit tested | Developer |
| **Verified** | Acceptance tests pass for the changed requirement | QA |
| **Closed** | Change fully resolved and tracked | BA |

### Change Control Board (CCB)

The CCB is the decision-making body for requirements changes. It is not a bureaucratic gate -- it is a cross-functional team that makes informed trade-off decisions.

| Role | Responsibility | Typical Person |
|------|---------------|----------------|
| **CCB Chair** | Facilitates meetings, has tie-breaking authority | Project Manager or Product Owner |
| **Business Representative** | Evaluates business value and priority | Product Owner or Sponsor |
| **Technical Representative** | Evaluates feasibility and effort | Lead Developer or Architect |
| **QA Representative** | Evaluates testing impact | QA Lead |
| **BA / Requirements Lead** | Presents impact analysis, updates requirements | Business Analyst |

### Why This Works
- **Visibility:** Every change is logged and tracked, eliminating hidden scope creep
- **Informed decisions:** Impact analysis ensures the CCB knows cost, risk, and schedule effects before deciding
- **Accountability:** Decisions are documented with rationale, preventing "who approved this?" disputes
- **Flexibility:** The process distinguishes minor clarifications from major scope changes, applying proportional governance

### Anti-Patterns
- **Rubber Stamp CCB** -- The board approves everything without analysis. Scope creep proceeds with a veneer of process.
- **Bottleneck CCB** -- The board meets monthly. Changes queue for weeks. Developers either wait or bypass the process.
- **Scope Creep by Clarification** -- Changes are disguised as "clarifications" to bypass the process. Behavioral changes are introduced without impact analysis.
- **Change Amnesia** -- Changes are approved verbally but never documented. Six months later, nobody remembers why a requirement changed.
- **All-or-Nothing Governance** -- Every change, no matter how small, requires full CCB review. The process collapses under its own weight.

## Application

### Phase 1: Establish the CCB (2-3 hours, one-time)

**Goal:** Create the governance structure and charter for change control.

**Activity 1.1: Define CCB Membership**
- Participants: Project Manager, BA, sponsors
- Duration: 30 minutes
- Identify one representative from each discipline: business, technical, QA, requirements
- Designate the CCB Chair (typically the PM or Product Owner)
- Define quorum rules (minimum attendees for a valid decision)

**Activity 1.2: Draft CCB Charter**
- Participants: CCB members
- Duration: 1 hour
- Document: authority scope (what decisions the CCB makes), meeting cadence, escalation path, quorum rules, communication channels
- Define what requires CCB review vs. what the BA can handle alone

**Activity 1.3: Set Meeting Cadence**
- Participants: CCB Chair
- Duration: 15 minutes
- Small projects: weekly 30-minute standing meeting
- Medium projects: bi-weekly 1-hour meeting
- Large projects: weekly 1-hour meeting + emergency session protocol
- Rule: no change request should wait more than 2 weeks for a decision

**Output:** CCB Charter document with membership, authority, cadence, and escalation rules.

**Decision Point:** Charter approved by project sponsor? Proceed to Phase 2.

---

### Phase 2: Define the Change Control Process (2-3 hours, one-time)

**Goal:** Define the end-to-end lifecycle for change requests.

**Activity 2.1: Design the Change Request Form**
- Participants: BA, CCB Chair
- Duration: 45 minutes
- Required fields: CR ID, title, requester, date, description of proposed change, affected requirements, business justification, priority (requester's assessment)
- Optional fields: suggested implementation approach, deadline constraints

**Activity 2.2: Define Classification Criteria**
- Participants: CCB members
- Duration: 45 minutes
- Establish thresholds for change categories:

| Category | Definition | Governance |
|----------|-----------|------------|
| **Clarification** | Wording improvement, no behavior change | BA approves, notifies CCB |
| **Modification** | Behavioral change to existing requirement | CCB review required |
| **Addition** | New requirement not in baseline | CCB review + impact analysis |
| **Deletion** | Remove a baselined requirement | CCB review + impact analysis |
| **Emergency** | Blocking development or compliance issue | BA + Tech Lead fast-track; CCB ratification within 48 hours |

**Activity 2.3: Define Impact Analysis Template**
- Participants: BA, Technical Lead
- Duration: 30 minutes
- Template covers: affected requirements, effort estimate, schedule impact, risk assessment, testing impact, dependency analysis
- Reference `skills/change-impact-analysis/SKILL.md` for detailed technique

**Activity 2.4: Define Communication Protocol**
- Participants: CCB Chair
- Duration: 15 minutes
- How are decisions communicated? (email, tool notification, meeting minutes)
- Who is notified? (requester always; affected developers; QA for testing changes)
- Where are decisions archived? (RM tool, shared drive, issue tracker)

**Output:** Documented change control process, CR form template, classification criteria, impact analysis template.

**Decision Point:** Process approved by CCB? Proceed to operational phases.

---

### Phase 3: Receive and Classify Changes (30 minutes per CR)

**Goal:** Accept incoming change requests and route them appropriately.

**Activity 3.1: Receive Change Request**
- Participants: BA (intake role)
- Duration: 10 minutes
- Verify the CR form is complete (reject incomplete submissions with guidance)
- Assign a unique CR ID
- Log the submission date and requester
- Set initial state: Submitted

**Activity 3.2: Classify the Change**
- Participants: BA
- Duration: 15 minutes
- Apply the classification criteria from Phase 2
- Clarifications: BA processes immediately, notifies CCB in next meeting
- Modifications/Additions/Deletions: Route to Phase 4 for impact analysis
- Emergencies: Fast-track to BA + Tech Lead for immediate evaluation

**Activity 3.3: Notify Stakeholders**
- Participants: BA
- Duration: 5 minutes
- Acknowledge receipt to the requester with CR ID and expected timeline
- Add to the CCB meeting agenda if CCB review is needed

**Output:** Classified change request with CR ID, ready for evaluation.

---

### Phase 4: Analyze and Decide (1-2 hours per CR)

**Goal:** Perform impact analysis and make an informed disposition decision.

**Activity 4.1: Conduct Impact Analysis**
- Participants: BA, Technical Lead, QA Lead
- Duration: 30-60 minutes
- Use `skills/change-impact-analysis/SKILL.md` for detailed technique
- Identify all affected requirements (trace forward and backward)
- Estimate development effort (person-hours or story points)
- Estimate testing effort (new tests, regression scope)
- Assess schedule impact (does this change the critical path?)
- Assess risk (what could go wrong?)

**Activity 4.2: Present to CCB**
- Participants: Full CCB
- Duration: 15-30 minutes per CR
- BA presents: the proposed change, impact analysis results, recommendation
- CCB discusses trade-offs: value vs. cost vs. risk vs. schedule
- CCB votes on disposition: Approve / Reject / Defer / Request More Information

**Activity 4.3: Document Decision**
- Participants: CCB Chair or BA
- Duration: 10 minutes
- Record: decision, rationale, conditions (if any), assigned implementer, target sprint/release
- If Approved: update affected requirement versions, update traceability
- If Rejected: document rationale and communicate to requester
- If Deferred: document target release and conditions for re-evaluation

**Output:** Disposition decision with documented rationale, updated requirements (if approved).

**Decision Point:** If Approved, proceed to Phase 5. If Rejected or Deferred, close or park the CR.

---

### Phase 5: Implement and Verify (varies by change size)

**Goal:** Ensure approved changes are correctly implemented and tested.

**Activity 5.1: Update Requirements Baseline**
- Participants: BA
- Duration: 15-30 minutes
- Update affected requirement text, increment version numbers
- Update traceability matrix (new links, modified links)
- Update the data dictionary if data elements changed
- Archive the previous baseline version

**Activity 5.2: Implement the Change**
- Participants: Assigned Developer
- Duration: Varies (estimated in impact analysis)
- Developer implements against the updated requirement specification
- Unit tests cover the changed behavior
- Set CR state: Implemented

**Activity 5.3: Verify the Change**
- Participants: QA Lead
- Duration: Varies
- Execute acceptance tests for the changed requirement
- Run regression tests for affected requirements
- Verify no unintended side effects
- Set CR state: Verified

**Activity 5.4: Close the Change Request**
- Participants: BA
- Duration: 10 minutes
- Confirm all verification passed
- Set CR state: Closed
- Update change activity metrics
- Notify requester of completion

**Output:** Implemented, verified, and closed change request with full audit trail.

---

### Measuring Change Activity

Track these metrics to monitor requirements volatility and process health:

**Volatility Chart:** Plot the number of changes per time period (sprint or month). Rising volatility late in the project signals scope instability.

```
Changes per Sprint:
Sprint 1: |||  (3)
Sprint 2: |||||  (5)
Sprint 3: ||||||||  (8)   <- volatility spike, investigate
Sprint 4: ||||  (4)
Sprint 5: ||  (2)         <- stabilizing
```

**Origin Chart:** Track where changes come from to identify systemic issues:

| Origin | Count | Percentage |
|--------|-------|------------|
| Customer request | 8 | 36% |
| Defect in original requirement | 6 | 27% |
| Regulatory change | 3 | 14% |
| Technical constraint discovered | 3 | 14% |
| Developer suggestion | 2 | 9% |

If "defect in original requirement" dominates, invest more in upstream elicitation and analysis.

**Renegotiating Commitments:** When approved changes affect the schedule, the project manager must renegotiate with stakeholders. Options include extending the timeline, dropping lower-priority features, adding resources, or reducing quality (rarely advisable). Never silently absorb scope additions.

### Agile Adaptation

In agile projects, the product backlog serves as a lightweight change control mechanism:
- The Product Owner is effectively a one-person CCB for story-level changes
- New stories are added to the backlog (equivalent to a change request)
- Sprint planning is the evaluation and prioritization step
- The Definition of Done is the verification step
- Epics or architectural changes may still warrant a formal CCB

The principles remain the same: visibility, evaluation, deliberate decision, and tracking. Only the ceremony level changes.

---

## Examples

See `examples/sample.md` for a complete change control process example with ChemTrack.

## Common Pitfalls

### Pitfall 1: No Impact Analysis Before Approval
**Symptom:** The CCB approves changes based on business value alone without understanding technical cost.

**Consequence:** Approved changes take 3x longer than expected. Schedule slips accumulate silently.

**Fix:** Every Modification, Addition, or Deletion must have a completed impact analysis before the CCB votes. No analysis, no vote.

---

### Pitfall 2: CCB Meets Too Infrequently
**Symptom:** Change requests queue for 3-4 weeks before the CCB reviews them.

**Consequence:** Developers either wait (wasting time) or implement without approval (bypassing the process). Both outcomes are bad.

**Fix:** Set a cadence that ensures no CR waits more than 2 weeks. For fast-paced projects, use weekly 30-minute meetings. For emergencies, define a fast-track protocol.

---

### Pitfall 3: Scope Creep Disguised as Clarification
**Symptom:** Behavioral changes are classified as "clarifications" to bypass CCB review.

**Consequence:** The baseline silently diverges from what was agreed. Schedule and effort estimates become meaningless.

**Fix:** Define "clarification" precisely: wording improvement with no change to system behavior. If the test cases would change, it is a Modification, not a Clarification.

---

### Pitfall 4: Approved Changes Never Verified
**Symptom:** Changes are implemented but the CR is never formally closed. Nobody confirms the change was tested.

**Consequence:** Defects from incomplete or incorrect changes are discovered in production.

**Fix:** The CR lifecycle includes a Verified state. QA must confirm acceptance tests pass before the CR can be Closed. Track open CRs as a project health metric.

---

### Pitfall 5: No Renegotiation After Scope Changes
**Symptom:** The CCB approves 15 new requirements but the schedule and budget remain unchanged.

**Consequence:** The team is expected to deliver more with the same resources. Quality drops, morale drops, deadlines slip.

**Fix:** Every approved scope addition triggers a renegotiation conversation. Present the four options: extend schedule, drop lower-priority scope, add resources, or accept reduced quality. Make the trade-off explicit.

## References

### Related Skills Orchestrated by This Workflow
- `skills/change-impact-analysis/SKILL.md` -- Impact analysis technique used in Phase 4
- `skills/requirements-baselining/SKILL.md` -- Baselining precedes change control
- `skills/requirements-management-process/SKILL.md` -- Change control is a key management activity
- `skills/requirements-traceability/SKILL.md` -- Traceability enables impact analysis
- `skills/requirements-status-tracking/SKILL.md` -- Status tracking reflects change outcomes

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 28: Change Happens
- IEEE 828 -- Configuration Management in Systems and Software Engineering
- CMMI -- Requirements Management (REQM) and Configuration Management (CM) process areas
- ITIL -- Change Management process

---

**Skill type:** Workflow
**Dependencies:** Requires baselined requirements from `skills/requirements-validation-process/SKILL.md`
**Orchestrates:** `skills/change-impact-analysis/SKILL.md`
