# Compound Interest Calculator — V2

My first Python project for quantitative development. I set out to calculate the future value of an initial deposit and recurring contributions using the standard compound interest and ordinary annuity formula.

**Status:** Completed learning project (V2). 5/6 original tests passed, up from 2/6 in V1. Known limitations remain documented.

## My development progress

After testing V1, I researched the programming concepts I was struggling with and applied what I learned to my existing code. In V2, I corrected the Boolean validation condition, removed an unused variable, introduced exception handling, added negative-value checks and formatted the monetary outputs. Retesting showed that annual and monthly calculations now work correctly. Further validation and zero-interest handling are documented as potential future improvements.

## Purpose and design

I want the calculator to serve two purposes: estimate compound growth with interest and project total accumulated savings without interest. I deliberately allow 0% so users can calculate how much they will save through regular contributions alone. This second mode is a design requirement, not yet a working V2 feature: the zero-interest calculation remains unimplemented in the final V2 snapshot.

## Run my code

```bash
python3 CompundInterestCalc.py
```

The program takes an initial deposit, nominal annual interest rate, contribution per compounding period, annual or monthly compounding frequency (1 or 12), and duration in years.

## What I practised

- User input and numeric type conversion
- Translating financial formulas into Python arithmetic
- Boolean logic, debugging and exception handling
- Formatted output and incremental improvement using test results

## Model assumptions

Contributions occur at the end of each compounding period. The rate is constant, with no fees or taxes. The formula calculates both the final balance and interest earned.

## Test results

| Version | Original tests passed |
|---|---:|
| V1 | 2/6 (33.3%) |
| V2 | 5/6 (83.3%) |

See [TEST_RESULTS.md](TEST_RESULTS.md) for actual outputs, additional edge cases, annotated findings and the V1 report. Additional V2 cases passed: 4/9; combined: 9/15. I have concluded this learning project at V2 and retained the remaining issues for future reference.

Only my submitted source is included. Previous versions are preserved in Git history.
