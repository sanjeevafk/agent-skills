---
name: observation-analysis
description: Plan and conduct observation sessions to discover unstated requirements by watching users work. Use when interviews alone miss tacit knowledge, workarounds, or workflow inefficiencies.
intent: >-
  Plan and conduct observation sessions (job shadowing) that reveal unstated requirements, workarounds, and workflow inefficiencies that users cannot or will not articulate in interviews. Covers active vs. passive observation, session planning, what to record, how to identify pain points, and how to convert observations into requirements. Use this when you need to understand the real work environment, not just what stakeholders describe.
type: component
theme: re-artifacts
best_for:
  - "Discovering unstated requirements and tacit workflow knowledge"
  - "Identifying workarounds that indicate gaps in the current process"
  - "Understanding the real work environment and physical constraints"
scenarios:
  - "Stakeholders say the current process works fine, but error rates are high -- I need to see what is really happening"
  - "I need to understand a lab workflow before the team can design the chemical inventory system"
  - "Interview data does not match the defect data -- I need to observe the actual process"
estimated_time: "30 min preparation, 1-4 hours per observation session"
---


## Purpose
Discover requirements that stakeholders cannot articulate by observing them in their actual work environment. People are poor at describing their own routines -- they skip steps they consider "obvious," forget workarounds they have internalized, and underestimate how much time tasks actually take. Observation fills this gap.

This technique complements interviews (see `skills/elicitation-interview/SKILL.md`). Interviews reveal what people *think* they do; observation reveals what they *actually* do. The gap between those two is where unstated requirements live.

## Key Concepts

### Active vs. Passive Observation

| Aspect | Active (Contextual Inquiry) | Passive (Job Shadowing) |
|--------|---------------------------|------------------------|
| Interaction | Ask questions during the task | Watch silently, ask questions after |
| Disruption | Moderate -- may alter the workflow | Minimal -- natural behavior |
| Depth | High -- can probe reasons in the moment | Moderate -- explanations come later |
| Best for | Complex decision-making tasks | Routine, time-sensitive processes |
| Risk | Observer changes the observed behavior | Miss the "why" behind actions |

**Rule of thumb:** Use passive observation first to understand the flow, then switch to active observation for the steps that need explanation.

### What to Observe -- The POET Framework

| Category | What to Record | Example (ChemTrack) |
|----------|---------------|-------------------|
| **P**eople | Who is involved, roles, handoffs | Lab technician receives shipment, enters data, hands checklist to safety officer |
| **O**bjects | Physical and digital artifacts used | Packing slip, spreadsheet, SDS binder, barcode scanner |
| **E**nvironment | Physical workspace, constraints, interruptions | Lab bench has no computer; technician walks to office to enter data |
| **T**asks | Steps performed, sequence, timing | Chemical entry takes 4 minutes per item; technician enters 15-20 per shipment |

### Why This Works
- **Tacit knowledge surfaces** -- Users forget to mention steps that are "obvious" to them. Watching them reveals these steps.
- **Workarounds become visible** -- A sticky note on a monitor is a requirements gap. A handwritten log next to the computer is a missing feature.
- **Timing is real** -- Stakeholders underestimate task duration by 30-50% on average. Observation gives actual timings.
- **Physical constraints emerge** -- "The lab has no network connection" is rarely mentioned in interviews but profoundly affects system design.

### Anti-Patterns
- **The Tourist** -- Walking through the workspace once, nodding, and leaving. A single pass captures nothing useful.
- **The Critic** -- Commenting on inefficiencies during observation. This makes users defensive and alters behavior.
- **The Feature Hunter** -- Observing with a pre-made feature list and only noting things that confirm it. Stay open to surprises.
- **The One-Timer** -- Observing once and generalizing. Observe multiple users and multiple sessions to account for variation.

## Application

Use `template.md` for the observation session structure.

### Step 1: Plan the Observation Session

1. **Define the scope:** Which process or workflow will you observe? (e.g., "Chemical shipment intake in Lab A")
2. **Select participants:** Choose 2-3 users who perform the task (different experience levels if possible)
3. **Choose observation mode:** Active or passive (start passive for unfamiliar processes)
4. **Schedule appropriately:** Observe during actual work, not staged demos. Ask: "When is the next real shipment arriving?"
5. **Prepare materials:** Observation form, stopwatch or timer, pen and notebook (laptops can be distracting in labs)
6. **Get permission:** From participants and their managers. Explain that you are observing the process, not evaluating the person.

### Step 2: Conduct the Observation

**Before starting:**
- Introduce yourself and your purpose: "I am here to understand the current process so we can build a better system."
- Reassure the participant: "I am studying the process, not your performance. There is no right or wrong."
- Ask where to stand/sit to minimize disruption

**During passive observation:**
1. Note each step the user performs, in sequence
2. Record timestamps for key actions (start of task, transitions, completion)
3. Note any artifacts the user references (documents, screens, sticky notes, binders)
4. Watch for hesitation, repeated actions, or frustration signals
5. Record interruptions and how the user recovers
6. Note workarounds -- anything that looks improvised or non-standard

**During active observation (contextual inquiry):**
- At natural pauses, ask: "What are you doing now?" or "Why did you do that?"
- If the user skips something: "I noticed you skipped [step]. Is that intentional?"
- Avoid "why" questions with a judgmental tone. Prefer: "Can you help me understand this step?"

### Step 3: Record Observations Systematically

For each observation, capture:

```
[TIME] [ACTION] [ARTIFACT] [NOTE]
09:15  Technician opens packing slip   Paper form    Checks chemical names against order
09:17  Technician types into spreadsheet  Excel file  Uses Ctrl+F to check for duplicates
09:19  Technician pauses, walks to SDS binder  Physical binder  Looking up hazard class
09:22  Technician writes hazard class on sticky note  Sticky note  [WORKAROUND] Not in spreadsheet
09:24  Technician enters chemical in spreadsheet  Excel file  No CAS number field exists
```

### Step 4: Identify Requirement Indicators

After the session, review your notes for these patterns:

| Pattern | Signal | Example | Likely Requirement |
|---------|--------|---------|-------------------|
| **Workaround** | User improvises a step not in the official process | Sticky note for hazard class | System needs a hazard classification field |
| **Pain point** | User shows frustration or complains | "I hate walking to the office to enter data" | System needs mobile or lab-based access point |
| **Delay** | User waits for something | Waits 2 min for spreadsheet to load | Performance requirement for data entry screen |
| **Error/Redo** | User makes a mistake and corrects it | Enters wrong CAS number, catches it, retypes | Input validation requirement |
| **Handoff** | Work moves from one person to another | Technician emails checklist to safety officer | System needs role-based workflow or notification |
| **Missing info** | User searches for information | Walks to binder for SDS data | System should integrate SDS data |

### Step 5: Convert Observations to Requirements

For each significant observation, draft a candidate requirement:

```
Observation: Technician writes hazard class on a sticky note because
the spreadsheet has no field for it.
[WORKAROUND] --> Missing data field

Candidate Requirement:
CT.INV.012: The ChemTrack chemical entry form shall include a hazard
classification field with values from the GHS hazard categories.
Source: Observation, Lab A, 2024-02-03
```

Use `skills/writing-requirements/SKILL.md` to refine the candidate into a well-formed requirement.

### Step 6: Validate Observations with Participants

Within 48 hours:
1. Share your observation summary with the participant
2. Ask: "Did I capture this accurately? Is this typical or was today unusual?"
3. Clarify any steps you did not understand
4. Confirm the workarounds you identified are intentional (not one-time anomalies)

---

## Examples

See `examples/sample.md` for a complete observation session record with extracted requirements.

Mini example excerpt:

```markdown
**Observation:** Lab technician receives chemical shipment (Lab A, 2024-02-03)
**Duration:** 45 minutes (processing 12 chemicals)

Key Finding: Technician walks to office 3 times during intake to enter
data because lab bench has no computer. Each trip takes 2-3 minutes.
Total wasted time: ~8 minutes per shipment.

Extracted Requirement:
CT.UI.001: ChemTrack shall provide a mobile-accessible data entry
interface that functions on a tablet or smartphone within the lab
environment.
```

## Common Pitfalls

### Pitfall 1: Hawthorne Effect
**Symptom:** Users perform differently because they know they are being watched.

**Consequence:** You observe the "ideal" process, not the real one. Workarounds are hidden.

**Fix:** Observe for longer periods (people revert to natural behavior after 15-20 minutes). Observe multiple times. Compare observations to error/defect data.

---

### Pitfall 2: Observing Only Experts
**Symptom:** You observe the most experienced person, who makes the process look effortless.

**Consequence:** The system is designed for experts. Novice users struggle with the same tasks.

**Fix:** Observe users at different experience levels. Novice workers reveal missing guidance, unclear steps, and inadequate error handling.

---

### Pitfall 3: Not Recording Timing
**Symptom:** Notes describe steps but not how long each takes.

**Consequence:** You miss performance requirements and cannot quantify inefficiencies.

**Fix:** Always record timestamps. The difference between "this step took 10 seconds" and "this step took 5 minutes" is a critical requirement signal.

---

### Pitfall 4: Collecting Data Without Analysis
**Symptom:** Detailed observation notes sit in a folder. No requirements are extracted.

**Consequence:** Observation effort is wasted. The same problems are discovered later during testing.

**Fix:** Schedule a 1-hour analysis session within 48 hours of each observation. Use Step 4 (pattern identification) systematically.

## References

### Related Skills
- `skills/elicitation-interview/SKILL.md` -- Interviews complement observations; observe first, then interview to fill gaps
- `skills/writing-requirements/SKILL.md` -- Converting observation findings into well-formed requirements
- `skills/process-modeling/SKILL.md` -- Creating process models from observed workflows
- `skills/stakeholder-analysis/SKILL.md` -- Identifying whom to observe across user classes

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 7: Requirements Elicitation (Observation section)
- Hugh Beyer & Karen Holtzblatt, *Contextual Design* (1998) -- Contextual inquiry methodology
- IDEO, *Human-Centered Design Toolkit* -- Observation and ethnographic research methods

---

**Skill type:** Component
**Dependencies:** `skills/stakeholder-analysis/SKILL.md`
**Used by:** `skills/requirements-analysis-process/SKILL.md`, `skills/elicitation-interview/SKILL.md`
