print("----------------------------------------------")
print("Welcome To Kadens Compound interest Calculator")
print("----------------------------------------------")
initialDeposit = float(input("Enter initial deposit ($): "))
interest =float(input("Enter interest (%):  "))
contribution = float(input("Enter contribution ($): "))
compoundingType = float(input("Enter compound type (1 or 12): "))
timePeriod = float(input("Enter time period (years): "))

if compoundingType != 1 and compoundingType != 12:
    print("invalid data")
    exit()

totalAmount = initialDeposit * (1 + (interest/100) / compoundingType) ** (compoundingType*timePeriod) + contribution * ((1 + (interest/100) / compoundingType) ** (compoundingType*timePeriod) - 1) / ((interest/100) / compoundingType)
totalInterestEarned = totalAmount - (initialDeposit + contribution * compoundingType * timePeriod)
print("Total amount is: ", "$", totalAmount)
print("Total interest earned: ", "$",totalInterestEarned)
