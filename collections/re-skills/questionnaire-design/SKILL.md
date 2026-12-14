---
name: questionnaire-design
description: Design requirements questionnaires with effective question types, scales, and bias-resistant ordering. Use when you need to gather requirements data from many stakeholders simultaneously.
intent: >-
  Design and deploy requirements questionnaires that gather structured data from a broad stakeholder audience. Covers when questionnaires work (vs. interviews), open vs. closed question design, scale types (Likert, ranking, forced choice), question ordering to avoid bias, sample size and distribution strategies, and analysis of results. Use this when you need to validate requirements priorities, gather preferences, or reach stakeholders you cannot interview individually.
type: component
theme: re-artifacts
best_for:
  - "Gathering requirements priorities from a large stakeholder group"
  - "Validating assumptions from interviews with broader data"
  - "Collecting structured preference data for feature prioritization"
scenarios:
  - "I interviewed 5 stakeholders but need to validate priorities with the 200 users across 8 labs"
  - "I need to know which features matter most to different user groups before committing scope"
  - "Stakeholder opinions conflict and I need quantitative data to resolve disagreements"
estimated_time: "2-4 hours to design, 1-2 weeks to deploy and collect"
---


## Purpose
Design requirements questionnaires that collect structured data from many stakeholders when individual interviews are impractical. Questionnaires scale elicitation to large audiences but sacrifice depth -- they confirm and prioritize what you already know rather than discovering new requirements.

This is not a replacement for interviews (see `skills/elicitation-interview/SKILL.md`) or observation (see `skills/observation-analysis/SKILL.md`). Use questionnaires *after* initial elicitation to validate, prioritize, and quantify findings across a broader population.

## Key Concepts

### When Questionnaires Work (vs. Interviews)

| Criterion | Questionnaire | Interview |
|-----------|--------------|-----------|
| Audience size | 20+ stakeholders | 1-5 per session |
| Question type | Closed, structured, predefined options | Open-ended, exploratory |
| Discovery power | Low -- confirms known requirements | High -- discovers new requirements |
| Depth | Shallow -- no follow-up possible | Deep -- can probe and clarify |
| Geographic reach | Any location, asynchronous | Requires scheduling and access |
| Bias risk | Question wording, order effects | Interviewer leading, rapport effects |
| Best timing | After initial elicitation | Early in requirements discovery |

**Rule of thumb:** Interview first to discover requirements. Questionnaire second to validate and prioritize with a larger group.

### Question Types

**Open Questions (Free Text)**
- Invite free-form responses
- Harder to analyze at scale
- Use sparingly (1-3 per questionnaire)
- Example: "What is the single biggest problem with the current chemical inventory process?"

**Closed Questions (Structured)**

| Type | When to Use | Example |
|------|------------|---------|
| **Yes/No** | Binary confirmation | "Do you currently track chemical expiration dates?" |
| **Multiple Choice** | Selecting from known options | "Which chemical search method would you use most? (a) Name (b) CAS number (c) Location (d) Expiration date" |
| **Likert Scale** | Measuring agreement or satisfaction | "Rate your satisfaction with the current inventory process: 1 (Very Dissatisfied) to 5 (Very Satisfied)" |
| **Ranking** | Ordering preferences | "Rank these features from 1 (most important) to 5 (least important)" |
| **Forced Choice** | Tradeoff analysis | "If you could only have one, which would you choose: faster search OR expiration alerts?" |

### Scale Design

**Likert Scales:**
- Use 5 or 7 points (5 is most common)
- Always label all points, not just endpoints
- Include a neutral midpoint (e.g., "Neither Agree nor Disagree")
- Use balanced labels (equally spaced positive and negative)

```
1 = Strongly Disagree
2 = Disagree
3 = Neither Agree nor Disagree
4 = Agree
5 = Strongly Agree
```

**Ranking Questions:**
- Limit to 5-7 items (more is cognitively overwhelming)
- Clarify what "1" means (most important or least important)
- Forced ranking is better than allowing ties when you need clear priorities

**Forced Choice:**
- Present exactly 2 options
- Use when you need to force a tradeoff decision
- Do not combine with Likert (different cognitive tasks)

### Why This Works
- **Quantitative data** supports priority debates with numbers instead of opinions
- **Wide reach** ensures the loudest stakeholder does not dominate requirements
- **Anonymity** reduces groupthink and social desirability bias
- **Structured format** makes results comparable across respondents

### Anti-Patterns
- **The Discovery Questionnaire** -- Trying to discover requirements from scratch with a survey. Surveys confirm; they do not explore.
- **The 50-Question Monster** -- Completion rates drop 20% for every 5 questions beyond 15. Keep it short.
- **The Leading Scale** -- "How much do you love this feature? (1) Love it (2) Really love it (3) Cannot live without it." No negative option.
- **The Double-Barreled Question** -- "Is the current system fast and easy to use?" Fast AND easy are two separate questions.

## Application

Use `template.md` for the questionnaire structure.

### Step 1: Define the Questionnaire Objective

Before writing questions, define:
1. **What decision will this data inform?** (e.g., "Which features to include in Release 1")
2. **What do you already know?** (from interviews and observations)
3. **What gap does this questionnaire fill?** (e.g., "We know 5 users want alerts, but do the other 195 agree?")
4. **Who is the target audience?** (user classes, departments, experience levels)

### Step 2: Draft Questions

**Question ordering rules:**
1. Start with easy, factual questions (demographics, role, experience)
2. Move to opinion and preference questions
3. Place sensitive or complex questions in the middle (not first or last)
4. End with open-ended questions (for additional comments)
5. Group related questions together

**Bias avoidance checklist:**
- [ ] No leading questions ("Do you agree that...")
- [ ] No double-barreled questions (one concept per question)
- [ ] No loaded terms ("obsolete system" vs. "current system")
- [ ] No assumption of knowledge ("Rate the API performance" when users may not use the API)
- [ ] Balanced scales (equal positive and negative options)
- [ ] Randomize option order for multiple-choice questions when possible

### Step 3: Design the Response Structure

For each question, specify:
- Question type (open/closed, scale type)
- Required or optional
- Response options (with clear labels)
- Skip logic (if applicable: "If you answered No to Q3, skip to Q7")

### Step 4: Pilot Test

Before full deployment:
1. Give the questionnaire to 3-5 people
2. Time how long it takes (target: under 10 minutes)
3. Ask: "Were any questions confusing?" and "Did you want to answer something not asked?"
4. Revise based on feedback

### Step 5: Deploy and Collect

**Distribution strategies by audience size:**

| Audience | Method | Target Response Rate |
|----------|--------|---------------------|
| < 50 | Direct email with personal appeal | 60-80% |
| 50-200 | Email with management endorsement | 40-60% |
| 200+ | Multiple channels (email, intranet, meetings) | 30-50% |

**Tips for higher response rates:**
- Keep total time under 10 minutes
- Send from a person, not a system ("From: Alex Rivera" not "From: noreply@")
- Explain how results will be used
- Set a clear deadline (7-10 business days)
- Send one reminder at the midpoint

### Step 6: Analyze Results

1. Calculate response rate and check for non-response bias (did certain groups under-respond?)
2. For Likert scales: report mean, median, and distribution (a mean of 3.5 can mask a bimodal split)
3. For ranking questions: calculate weighted scores and rank order
4. For open questions: code responses into themes
5. Cross-tabulate by user class to find differences between groups
6. Report findings and connect to requirements decisions

---

## Examples

See `examples/sample.md` for a complete requirements questionnaire with analysis.

Mini example excerpt:

```markdown
**Q5: Rank the following ChemTrack features by importance (1 = most important):**
- [ ] Expiration date alerts
- [ ] Search by CAS number
- [ ] Automated compliance reporting
- [ ] Mobile data entry in the lab
- [ ] Duplicate chemical detection

**Results (n=87 respondents):**
| Feature | Weighted Score | Rank |
|---------|---------------|------|
| Expiration alerts | 4.3 | 1 |
| Search by CAS number | 3.8 | 2 |
| Mobile data entry | 3.2 | 3 |
| Duplicate detection | 2.5 | 4 |
| Compliance reporting | 1.2 | 5 |
```

## Common Pitfalls

### Pitfall 1: Using Questionnaires for Discovery
**Symptom:** First stakeholder contact is a survey with open-ended questions like "What do you need?"

**Consequence:** Low-quality, vague responses. You do not know enough to ask good questions yet.

**Fix:** Interview and observe first. Use questionnaires to validate and prioritize what you already learned.

---

### Pitfall 2: Double-Barreled Questions
**Symptom:** "Is the current system fast and easy to use?" combines two concepts.

**Consequence:** If the respondent thinks it is fast but hard to use, they cannot answer accurately. Data is uninterpretable.

**Fix:** One concept per question. Split into "Is the current system fast?" and "Is the current system easy to use?"

---

### Pitfall 3: Ignoring Non-Response Bias
**Symptom:** 30% response rate, but you report results as representative.

**Consequence:** The 70% who did not respond may have different needs. Often, satisfied users do not bother responding, skewing results negative.

**Fix:** Track who responded and who did not. Follow up with non-respondents. Report the response rate alongside every finding.

---

### Pitfall 4: Too Many Questions
**Symptom:** Questionnaire has 40+ questions. Completion rate is 15%.

**Consequence:** Only the most motivated (or most frustrated) stakeholders complete it. Results are biased.

**Fix:** Limit to 15-20 questions. Every question must pass: "What decision will this answer inform?" Cut questions that do not pass.

---

### Pitfall 5: Unbalanced Scales
**Symptom:** Scale options are: Excellent, Good, Fair, Poor. Three positive options and one negative.

**Consequence:** Responses skew positive. You cannot distinguish "satisfied" from "very satisfied."

**Fix:** Use balanced scales: Very Satisfied, Satisfied, Neutral, Dissatisfied, Very Dissatisfied.

## References

### Related Skills
- `skills/elicitation-interview/SKILL.md` -- Interviews provide the depth that questionnaires lack
- `skills/observation-analysis/SKILL.md` -- Observations provide behavioral data that questionnaires cannot capture
- `skills/moscow-prioritization/SKILL.md` -- Questionnaire ranking results feed into MoSCoW prioritization
- `skills/stakeholder-analysis/SKILL.md` -- Identifying the target audience for the questionnaire

### External Frameworks
- Karl Wiegers & Joy Beatty, *Software Requirements, Third Edition* (2013) -- Chapter 7: Requirements Elicitation (Questionnaire section)
- Arlene Fink, *How to Conduct Surveys* (2016) -- Survey design methodology
- Don Dillman, *Internet, Phone, Mail, and Mixed-Mode Surveys* (2014) -- Response rate optimization

---

**Skill type:** Component
**Dependencies:** `skills/stakeholder-analysis/SKILL.md`, `skills/elicitation-interview/SKILL.md`
**Used by:** `skills/requirements-analysis-process/SKILL.md`, `skills/moscow-prioritization/SKILL.md`
