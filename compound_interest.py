import math


def calculate(initialDeposit, interest, contribution, compoundingType, timePeriod):
    # Contributions are made at the end of each compounding period.
    if not all(math.isfinite(x) for x in (initialDeposit, interest, contribution, compoundingType, timePeriod)):
        raise ValueError("Enter finite numbers.")
    if compoundingType not in (1, 12):
        raise ValueError("Choose 1 (annual) or 12 (monthly).")
    if min(initialDeposit, interest, contribution, timePeriod) < 0:
        raise ValueError("Enter non-negative values.")
    periods = compoundingType * timePeriod
    if not math.isclose(periods, round(periods), rel_tol=0, abs_tol=1e-9):
        raise ValueError("Duration must contain a whole number of compounding periods.")
    periods = round(periods)
    deposited = initialDeposit + contribution * periods
    rate = interest / 100 / compoundingType
    if rate == 0:
        totalAmount = deposited
    else:
        # log1p/expm1 avoid cancellation when the rate is very small.
        growth_minus_one = math.expm1(periods * math.log1p(rate))
        totalAmount = initialDeposit * (1 + growth_minus_one) + contribution * growth_minus_one / rate
    if not math.isfinite(totalAmount) or not math.isfinite(deposited):
        raise ValueError("Result is too large.")
    return totalAmount, totalAmount - deposited


if __name__ == "__main__":
    print("Welcome To Kaden's Compound Interest Calculator")
    try:
        initialDeposit = float(input("Enter initial deposit ($): "))
        interest = float(input("Enter nominal annual interest (%): "))
        contribution = float(input("Enter contribution per compounding period ($): "))
        compoundingType = int(input("Enter compound type (1 or 12): "))
        timePeriod = float(input("Enter time period (years): "))
        totalAmount, totalInterestEarned = calculate(initialDeposit, interest, contribution, compoundingType, timePeriod)
        print(f"Total amount is: ${totalAmount:,.2f}")
        print(f"Total interest earned: ${totalInterestEarned:,.2f}")
    except (ValueError, OverflowError) as error:
        print(f"Invalid data: {error}")
