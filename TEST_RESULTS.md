# Test results and annotated code review

## V2 — 9 December 2026

Both submitted versions were executed unchanged. Expected numerical balances were independently calculated using a period-by-period Decimal calculation. No replacement source code was used.

### Original regression suite

Inputs: initial deposit, nominal annual interest percentage, contribution per period, compounding frequency, years. Numerical outputs below give balance / interest.

| Scenario | Inputs | Expected | V2 observed | V1 | V2 |
|---|---|---|---|---|---|
| Annual | 1000, 5, 100, 1, 2 | $1,307.50 / $107.50 | $1,307.50 / $107.50 | Fail | Pass |
| Monthly | 1000, 5, 100, 12, 2 | $3,623.53 / $223.53 | $3,623.53 / $223.53 | Fail | Pass |
| Zero rate | 1000, 0, 100, 12, 2 | $3,400.00 / $0.00 | ZeroDivisionError | Fail | Fail |
| Unsupported frequency | 1000, 5, 100, 4, 2 | Reject | invalid data | Pass | Pass |
| Zero frequency | 1000, 5, 100, 0, 2 | Reject | invalid data | Pass | Pass |
| Nonnumeric deposit | abc, 5, 100, 1, 2 | Reject cleanly | invalid data, Please enter a numeric value | Fail | Pass |

**Original suite: V1 2/6 (33.3%); V2 5/6 (83.3%). Improvement: 50 percentage points.**

### Design requirement: savings projection at 0% interest

I intentionally allow a 0% interest rate so users can project their accumulated savings from an initial deposit and regular contributions without earning interest. My aim is a multifunctional calculator: compound growth when interest is positive, and contribution-only savings projection when it is zero. For example, $1,000 initially plus $100 per month for two years at 0% should return $3,400.00, with $0.00 interest earned. V2 accepts zero as an input but still divides by zero; implementing this requirement and passing its regression test is a V3 objective.

### Additional V2 edge cases

Validation expectations here assume a savings model with finite nonnegative deposits, contributions, rates and durations, with whole compounding periods.

| Scenario | Inputs | Expected | Actual V2 | Result |
|---|---|---|---|---|
| Negative interest | 1000, -5, 100, 1, 2 | Reject | Error message, stops | Pass |
| Negative contribution | 1000, 5, -100, 1, 2 | Reject | Error message followed by $897.50 / $97.50 | Fail |
| Negative deposit | -1000, 5, 100, 1, 2 | Reject | $-897.50 / $-97.50 | Fail |
| Negative duration | 1000, 5, 100, 1, -2 | Reject | $721.09 / $-78.91 | Fail |
| Zero duration | 1000, 5, 100, 12, 0 | $1,000.00 / $0.00 | $1,000.00 / $0.00 | Pass |
| Decimal rate and contribution | 1000, 5.5, 50.25, 12, 0.5 | $1,332.79 / $31.29 | $1,332.79 / $31.29 | Pass |
| Fractional frequency | 1000, 5, 100, 1.5, 2 | Reject | invalid data | Pass |
| Nonfinite deposit | nan, 5, 100, 1, 2 | Reject | $nan / $nan | Fail |
| Fractional annual period | 1000, 5, 100, 1, 0.5 | Reject or define partial-period policy | $1,074.09 / $24.09 | Fail under whole-period model |

Additional suite: 4/9. Combined V2: 9/15 (60%).

### Annotated findings

- Lines 4–12: try/except ValueError now catches nonnumeric input.
- Lines 14–16: AND correctly rejects unsupported frequencies.
- Lines 17–19: negative interest is rejected.
- Lines 20–21: negative contribution prints an error but lacks an exit, so the calculation continues.
- Lines 5–9: negative deposits and durations and nonfinite input remain unhandled.
- Line 25: zero interest is allowed by validation but causes division by zero. Use a separate zero-rate branch. Whole-period contribution timing also needs explicit validation or a defined partial-period policy.
- Lines 27–28: f-strings correctly format numeric results to two decimal places, with comma separators.

### Next steps

Handle zero interest, stop after rejecting negative contributions, validate deposits and durations, and define finite-value and whole-period validation. The code is the student's submitted V2, unchanged. V1 remains in Git history.

---

## V1 — original test report (historical)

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
