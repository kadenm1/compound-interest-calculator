# Test results and annotated code review

Tested 9 December 2026 by running the submitted, unchanged Python script locally with six sets of inputs.

Inputs are initial deposit, nominal annual interest percentage, contribution per period, compounding frequency, and years.

| Scenario | Inputs | Expected | Observed | Status |
|---|---|---|---|---|
| Annual | 1000, 5, 100, 1, 2 | $1,307.50 | invalid data | Fail |
| Monthly | 1000, 5, 100, 12, 2 | $3,623.53 | invalid data | Fail |
| Zero rate | 1000, 0, 100, 12, 2 | $3,400.00 | invalid data | Fail |
| Unsupported frequency | 1000, 5, 100, 4, 2 | Reject | invalid data | Pass |
| Zero frequency | 1000, 5, 100, 0, 2 | Reject | invalid data | Pass |
| Nonnumeric deposit | abc, 5, 100, 1, 2 | Reject cleanly | Unhandled ValueError | Fail |

**Result: 2/6 cases met their expected outcome.** The two passing rejection cases do not establish correct validation because valid frequencies are also rejected. The calculation itself was not reached in these runs.

## Annotated findings

- Lines 10–12: `compoundingType != 1 or compoundingType != 12` always evaluates to true. For 1, the second comparison is true; for 12, the first is true. Replace OR with AND, or use a membership check.
- Lines 15–18: `n` is assigned but never used.
- Line 20: the ordinary-annuity formula assumes end-of-period contributions. At zero interest, the denominator becomes zero; this is a latent error, currently masked by the validation bug.
- Lines 4–8: nonnumeric input raises an unhandled ValueError. Consider rejecting invalid or non-finite numbers and defining supported deposits and durations.
- Lines 22–23: monetary output could be formatted to two decimal places.

## Next steps

Correct the validation, handle zero interest, remove the unused variable and rerun the same tests. No replacement implementation is included; the submitted source is preserved.
