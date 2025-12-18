#Author Sebastian Szot
#Topic - Compound Interest
#
#Formula for calculation compound interest.
#FV = PV(1+ r/m)**mt
#FV - Future Value
#PV - Principal Investment
#R - Interest Rate (requiring conversion for calculation - r = R/100)
#t - Number of Periods
#m - Compounding (Yearly = 1, Quarterly = 4, Monthly = 12, Daily = 365)
#
#Provided Information
#PV = 1000, R=2.5, t=2, m=12.
#Result for FV = $1051.22

#Input

#Principal Investment
fStarting_Principal = float(input("Enter the starting principal: "))

#Interest Rate in %
fInterest_Input = float(input("Enter the annual interest rate: "))

#Compounding
iInterest_Compounded = int(input("How many times per year is the interest compounded? "))

#Number of Periods
fTime_of_Earning = float(input("For how many years will the account earn interest? "))

#Calculation

#Rate calculation
fInterest_Rate = float(fInterest_Input / 100)

#Calculating Formula
fFuture_Value = fStarting_Principal * (1 + fInterest_Rate / iInterest_Compounded) ** (iInterest_Compounded * fTime_of_Earning)

#Output

#Conversion of years into integer
fTime_of_Earning = int(fTime_of_Earning)

#Printing solution of the Formula
print("At the end of", fTime_of_Earning, "years you will have $", format(fFuture_Value, ",.2f"))