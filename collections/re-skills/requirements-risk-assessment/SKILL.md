---
name: requirements-risk-assessment
description: Identify and mitigate risks specific to requirements engineering using condition-consequence statements and risk exposure analysis. Use when requirements quality, completeness, or stability threatens project success.
intent: >-
  Guide requirements engineers through identifying, analyzing, and mitigating risks that originate from requirements activities -- elicitation gaps, specification ambiguity, unstable requirements, inadequate validation, and poor change management. Uses the condition-consequence format for precise risk statements and risk exposure (probability x impact) for prioritization. Use this to prevent requirements-driven project failures before they become costly downstream defects.
type: component
theme: re-process
best_for:
  - "Identifying risks arising from requirements elicitation and analysis gaps"
  - "Prioritizing requirements risks using exposure-based analysis"
  - "Creating mitigation strategies for specification and validation risks"
scenarios:
  - "Our last project failed because of missed requirements -- how do I prevent that?"
  - "Stakeholders keep changing requirements and I need to quantify the risk to the project"
  - "I need a risk register focused on requirements engineering activities"
estimated_time: "15-30 min per risk assessment cycle"
---


## Purpose
Identify, analyze, and mitigate risks that originate from requirements engineering activities. Requirements problems are the single largest source of project failures -- defects introduced during requirements cost 50-200x more to fix after deployment than during elicitation. Use this to make those risks visible and manageable before they become costly downstream problems.

This is not a general project risk assessment. It focuses specifically on risks arising from how requirements are elicited, analyzed, specified, validated, and managed.

## Key Concepts

### Condition-Consequence Risk Statements

A well-formed risk statement uses the condition-consequence format:

```
IF [condition] THEN [consequence]
```

**Bad:** "Requirements might be incomplete."
**Good:** "IF the EHS compliance officer is unavailable during elicitation, THEN regulatory disposal requirements will be missed, resulting in non-compliant system behavior."

The condition is the uncertain event. The consequence is the impact on the project if the condition occurs.

### Risk Exposure

Risk exposure quantifies the severity of a risk:

$$\text{Risk Exposure} = \text{Probability} \times \text{Impact}$$

| Rating | Probability | Impact |
|--------|-------------|--------|
| **High (3)** | > 70% likely | Schedule slip > 2 weeks, or critical functionality gap |
| **Medium (2)** | 30-70% likely | Schedule slip 1-2 weeks, or significant rework needed |
| **Low (1)** | < 30% likely | Schedule slip < 1 week, or minor corrections needed |

Risk exposure ranges from 1 (low/low) to 9 (high/high). Risks scoring 6 or above demand immediate mitigation.

### Requirements-Specific Risk Categories

| Category | Description | Example |
|----------|-------------|---------|
| **Elicitation Risk** | Risks from incomplete or incorrect information gathering | Key stakeholder not interviewed |
| **Analysis Risk** | Risks from inadequate decomposition or modeling | Missing state transitions for chemical lifecycle |
| **Specification Risk** | Risks from ambiguous, inconsistent, or untestable requirements | Vague performance requirements |
| **Validation Risk** | Risks from insufficient review or testing of requirements | No formal inspection of SRS |
| **Management Risk** | Risks from poor change control, traceability, or versioning | No baseline established before development |

### Why This Works
- **Condition-consequence format** forces precision -- generic risks like "bad requirements" become specific, actionable statements
- **Risk exposure** provides objective prioritization so the team focuses on what matters
- **RE-specific categories** ensure you cover all phases of requirements work, not just the obvious ones
- **Mitigation tracking** keeps risks from being identified and then forgotten

### Anti-Patterns
- **Vague risks** -- "Requirements might have problems" is not a risk statement. It does not identify a specific condition or consequence.
- **Risk identification without mitigation** -- Listing 30 risks with no action plans. Identification without mitigation is just worry.
- **One-time assessment** -- Assessing risks at project start and never revisiting. Requirements risks evolve as elicitation progresses.
- **Ignoring probability** -- Treating all risks as equally likely. A risk with 10% probability should not consume the same resources as one with 90% probability.

## Application

Use `template.md` for the fill-in structure.

### Step 1: Identify Requirements Risks

For each RE activity phase, brainstorm potential risks using these prompts:

**Elicitation risks:**
- Which stakeholder classes have NOT been interviewed?
- Are there domain areas where we lack subject matter expertise?
- Is user access constrained (time, availability, geography)?

**Analysis risks:**
- Which features lack visual models (state diagrams, decision tables)?
- Are there known conflicts between stakeholder needs?
- Have we decomposed to a consistent level of detail?

**Specification risks:**
- Are there TBD placeholders in the SRS?
- Can every requirement be tested as written?
- Are quality attributes quantified with measurable targets?

**Validation risks:**
- Is a formal requirements review scheduled?
- Do we have representative users to validate against?
- Are acceptance criteria defined for each requirement?

**Management risks:**
- Is a requirements baseline established?
- Is change control in place?
- Is traceability maintained?

### Step 2: Write Risk Statements

For each identified risk, write a condition-consequence statement:

```
Risk ID: RR-003
IF the EHS compliance officer (Tom Rivera) is unavailable for the
scheduled validation review,
THEN regulatory disposal requirements (CT.DISPOSE.1-5) will not be
validated by the domain authority, potentially resulting in
non-compliant disposal workflows that violate EPA regulations.
```

### Step 3: Assess Probability and Impact

For each risk, assign probability and impact ratings:

| Risk ID | Condition | Probability | Impact | Exposure |
|---------|-----------|-------------|--------|----------|
| RR-001 | No CAS validation expert available | Medium (2) | High (3) | 6 |
| RR-002 | SRS review skipped due to schedule | High (3) | High (3) | 9 |
| RR-003 | EHS officer unavailable for validation | Low (1) | High (3) | 3 |

### Step 4: Plan Mitigations

For each risk with exposure >= 4, define a mitigation strategy:

- **Avoidance** -- Eliminate the condition entirely (e.g., schedule the EHS review first)
- **Mitigation** -- Reduce probability or impact (e.g., identify a backup reviewer)
- **Transfer** -- Shift the risk to another party (e.g., contract a CAS validation expert)
- **Acceptance** -- Acknowledge and monitor (appropriate for low-exposure risks only)

Each mitigation needs an owner and a deadline.

### Step 5: Track and Monitor

Review the risk register at each project milestone:
- Have any risk conditions materialized?
- Have probability or impact ratings changed?
- Are mitigations being executed on schedule?
- Are there new risks from recent elicitation or analysis?

Update the register and escalate any risk whose exposure has increased.

---

## Examples

See `examples/sample.md` for a complete RE risk register.

Mini example excerpt:

```markdown
### RR-005: Incomplete Hazardous Material Classification
- **Risk Statement:** IF the hazard classification taxonomy is not
  validated with the university safety office, THEN ChemTrack may use
  incorrect GHS categories, resulting in improper storage assignments
  and potential safety violations.
- **Probability:** Medium (2)
- **Impact:** High (3)
- **Exposure:** 6
- **Mitigation:** Schedule taxonomy review with safety office by Sprint 2.
  Owner: Sarah Chen. Deadline: 2025-04-15.
- **Status:** Mitigation in progress
```

## Common Pitfalls

### Pitfall 1: Generic Risk Statements
**Symptom:** Risks like "incomplete requirements" or "changing requirements" with no specifics.

**Consequence:** No actionable mitigation possible. The team acknowledges the risk and does nothing because there is nothing specific to do.

**Fix:** Use condition-consequence format. Name specific stakeholders, requirements, and features.

---

### Pitfall 2: Risk Register as Shelf Document
**Symptom:** Risk register created at project start, filed away, never updated.

**Consequence:** New risks from ongoing elicitation and analysis are never captured. Known risks are never tracked.

**Fix:** Review the register at every milestone (sprint review, phase gate). Add it as a standing agenda item.

---

### Pitfall 3: All Risks Rated High
**Symptom:** Every risk is rated High probability / High impact because no one wants to downplay a risk.

**Consequence:** No prioritization. Everything is critical, so nothing is critical.

**Fix:** Use objective criteria. "High probability" means > 70% likely based on evidence, not gut feeling. Calibrate with the team.

---

### Pitfall 4: Mitigation Without Ownership
**Symptom:** Mitigations are defined but no one is assigned to execute them.

**Consequence:** Mitigations never happen. Risks materialize as predicted.

**Fix:** Every mitigation needs an owner (a person, not a team) and a deadline.

---

### Pitfall 5: Ignoring Downstream Risk Indicators
**Symptom:** Requirements defects found during testing are not traced back to RE risk categories.

**Consequence:** The same types of requirements risks recur on every project because root causes are not addressed.

**Fix:** When a requirements defect is found downstream, update the risk register with the actual occurrence and feed the data into `skills/re-process-improvement/SKILL.md`.

## References

### Related Skills
- `skills/re-process-improvement/SKILL.md` -- Risk data feeds into RE process improvement
- `skills/requirements-traceability/SKILL.md` -- Traceability enables impact-based risk assessment
- `skills/change-control-advisor/SKILL.md` -- Change control mitigates management risks
- `skills/requirements-validation-process/SKILL.md` -- Validation mitigates specification and analysis risks
- `skills/quality-attribute/SKILL.md` -- Quality attribute risks are a subset of specification risks

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 32: Software Requirements and Risk Management
- Barry Boehm, *Software Risk Management* (1989) -- Risk exposure model
- SEI, *Taxonomy-Based Risk Identification* (CMU/SEI-93-TR-6)

---

**Skill type:** Component
**Dependencies:** None (foundational skill)
**Used by:** `skills/re-process-improvement/SKILL.md`, `skills/requirements-management-process/SKILL.md`
