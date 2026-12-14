# RE Process Improvement Example

## Example: ChemTrack RE Process Improvement Cycle

```markdown
# RE Process Improvement: ChemTrack Project Team

**Cycle:** 1 (Initial)
**Date:** 2025-05-01
**Facilitator:** Sarah Chen, BA Lead
**Scope:** Post-Sprint-4 assessment, targeting improvements for Sprints 5-8

---

## Phase 1: Assess Current RE Practices

### 1.1 Process Asset Inventory

| Asset | Exists? | Used? | Effective? | Notes |
|-------|---------|-------|------------|-------|
| Elicitation guide | No | -- | -- | Each analyst uses own approach |
| SRS template | Yes | Yes | Partial | Template exists but quality guidelines are vague |
| Review checklist | No | -- | -- | Reviews are freeform discussions |
| Traceability matrix | Yes | Partial | No | Started but not maintained after Sprint 2 |
| Change control process | Yes | Yes | Yes | Working well since CR-005 |
| Requirements baselining | Yes | Yes | Partial | Baseline exists but not formally versioned |

### 1.2 Defect Data (Sprints 1-4)

| Defect Type | Count | % of Total | Phase Found |
|-------------|-------|------------|-------------|
| Ambiguous requirement | 8 | 33% | Testing (6), Development (2) |
| Missing requirement | 6 | 25% | Testing (4), Development (2) |
| Inconsistent requirements | 4 | 17% | Development (3), Review (1) |
| Infeasible requirement | 3 | 13% | Development (3) |
| Wrong requirement | 3 | 13% | Testing (2), Production (1) |
| **Total** | **24** | **100%** | |

Key finding: 75% of defects are ambiguity or incompleteness.
83% found during or after development (expensive to fix).

### 1.3 Ishikawa Analysis: Top Problem

**Problem:** "33% of test defects trace to ambiguous requirements"

Root causes identified:
- **Specification:** No writing guidelines or quality checklist in SRS template
- **Specification:** No required structure for "shall" statements
- **Validation:** No formal review checklist -- reviewers read but do not
  check for specific quality criteria
- **Validation:** No requirements author self-review step
- **People:** Two junior analysts joined in Sprint 2 with no RE training

### 1.4 Stakeholder Feedback Summary

Dev lead reports 30% of his time spent clarifying requirements.
Test lead finds requirements untestable after writing test cases.
Both point to ambiguity as the root issue.

---

## Phase 2: Plan Improvements

### 2.1 Prioritized Root Causes

| Root Cause | Frequency | Impact | Feasibility | Priority |
|-----------|-----------|--------|-------------|----------|
| No writing guidelines | High | High | High | 1 |
| No review checklist | High | High | High | 2 |
| No analyst training | Medium | Medium | Medium | 3 (next cycle) |

### 2.2 GQM Definition (Goal 1)

**Goal:** Reduce ambiguity defects by 50% and shift detection to review phase.

| Metric | Baseline | Target |
|--------|----------|--------|
| Ambiguity defects per sprint | 2.0 avg | 1.0 avg |
| Review detection rate | 17% | 50% |

### 2.3 Improvement Actions

| Action | Owner | Deadline |
|--------|-------|----------|
| Add writing guidelines to SRS template | Sarah Chen | Sprint 5 |
| Create requirements review checklist | Lisa Wang | Sprint 5 |
| Pilot both on Chemical Transfer feature | Sarah Chen | Sprint 5-6 |

---

## Phase 3: Create, Pilot, Roll Out

### 3.1 Assets Created

**Writing Guidelines:** "shall" language, quantified performance targets,
specified error handling, no subjective terms, testability required.

**Review Checklist (10 items):** Testability, boundary values, error
handling, performance targets, conflicts, traceability, atomicity,
data dictionary terms, developer implementability, "shall" language.

### 3.2 Pilot Results (Sprint 5-6)

- Self-review against guidelines caught 5 issues before peer review
- Checklist-based review found 4 additional issues (was 0-1 before)
- Writing time increased ~20% in Sprint 5, returned to normal by Sprint 6

---

## Phase 4: Evaluate Results

### 4.1 Metrics (Sprint 5-6 vs Sprint 3-4 Baseline)

| Metric | Baseline (Sprint 3-4) | Sprint 5-6 | Change |
|--------|----------------------|------------|--------|
| Ambiguity defects | 4 | 1 | -75% |
| Defects found in review | 1 | 4 | +300% |
| Defects found in testing | 6 | 2 | -67% |
| Review detection rate | 17% | 57% | +40 pts |
| Total req defects | 12 | 7 | -42% |

Both goals exceeded targets after just one 2-sprint cycle.

### 4.2 Assessment

- **Goal 1 (ambiguity):** Met. Ambiguity defects dropped from 4 to 1.
  Writing guidelines are working.
- **Goal 2 (review detection):** Met. Review detection rate jumped from
  17% to 57%. Checklist-based reviews are significantly more effective.
- **Unexpected benefit:** Developer clarification requests dropped ~40%
  (James Park confirmed).

### 4.3 Next Cycle Plan

Roll out writing guidelines and review checklist to all analysts
(not just pilot). Next improvement cycle targets:
1. Analyst RE training program (deferred from Cycle 1)
2. Traceability matrix maintenance process (currently abandoned)
3. State modeling for all domain objects with complex lifecycles
```

**Why this works:**
- Assessment uses real data (24 defects with type breakdown), not opinions
- Ishikawa traces ambiguity defects to specific root causes (no guidelines, no checklist)
- GQM connects metrics to goals -- every number collected serves a purpose
- Pilot on a real feature validates the approach before organization-wide rollout
- Results are measured against baselines with specific numbers, not vague claims
- Learning curve acknowledged and managed (20% slowdown in Sprint 5, recovered by Sprint 6)
- Next cycle already planned based on what was deferred and what new data shows
