#Author Sebastian Szot
#Topic - Compound Interest Loops
#
#Formula for calculation compound interest using loops
#fDeposit - Starting balance
#fInterest_Input - Interest Rate (calculated on decimal number and calculated again for one month)
#iMonths - Amount of months for compound
#fGoal - If user have specific balance goal can provide here otherwise type 0 to ignore.
#Inputs from users can be only positive numeric value


#Input

#Deposit
fDeposit = 0
while fDeposit <= 0:
    try:
        fDeposit = float(input("What is the Original Deposit (positive value): "))
        if fDeposit <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#Interest Rate in %
fInterest_Input = 0
while fInterest_Input <= 0:
    try:
        fInterest_Input = float(input("What is the Interest Rate (positive value): "))
        if fInterest_Input <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#Number of Months
iMonths = 0
while iMonths <= 0:
    try:
        iMonths = int(input("What is the Number of Months (positive value): "))
        if iMonths <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#Goal Amount
fGoal = -1
while fGoal < 0:
    try:
        fGoal = float(input("What is the Goal Amount (can enter 0 but not negative): "))
        if fGoal < 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a 0 or greater")

#Calculation

#Rate calculation and calculating on monthly rate
fInterest_Rate = float(fInterest_Input / 100)
fMonthly_Interest_Rate = float(fInterest_Rate / 12)

#Collected Amount
fCurrent_Money = fDeposit
iMonth_Counter = 1

#While loop for calculating specific amount of months
while iMonth_Counter <= iMonths:

    #Calculation interest one month
    fOne_Month_Interest = fCurrent_Money * fMonthly_Interest_Rate

    #Adding interest from one month
    fCurrent_Money = fCurrent_Money + fOne_Month_Interest

    # Output without specific balance to achieve
    print("Month:\t", iMonth_Counter, " Account Balance is: $ ", format(fCurrent_Money, ',.2f'))

    #Counting Months
    iMonth_Counter = iMonth_Counter + 1

#While loop and condition for calculating specific balance to achieve
if fGoal == 0:
    # Skip calculation
    print()

else:
    fGoal_Target = fDeposit
    iAmount_of_Months = 0

    while fGoal_Target < fGoal:

        #Calculating interest one month
        fOne_Month_Interest = fGoal_Target * fMonthly_Interest_Rate

        #Adding interest from one month
        fGoal_Target = fGoal_Target + fOne_Month_Interest

        #Counting Months to achieving Goal
        iAmount_of_Months = iAmount_of_Months + 1

    # Output with specific balance to achieve
    print("It will take:\t", format(iAmount_of_Months, '.0f'), " months to reach the goal of $ ", format(fGoal, ',.2f'))
