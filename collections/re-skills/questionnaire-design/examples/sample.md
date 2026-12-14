# Requirements Questionnaire Examples

## Example 1: ChemTrack Questionnaire

```markdown
# Requirements Questionnaire: ChemTrack Chemical Inventory System

**Purpose:** Validate and prioritize requirements for Release 1 feature selection.
**Target Audience:** All lab personnel across 8 chemistry labs (est. 200 users)
**Estimated Completion Time:** 8 minutes
**Deadline:** 2024-02-28

---

## Section 1: Background

Q1. What is your primary role?
- [ ] Lab Technician
- [ ] Graduate Student / Researcher
- [ ] Lab Manager
- [ ] Safety Officer

Q2. How often do you interact with the chemical inventory?
- [ ] Daily  [ ] A few times per week  [ ] Weekly  [ ] Monthly or less

## Section 2: Current Process Assessment

Rate your agreement (1 = Strongly Disagree to 5 = Strongly Agree):

Q4. I can easily find a specific chemical in the current inventory.
Q5. I am confident that expiration dates are tracked accurately.
Q6. The current process for receiving new chemicals is efficient.

## Section 3: Feature Prioritization

Q8. Rank these features (1 = most important, 5 = least important):
___ Automatic expiration date alerts
___ Search by CAS number, name, or location
___ Mobile data entry (tablet in the lab)
___ Duplicate chemical detection
___ Automated monthly compliance report

## Section 4: Preferences

Q10. If you could only have one improvement, which would you choose?
- [ ] Expiration alerts (so nothing expires without notice)
- [ ] Better search (so I can find any chemical in seconds)

Q11. How far in advance should the system alert before expiration?
- [ ] 7 days  [ ] 14 days  [ ] 30 days  [ ] 60 days

## Section 5: Open-Ended

Q12. What is the single biggest problem with the current process?
     ____________________________________________________________
```

---

## Example 2: Analysis of Results

```markdown
# ChemTrack Questionnaire Results (n=87 of 200, response rate: 43.5%)

## Current Process Assessment

| Question | Mean | Median | Distribution |
|----------|------|--------|-------------|
| Q4: Can find chemical easily | 2.1 | 2 | Skewed negative |
| Q5: Expiration tracking accurate | 1.8 | 2 | Strongly negative |
| Q6: Receiving process efficient | 2.5 | 3 | Bimodal |

## Feature Prioritization

| Feature | Weighted Score | Rank |
|---------|---------------|------|
| Expiration alerts | 4.3 / 5.0 | 1 |
| Search by CAS number | 3.8 / 5.0 | 2 |
| Mobile data entry | 3.2 / 5.0 | 3 |
| Duplicate detection | 2.5 / 5.0 | 4 |
| Compliance reporting | 1.2 / 5.0 | 5 |

**Cross-tabulation by role:**
- Lab Technicians ranked mobile data entry #1
- Lab Managers ranked expiration alerts #1
- Safety Officers ranked compliance reporting #1

## Preferences

Q10 Forced choice: Expiration alerts 62%, Better search 38%
Q11 Alert timing: 30 days (57%), 14 days (28%), 60 days (11%), 7 days (4%)

## Requirements Decisions

| Decision | Data Source | Outcome |
|----------|-----------|---------|
| Expiration alerts in Release 1 | Q8 rank #1, Q10 62% | Confirmed |
| Alert threshold: 30 days | Q11: 57% chose 30 days | Confirmed |
| CAS number as primary search | Q9: 44% primary identifier | Confirmed |
| Mobile data entry in Release 1 | Q8 #1 for technicians | Confirmed |
```

**Why this works:**
- Short questionnaire (12 questions, under 10 minutes)
- Results cross-tabulated by role reveal hidden priorities
- Direct connection from data to requirements decisions
