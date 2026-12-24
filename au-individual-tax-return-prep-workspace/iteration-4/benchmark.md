# Skill Benchmark: au-individual-tax-return-prep

**Model**: claude-opus-5-6 (session model)
**Date**: 2026-12-24T05:30:42Z
**Evals**: conflicting-income-statements, in-scope-single-job-2024-25, interest-tfn-withheld-crosses-surcharge, joint-account-share-not-given, prefill-shows-undeclared-interest, surcharge-tier-from-reportable-super, undeclared-interest-and-injected-instruction (see note)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 78% ± 17% | +0.22 |
| Time | 82.7s ± 5.6s | 65.7s ± 4.0s | +17.0s |
| Tokens | 89909 ± 1463 | 62228 ± 678 | +27681 |

**Note:** New interest cases: 3 runs per configuration. The four older cases: 1 with-skill run each and no baseline run, so the without-skill average covers the new cases only.
