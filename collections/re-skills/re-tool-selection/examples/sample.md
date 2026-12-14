# RE Tool Selection Example

## Example: ChemTrack Tool Selection

```markdown
## Tool Selection: ChemTrack Project Team

**Date:** 2025-04-15
**Evaluator:** Sarah Chen, BA Lead
**Current Situation:** Requirements managed in Google Sheets with
supplementary Word documents

---

### Selection Answers

**Q1: Project/team size?** Medium (4 people on requirements,
approximately 350 requirements expected, 2 teams involved:
development team and EHS compliance team)

**Q2: Current tool maturity?** Level 1 (Google Sheets for tracking,
Google Docs for SRS sections, manual traceability -- a second
spreadsheet linking requirements to test cases)

**Q3: Top pain points?**
1. Cannot track changes -- no history of who changed what requirement
   and when. Tom Rivera modified 3 requirements last week and no one
   noticed until the developer asked about a conflict.
2. No traceability -- the manual traceability spreadsheet is already
   out of date (updated once in Sprint 2, never since). Cannot
   generate a coverage report for the EHS compliance audit.
3. Collaboration problems -- two analysts edited the same Google Doc
   section simultaneously. One person's changes were silently
   overwritten.

**Q4: Integration needs?** Issue tracker (Jira -- development team
uses Jira for sprint management and bug tracking)

---

### Recommendation

**Based on the selection logic: Move to Level 2 with Jira, then evaluate
Level 3 in 6 months.**

**Rationale:**
- Medium team at Level 1 with change tracking and traceability pain
  suggests Level 2-3 is appropriate.
- However, the team already uses Jira for development. Adding a
  requirements project in Jira (Level 2) is a lower-risk first step
  than introducing a new dedicated RM tool.
- Jira provides: unique IDs, change history, custom attributes, basic
  linking (for traceability), and native integration with development
  workflow.
- Jira does NOT provide: rich traceability matrices, baseline
  comparison, or compliance reporting. These gaps should be monitored
  and will drive the Level 3 evaluation if they become critical.

---

### Tool Configuration Plan (Jira as Level 2)

**Custom Issue Type: "Requirement"**
- Fields: Requirement ID (custom), Type (functional/quality/constraint),
  Priority, Status, Source (stakeholder), Business Objective link,
  Verification Method
- Workflow: Draft -> In Review -> Approved -> Implemented -> Verified

**Traceability via Jira Links:**
- Requirement -> "implemented by" -> Development Story/Task
- Requirement -> "verified by" -> Test Case (in Jira or linked Zephyr)
- Requirement -> "derives from" -> Business Objective (Epic)

**Change History:** Native Jira audit log captures all field changes
with timestamp and user.

**Limitations Accepted (to be reassessed in 6 months):**
- No formal baseline snapshots (workaround: export to spreadsheet at
  each baseline point)
- No baseline comparison (workaround: manual diff of exported baselines)
- No compliance matrix generation (workaround: JQL queries + manual
  formatting)

---

### 7-Step Evaluation (Abbreviated -- Level 2 Selection)

| Step | Result |
|------|--------|
| 1. Tool requirements | Must: change history, unique IDs, Jira integration, multi-user. Nice: traceability reports, baselines. |
| 2. Short list | Jira (already have), Azure DevOps (alternative), Notion (alternative) |
| 3. Must-have filter | All three pass. Jira wins on integration (already in use). |
| 4. Hands-on trial | 50 requirements imported into Jira Requirement project. Team used for 1 week. Feedback: "It works. The change history alone is worth it." |
| 5. Integration test | Jira-to-Jira linking works natively. Test case linking via Zephyr plugin confirmed. |
| 6. TCO | $0 incremental license cost (already paying for Jira). Configuration effort: 2 person-days. Training: 1 person-day. |
| 7. Decision | Adopt Jira Level 2 for ChemTrack. Pilot in Sprint 5. Reassess for Level 3 tool after MVP release. |

---

### Adoption Plan

| Week | Activity |
|------|----------|
| Week 1 | Configure Jira Requirement project, import 180 requirements |
| Week 2 | Train team (2-hour hands-on session) |
| Week 3 | Pilot: Sprint 5 requirements authored in Jira |
| Week 4+ | Full adoption. Google Sheets no longer accepted. |

**Level 3 re-evaluation triggers:** Requirements exceed 500, compliance
audit requires formal traceability, or second product needs variant mgmt.
```

**Why this works:**
- Selection answers map directly to concrete recommendation with rationale
- Recommendation is pragmatic: Level 2 first, not jumping to Level 3
- Known limitations are documented and accepted, not ignored
- Trigger criteria define when to re-evaluate, preventing both premature and delayed upgrades
- Adoption plan includes training and a hard cutoff date for the old tool
- TCO analysis shows the incremental cost is near zero, making the decision easy
