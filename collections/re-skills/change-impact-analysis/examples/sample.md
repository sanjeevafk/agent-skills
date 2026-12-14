# Change Impact Analysis Example

## Example: ChemTrack Lab Inventory System -- CR-007 Barcode Scanning

```markdown
# Change Impact Analysis

## Change Request Summary

| Attribute | Value |
|-----------|-------|
| **CR ID:** | CR-007 |
| **Date Submitted:** | 2025-05-10 |
| **Requester:** | Dr. James Lee (Lab Director) |
| **Change Type:** | Enhancement |
| **Priority:** | Medium |
| **Description:** | Add barcode scanning for chemical container identification to auto-populate records instead of manual keyboard entry. |
| **Rationale:** | Manual entry takes ~2 min per container. Scanning reduces this to ~15 seconds and cuts data entry errors. |

## Implications Checklist
- [ ] Conflicts with existing requirements? -- No
- [x] Affects quality attributes? -- Performance (scan latency < 2s), Usability
- [x] Requires architecture changes? -- New hardware interface layer
- [x] Affects external interfaces? -- Barcode scanner hardware API
- [ ] Alters business rules? -- No
- [x] Introduces regulatory obligations? -- GHS barcode format compliance
- [x] Affects user docs or training? -- New scanning workflow
- [ ] Invalidates existing test cases? -- No
- [x] Creates new dependencies? -- Barcode hardware procurement (6-week lead time)

## Affected Work Products

| Work Product | Specific Items | Nature of Change |
|-------------|---------------|-----------------|
| SRS | FR-01 (Chemical entry); new FR-45 (Barcode scanning) | Modify; Add |
| SRS | NFR-03 (Response Time) | Modify -- add scan latency target |
| Architecture | Component diagram; interface specification | Add ScannerInterface module |
| UI Design | Chemical entry screen | Add scan button and feedback area |
| Test Plan | Integration and performance test suites | Add scanning test cases |
| User Manual | Chemical entry procedures | Add scanning workflow |
| Training | Lab technician module | Add scanning procedures |
| Deployment | Hardware installation for 5 labs | Add installation procedures |

## Effort and Schedule Estimate

| Task | Estimated Effort |
|------|-----------------|
| Requirements update | 4 hours |
| Architecture update | 8 hours |
| UI design update | 6 hours |
| Scanner API integration | 24 hours |
| GHS barcode parser | 8 hours |
| Unit and integration tests | 20 hours |
| Performance tests | 4 hours |
| Documentation and training | 8 hours |
| Hardware installation (5 labs) | 8 hours |
| **Total** | **90 hours (~2.5 dev-weeks)** |

- **Schedule impact:** +1.5 sprints if in Release 1; +0 if deferred to Release 2
- **Cost impact:** $10,800 development + $3,500 hardware = $14,300 total

## Risks and Alternatives

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Scanner incompatible with lab environments | Medium | High | Specify industrial-grade; pilot in 1 lab first |
| GHS barcode parsing errors | Low | Medium | Validate against GHS Rev. 9 test dataset |
| Procurement delays beyond 6 weeks | Medium | Medium | Start procurement immediately |

| Alternative | Pros | Cons | Effort |
|------------|------|------|--------|
| Barcode scanning as proposed | Fastest entry; fewest errors | High cost; hardware dependency | 90 hrs + $3,500 |
| Auto-complete with chemical DB | No hardware needed | Slower than scanning | 30 hrs |
| Do nothing (manual entry) | No cost | Slow, error-prone entry continues | 0 hrs |

## Recommendation
**Recommendation:** Defer to Release 2
**Rationale:** Manual entry workaround is adequate for Release 1. Hardware lead
time creates schedule risk. Implement auto-complete (30 hrs) as interim solution.
**Conditions:** Start hardware procurement now for Release 2 readiness.

## CCB Decision
| Date | Decision | Decided By | Conditions |
|------|----------|-----------|------------|
| 2025-05-15 | Deferred to Release 2 | M. Johnson, S. Chen, T. Rivera | Procurement initiated; auto-complete approved as CR-008 |
```

**Why this works:**
- Implications checklist reveals non-obvious impacts (GHS compliance, hardware drivers)
- Affected work products traced systematically across all artifact types
- Effort includes testing, documentation, and hardware -- not just coding
- Three alternatives compared including "do nothing"
- Recommendation is actionable with conditions and interim mitigation
