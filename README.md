# Compound Interest Calculator

My first quantitative development learning project. I wanted to translate the standard compound-interest and ordinary-annuity equations into a Python command-line calculator.

## Project history

- `original_attempt.py` preserves my submitted first implementation, including a validation bug.
- `compound_interest.py` is a reviewed reference revision with input validation, a zero-rate branch and stable numerical calculations. These review changes are not presented as my independently written work.
- `test_compound_interest.py` contains review tests, including an independent period-by-period reference calculation.

## Run

```sh
python3 compound_interest.py
python3 -m unittest -v
```

## Model

Nominal annual interest, compounded annually (1) or monthly (12). Contributions are made at the end of each compounding period. All money amounts are non-negative; durations must represent whole compounding periods. The formula is the standard future value of a lump sum plus an ordinary annuity. It assumes a constant rate and no fees or taxes.

Example: $1,000 initial deposit, 5% nominal annual interest, $100 per year, annual compounding for 2 years produces $1,307.50, including $107.50 of interest.

## Review results

The original validation condition rejected every frequency. The reviewed revision passed 20 cases (10 balance comparisons and 10 invalid inputs) in a local Python test run. My next task is to implement and explain the fixes myself before claiming these skills as demonstrated independently.

Status: first implementation submitted; reviewed reference tested; independent revision pending.
