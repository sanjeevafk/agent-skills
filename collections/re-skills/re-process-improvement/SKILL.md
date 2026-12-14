---
name: re-process-improvement
description: Assess, plan, pilot, and measure improvements to your requirements engineering processes using a 4-phase improvement cycle. Use when requirements defects, rework, or stakeholder dissatisfaction signal that current RE practices need upgrading.
intent: >-
  Guide requirements engineers and process owners through a structured improvement cycle for requirements engineering practices. Orchestrates four phases -- assess current RE practices, plan targeted improvements, create and pilot new process assets, and evaluate results using metrics. Covers root cause analysis with Ishikawa diagrams, Goal-Question-Metric (GQM) measurement, process asset inventories for requirements development and management, and learning curve management to sustain adoption through the "valley of despair." Use this when project post-mortems repeatedly cite requirements problems, when RE practices are ad hoc, or when the organization wants to mature its RE capability.
type: workflow
theme: re-process
best_for:
  - "Diagnosing and fixing recurring requirements quality problems"
  - "Maturing an ad hoc RE process into a defined, repeatable practice"
  - "Measuring the effectiveness of requirements engineering activities"
scenarios:
  - "Our last three projects had major requirements defects. We need to fix our RE process."
  - "We have no standard RE process -- each project does requirements differently"
  - "Management wants metrics to show that our RE process improvement investment is paying off"
estimated_time: "4-8 hours for initial assessment; improvement cycle spans 2-6 months"
---


## Purpose
Guide the systematic improvement of requirements engineering practices across an organization or project team. Use this when requirements problems recur -- missed requirements, ambiguous specifications, uncontrolled changes, inadequate reviews -- and ad hoc fixes are not working.

This is not a one-time assessment. It is a continuous improvement cycle: assess, plan, pilot, measure, repeat. The goal is to move from reactive firefighting to a defined, measured, and continuously improving RE process.

## Key Concepts

### The 4-Phase Improvement Cycle

```
Phase 1: ASSESS          Phase 2: PLAN
Current RE practices  --> Prioritized improvement
and their gaps            actions with owners
       ^                          |
       |                          v
Phase 4: EVALUATE         Phase 3: CREATE/PILOT/ROLL OUT
Measure results and  <-- New process assets,
adjust approach           piloted on real project
```

The cycle repeats. Each iteration targets a small number of improvements (2-3), pilots them, measures results, and feeds findings into the next cycle.

### Root Cause Analysis (Ishikawa Diagrams)

When requirements problems occur, trace them to root causes rather than symptoms:

```
                       Requirements Defects
                              |
    +-----------+------+------+------+-----------+
    |           |      |      |      |           |
Elicitation  Analysis  Spec  Valid  Mgmt    People
    |           |      |      |      |           |
- No obs    - No     - Ambig - No   - No     - No RE
  sessions    models   lang    review  baseline  training
- Key SME   - No     - No    - No   - No     - Analyst
  missed      decomp   template criteria change    turnover
- Wrong     - No     - TBDs  - No   - No     - Domain
  technique   CRUD     left    user    trace    knowledge
              matrix         input    matrix    gap
```

The Ishikawa (fishbone) diagram organizes causes by category. For RE, the primary categories map to the five RE activity phases plus a "People" category.

### Goal-Question-Metric (GQM) Approach

Define what you want to improve before deciding what to measure:

| Level | Description | Example |
|-------|-------------|---------|
| **Goal** | What you want to achieve | Reduce requirements defects found in testing by 50% |
| **Question** | What you need to know to assess the goal | How many defects originate from requirements? What types of defects are most common? |
| **Metric** | What data answers the question | Count of requirements-origin defects per release; defect classification (ambiguity, incompleteness, inconsistency) |

GQM prevents "metric collection for its own sake" -- every metric traces to a question that traces to a goal.

### Process Assets Inventory

RE process assets fall into two categories:

**Requirements Development (RD) Assets:**
- Elicitation guides and technique checklists
- Analysis model templates (state diagrams, decision tables, data dictionaries)
- SRS template and writing guidelines
- Requirements review checklists
- Requirement pattern catalogs

**Requirements Management (RM) Assets:**
- Change control process definition
- Traceability matrix template
- Requirements status tracking procedure
- Baselining procedure
- Version control conventions for requirements documents

### The Learning Curve ("Valley of Despair")

```
Performance
    ^
    |  *                                        * * * *
    | * *                                   * *
    |*   *                                * *
    |     *                             *
    |      *       Valley of         *
    |       *      Despair        *
    |        *                  *
    |         *    * * *     *
    |          *  *     * *
    |           **       *
    +-----------------------------------------> Time
    Old way                              New way
```

When introducing new RE practices, team performance temporarily drops as people learn the new approach. This is normal. The danger is abandoning the improvement during the valley and reverting to old practices.

### Why This Works
- **Phased approach** prevents "boil the ocean" -- you improve 2-3 things at a time, not everything at once
- **Root cause analysis** targets the actual problem, not symptoms
- **GQM** ensures you measure what matters, not what is easy to count
- **Piloting** provides evidence before organization-wide rollout
- **Learning curve awareness** prepares the team for the temporary dip so they do not give up

### Anti-Patterns
- **Big Bang Improvement** -- Introducing 15 new RE practices simultaneously. The team is overwhelmed, nothing sticks, and the organization concludes that "process improvement does not work."
- **Assessment Without Action** -- Spending months assessing current practices, producing a beautiful report, and never implementing any improvements.
- **Metric Fixation** -- Collecting 30 metrics without connecting them to improvement goals. The team spends more time reporting than improving.
- **Blaming People** -- Attributing requirements problems to individual incompetence rather than process gaps. The root cause is usually missing process assets, not missing talent.

## Application

### Phase 1: Assess Current RE Practices (2-4 hours)

**1.1 Inventory Current Process Assets**

Audit what exists today. For each asset, rate its status:

| Asset | Exists? | Used? | Effective? |
|-------|---------|-------|------------|
| Elicitation guide | Y/N | Y/N | Y/N |
| SRS template | Y/N | Y/N | Y/N |
| Review checklist | Y/N | Y/N | Y/N |
| Traceability matrix | Y/N | Y/N | Y/N |
| Change control process | Y/N | Y/N | Y/N |
| Requirements baselining | Y/N | Y/N | Y/N |

An asset that exists but is not used is the same as one that does not exist. An asset that is used but ineffective needs revision.

**1.2 Analyze Defect Data**

Gather data from recent projects:
- How many defects were traced to requirements origins?
- What types: ambiguity, incompleteness, inconsistency, infeasibility?
- At what phase were they found: review, testing, production?
- What was the cost to fix?

Use `skills/requirements-risk-assessment/SKILL.md` to identify which risk categories produced the most actual defects.

**1.3 Build the Ishikawa Diagram**

For the top 3-5 recurring requirements problems:
1. Write the problem as a clear statement (e.g., "40% of test defects trace to ambiguous requirements")
2. Brainstorm causes under each RE category (Elicitation, Analysis, Specification, Validation, Management, People)
3. For each cause, ask "Why?" 2-3 times to reach root causes
4. Identify the 2-3 root causes that appear most frequently across problems

**1.4 Stakeholder Feedback**

Interview project participants:
- Developers: "Where do requirements cause you the most rework?"
- Testers: "What percentage of defects trace to requirements issues?"
- Product owners: "Where do requirements not match what you expected?"
- Project managers: "What RE activities cause the most schedule impact?"

---

### Phase 2: Plan Improvements (1-2 hours)

**2.1 Prioritize Root Causes**

From the Ishikawa analysis, rank root causes by:
- Frequency (how often does this cause problems?)
- Impact (how severe are the consequences?)
- Feasibility (how easy is this to address?)

Select the top 2-3 root causes to address in this improvement cycle. Do not try to fix everything at once.

**2.2 Define Improvement Goals (GQM)**

For each selected root cause, define:

```
Goal: [What will be different when this is fixed?]
Question: [What do we need to measure to know if we succeeded?]
Metric: [Specific data to collect, with baseline and target]
```

Example:
```
Goal: Reduce ambiguity defects by 50% within 2 releases
Question: How many defects per release are classified as
  "ambiguous requirement"?
Metric: Count of ambiguity-origin defects per release
  Baseline: 12 per release (average of last 3 releases)
  Target: 6 or fewer per release
```

**2.3 Define Actions**

For each goal, define specific actions:

| Action | Owner | Deadline | Goal Addressed |
|--------|-------|----------|----------------|
| Create SRS template with writing checklist | BA Lead | Sprint 3 | Reduce ambiguity |
| Pilot requirements review checklist | QA Lead | Sprint 4 | Reduce ambiguity |
| Train team on state modeling | BA Lead | Sprint 2 | Reduce incompleteness |

Each action must have an owner (a person, not a committee) and a deadline.

---

### Phase 3: Create, Pilot, and Roll Out (1-3 months)

**3.1 Create Process Assets**

For each planned improvement, create or update the necessary process asset. Use the relevant skills:
- SRS template: `skills/srs-document/SKILL.md`
- Review checklist: `skills/specification-review-checklist/SKILL.md`
- Traceability matrix: `skills/requirements-traceability/SKILL.md`
- Change control process: `skills/change-control-advisor/SKILL.md`

**3.2 Pilot on a Real Project**

Select a pilot project:
- Not the most critical project (risk is too high)
- Not the most trivial project (results will not be convincing)
- A typical, representative project with a willing team

During the pilot:
- Train the pilot team on the new practices (invest 2-4 hours)
- Provide coaching support during initial use
- Collect the metrics defined in Phase 2
- Document what works and what needs adjustment

**Warning: Expect the "Valley of Despair."** The pilot team will initially be slower. This is the learning curve. Prepare stakeholders in advance so they do not cancel the pilot during the dip.

**3.3 Adjust Based on Pilot**

After the pilot:
- What worked as designed?
- What needed modification?
- What was abandoned as impractical?
- Update the process assets based on pilot feedback

**3.4 Roll Out**

After a successful pilot:
1. Update process assets based on pilot lessons
2. Communicate results to the wider organization (data, not opinions)
3. Train additional teams (use pilot team members as coaches)
4. Phase the rollout -- do not mandate everything on day one

---

### Phase 4: Evaluate Results (1-2 hours)

**4.1 Collect Metrics**

Gather the metrics defined in Phase 2 from the pilot and early rollout:
- Are defect counts improving?
- Is rework decreasing?
- What do practitioners report?

**4.2 Assess Against Goals**

For each GQM goal:
- Did we meet the target?
- If yes, what contributed to success?
- If no, what barriers remain? Are the actions sufficient or do we need different approaches?

**4.3 Feed Into Next Cycle**

- Celebrate documented improvements (even small ones)
- Document lessons learned
- Identify the next 2-3 root causes to address
- Return to Phase 1 for the next improvement cycle

---

## Examples

See `examples/sample.md` for a complete improvement cycle walkthrough.

## Common Pitfalls

### Pitfall 1: Boil the Ocean
**Symptom:** The improvement plan lists 15 new practices to introduce simultaneously.

**Consequence:** The team is overwhelmed. Nothing is adopted properly. Six months later, the organization is back to the old way.

**Fix:** Limit each improvement cycle to 2-3 targeted changes. Demonstrate success before expanding.

---

### Pitfall 2: Skip the Pilot
**Symptom:** New RE practices are mandated organization-wide without piloting on a real project.

**Consequence:** Unforeseen practical problems surface on every project simultaneously. Widespread frustration ensues.

**Fix:** Always pilot first. A single representative project validates feasibility and builds internal advocates.

---

### Pitfall 3: Abandon During the Valley
**Symptom:** New practices are abandoned after 2-3 weeks because the team is "slower than before."

**Consequence:** The improvement investment is wasted. The team develops cynicism toward future improvement efforts.

**Fix:** Warn stakeholders about the learning curve in advance. Set realistic expectations: "Performance will dip for 4-6 weeks before improving."

---

### Pitfall 4: Metrics Without Goals
**Symptom:** The team collects 20 metrics because "data is good" but cannot explain what they are trying to improve.

**Consequence:** Data collection becomes overhead. No metric drives action because none is tied to an improvement goal.

**Fix:** Use GQM rigorously. Every metric must trace to a question, which traces to a goal. If a metric does not drive a decision, stop collecting it.

---

### Pitfall 5: No Feedback Loop
**Symptom:** Improvements are rolled out but never evaluated. The team assumes they are working because no one complains.

**Consequence:** Ineffective practices persist. Effective practices are not recognized or reinforced.

**Fix:** Phase 4 (Evaluate) is not optional. Compare actual metrics to targets. Adjust or celebrate accordingly.

## References

### Related Skills (Orchestrated by This Workflow)
- `skills/requirements-risk-assessment/SKILL.md` -- Risk data feeds into Phase 1 assessment
- `skills/srs-document/SKILL.md` -- Phase 3: SRS template as a process asset
- `skills/specification-review-checklist/SKILL.md` -- Phase 3: Review checklist as a process asset
- `skills/requirements-traceability/SKILL.md` -- Phase 3: Traceability as a process asset
- `skills/change-control-advisor/SKILL.md` -- Phase 3: Change control as a process asset
- `skills/requirements-validation-process/SKILL.md` -- Phase 1: Validation gaps assessment

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 31: Improving Your Requirements Processes
- Victor Basili, Gianluigi Caldiera, H. Dieter Rombach, "The Goal Question Metric Approach" (1994)
- Kaoru Ishikawa, *Introduction to Quality Control* (1990) -- Cause-and-effect diagrams
- CMMI Institute, *CMMI for Development* -- Requirements Management and Requirements Development process areas

---

**Skill type:** Workflow
**Dependencies:** Draws data from `skills/requirements-risk-assessment/SKILL.md`
**Outputs:** Improved RE process assets, measured improvement results
