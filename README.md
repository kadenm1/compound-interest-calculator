# Compound Interest Calculator

My first Python project for quantitative development. I set out to calculate the future value of an initial deposit and recurring contributions using the standard compound interest and ordinary annuity formula.

**Status:** In development — validation fix pending.

## Run my code

```bash
python3 CompundInterestCalc.py
```

The program takes an initial deposit, nominal annual interest rate, contribution per compounding period, annual or monthly compounding frequency (1 or 12), and duration in years.

## What I practised

- User input and numeric type conversion
- Translating a mathematical formula into Python arithmetic
- Exponentiation, conditional logic and debugging

## Model assumptions

Contributions occur at the end of each compounding period. The rate is constant, with no fees or taxes. The formula calculates both the final balance and interest earned.

## Review

See [TEST_RESULTS.md](TEST_RESULTS.md) for tests performed on my submitted source and annotated findings. The current version has a known Boolean validation bug that prevents valid inputs from reaching the calculation. I will implement the corrections myself.

