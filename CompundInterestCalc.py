print("----------------------------------------------")
print("Welcome To Kadens Compound interest Calculator")
print("----------------------------------------------")
try:
    initialDeposit = float(input("Enter initial deposit ($): "))
    interest =float(input("Enter interest (%):  "))
    contribution = float(input("Enter contribution ($): "))
    compoundingType = float(input("Enter compound type (1 or 12): "))
    timePeriod = float(input("Enter time period (years): "))
except ValueError:
    print("invalid data, Please enter a numeric value")
    exit()

if compoundingType != 1 and compoundingType != 12:
    print("invalid data")
    exit()
if interest < 0:
    print("invalid data, please enter a value larger than 0 or equal to 0")
    exit()
if contribution < 0:
    print("invalid data, please enter a value larger than 0 or equal to 0")



totalAmount = initialDeposit * (1 + (interest/100) / compoundingType) ** (compoundingType*timePeriod) + contribution * ((1 + (interest/100) / compoundingType) ** (compoundingType*timePeriod) - 1) / ((interest/100) / compoundingType)
totalInterestEarned = totalAmount - (initialDeposit + contribution * compoundingType * timePeriod)
print(f"Total amount is: ${totalAmount:,.2f}")
print(f"Total interest earned: ${totalInterestEarned:,.2f}")


