---
name: prioritization-advisor-re
description: Choose a requirements prioritization method based on stakeholder count, requirement volume, and decision context. Use when deciding between MoSCoW, value/cost/risk, pairwise comparison, and other prioritization approaches.
intent: >-
  Guide requirements engineers in selecting and applying the right prioritization technique for their specific context. Covers in/out sorting, three-level scales, MoSCoW, pairwise comparison, $100 allocation, and value/cost/risk spreadsheets. Asks adaptive questions about stakeholder count, requirement volume, conflict level, and available data to recommend the most effective approach. Use this when "everything is priority 1" and you need a structured method to force real decisions.
type: interactive
theme: re-process
best_for:
  - "Choosing a prioritization method for a project"
  - "Breaking deadlocks when stakeholders disagree on priority"
  - "Moving beyond 'everything is high priority' to real trade-offs"
scenarios:
  - "We have 80 requirements and every stakeholder says theirs are all high priority"
  - "Help me choose between MoSCoW and a scoring approach for prioritizing our backlog"
  - "I need a quick prioritization method for 15 requirements with 3 stakeholders"
estimated_time: "10-15 min for method selection; varies for execution"
---


## Purpose
Guide requirements engineers in selecting and applying the right prioritization technique. Use this when stakeholders cannot agree on what matters most and you need a structured method to force real trade-off decisions.

This is not about managing a backlog. It is about establishing relative priority among requirements so that when resources are limited (they always are), the team builds the right things first.

## Key Concepts

### Prioritization Techniques Overview

| Technique | Scale | Best For | Effort | Stakeholders |
|-----------|-------|---------|--------|-------------|
| **In/Out** | Binary | Quick scope decisions, release planning | Very low | Any number |
| **Three-Level** | H/M/L with rationale | Small to medium requirement sets | Low | 1-5 |
| **MoSCoW** | Must/Should/Could/Won't | Timeboxed releases, agile projects | Low | 1-10 |
| **Pairwise Comparison** | Relative ranking | Small sets (< 20) where order matters | Medium | 1-3 |
| **$100 Allocation** | Relative weighting | Group consensus, revealing hidden priorities | Medium | 3-10 |
| **Value/Cost/Risk** | Scored spreadsheet | Data-driven decisions, large sets | High | 3+ stakeholders + estimators |

### The Two Dimensions of Priority
Most requirements have two independent priority dimensions:

1. **Importance** -- How valuable is this requirement to the business?
2. **Urgency** -- How soon is this requirement needed?

These create a 2x2 matrix:

| | High Importance | Low Importance |
|---|----------------|----------------|
| **High Urgency** | Do this first (Priority 1) | Fit in if time allows |
| **Low Urgency** | Plan for next release | Defer or drop |

### Anti-Patterns
- **Everything is High** -- When all requirements are "high priority," nothing is prioritized
- **Loudest Stakeholder Wins** -- Priority determined by who argues most forcefully
- **Priority Never Changes** -- Priority set once and never revisited as context changes
- **No Business Justification** -- Priority assigned without linking to business value

## Application

### Interactive Selection Process

**Question 1: How many requirements do you need to prioritize?**

1. **Small set (< 20)** -- A focused list of features or stories
2. **Medium set (20-50)** -- A release backlog or feature list
3. **Large set (50+)** -- A full SRS or product backlog
4. **Variable** -- Requirements will be added incrementally (ongoing backlog)

---

**Question 2: How many stakeholders are involved in priority decisions?**

1. **Single decision-maker** -- One sponsor or product owner
2. **Small group (2-5)** -- Aligned team or committee
3. **Large group (5+)** -- Multiple competing departments or interests
4. **Conflicted group** -- Stakeholders with fundamentally opposing priorities

---

**Question 3: How much data do you have about value and cost?**

1. **Good data** -- Business cases, cost estimates, analytics available
2. **Some data** -- General sense of value and cost, but not quantified
3. **No data** -- Gut feeling only, no analytics or estimates
4. **Data will be gathered** -- Willing to invest effort to quantify

---

**Question 4: What is the primary goal of this prioritization?**

1. **Scope a release** -- Determine what is in and what is out for a specific release
2. **Order the backlog** -- Create an ordered list for incremental development
3. **Resolve conflicts** -- Break a deadlock between stakeholder groups
4. **Satisfy a process requirement** -- Need documented, justified priorities for audit or governance

---

### Recommendation Logic

**If small set + single decision-maker + any data:**
Recommend: **Three-Level Scale (Importance x Urgency)**
- Quick, effective for small sets with clear authority
- Use the 2x2 matrix (importance vs. urgency)
- Estimated time: 30-60 minutes

**If small set + conflicted group:**
Recommend: **Pairwise Comparison**
- Forces direct comparison between each pair of requirements
- Results in an objective ranking even when stakeholders disagree
- Estimated time: 1-2 hours (for N requirements, N*(N-1)/2 comparisons)

**If medium set + small group + some data:**
Recommend: **MoSCoW**
- Well-understood categories (Must/Should/Could/Won't)
- Constraint: Must-have requirements should not exceed 60% of capacity
- Estimated time: 1-2 hours

**If medium set + large group:**
Recommend: **$100 Allocation**
- Each stakeholder distributes $100 across requirements
- Reveals true priorities (can't put $50 on everything)
- Aggregating across stakeholders reveals consensus and conflicts
- Estimated time: 30 minutes per stakeholder + 30 minutes to analyze

**If large set + good data + process requirement:**
Recommend: **Value/Cost/Risk Spreadsheet**
- Score each requirement on: Benefit (1-9), Penalty (1-9), Cost (1-9), Risk (1-9)
- Calculate priority = (Benefit + Penalty) / (Cost + Risk)
- Most rigorous approach, requires multiple stakeholders for scoring
- Estimated time: 4-8 hours

**If scope a release:**
Recommend: **In/Out + MoSCoW**
- First pass: binary in/out for the release
- Second pass: MoSCoW within the "in" set
- Estimated time: 1-2 hours

**If no data + gut feeling:**
Recommend: **$100 Allocation** or **Three-Level Scale**
- Both work without detailed cost/value data
- $100 is better for groups; Three-Level is better for individuals

---

## Examples

See `examples/sample.md` for a sample prioritization selection.

## Common Pitfalls

### Pitfall 1: "Everything Is Must-Have"
**Symptom:** 90% of requirements are classified as Must-Have in MoSCoW.

**Consequence:** The prioritization exercise produced no useful information. Everything is still "high priority."

**Fix:** Apply the constraint: Must-Have cannot exceed 60% of available capacity. If a requirement is truly Must-Have, something else must move to Should or Could. Force the trade-off.

---

### Pitfall 2: Prioritizing by Stakeholder Power
**Symptom:** The VP's requirements are all high priority; the end user's requirements are all low.

**Consequence:** The system is built to please executives rather than serve users. Adoption suffers.

**Fix:** Use techniques that aggregate multiple stakeholder perspectives ($100 allocation, value/cost/risk scoring). Weight user class priority using your stakeholder analysis.

---

### Pitfall 3: Single Dimension Prioritization
**Symptom:** Requirements ranked by "importance" alone, ignoring urgency, cost, and risk.

**Consequence:** A very important but extremely expensive requirement blocks everything else.

**Fix:** Use at least two dimensions. Importance x Urgency (three-level) or Benefit+Penalty vs. Cost+Risk (value/cost/risk spreadsheet).

## References

### Related Skills
- `skills/vision-and-scope/SKILL.md` -- Business objectives provide the value framework for prioritization
- `skills/quality-attribute/SKILL.md` -- Quality attribute trade-offs are a form of prioritization
- `skills/requirements-management-process/SKILL.md` -- Priority is a key requirement attribute

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 16: First Things First: Setting Requirement Priorities
- Mike Cohn, *Agile Estimating and Planning* (2006) -- MoSCoW and relative prioritization
- Dai Clegg & Richard Barker, *CASE Method: Fast-Track* (1994) -- MoSCoW origin

---

**Skill type:** Interactive
**Dependencies:** References `skills/vision-and-scope/SKILL.md`
**Used by:** `skills/requirements-management-process/SKILL.md`
