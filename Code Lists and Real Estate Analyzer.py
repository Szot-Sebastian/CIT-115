# Author: Sebastian Szot
# Topic - Code Lists and Real Estate Analyzer
#
# Create Median function
# Calculate Minimum, Maximum, Total, Average, Median and Commission

# Input validation to get positive numbers from user
def getFloatInput(sInput):
    while True:
        try:
            fSales_Price = float(input(sInput))
            if fSales_Price <= 0:
                print("Input a number that is greater than 0.")
            else:
                return fSales_Price
        except ValueError:
            continue

# Define Median function
def getMedian(sSales):
    iCount = len(sSales)
    iMedian = iCount // 2

# Finding the division of divided integer to figure out if list include even or odd number of records.
    if iCount % 2 == 1:
        return float(sSales[iMedian])
    else:
        return (sSales[iMedian - 1] + sSales[iMedian]) / 2.0

# Define Main function
def main():

# Creating a list for user input of property value
    sSales = []

    while True:
        fSales_Price = getFloatInput("Enter property sales value: ")
        sSales.append(fSales_Price)

        while True:
            sSales_Price_2 = input("Enter another value Y or N: ").strip().upper()
            if sSales_Price_2 == "Y":
                break
            elif sSales_Price_2 == "N":
                break
            else:
                continue

        if sSales_Price_2 == "N":
            break

# Sort list of user values saved in the list
    sSales.sort()

# Small loop for getting a Property counter
    iIndex = 1
    for fCounter in sSales:
        print("Property ", iIndex, "\t\t$", format(fCounter, ",.2f"))
        iIndex += 1

# Calculations of Minimum, Maximum, Total, Average, Median and Commission
    fMinimum = min(sSales)
    fMaximum = max(sSales)
    fTotal = sum(sSales)
    fAverage = sum(sSales) / len(sSales)
    fMedian = getMedian(sSales)
    fCommission = (sum(sSales) * .03)

# Showing output
    print("Minimum:\t\t\t$", format(fMinimum, ",.2f"))
    print("Maximum:\t\t\t$", format(fMaximum, ",.2f"))
    print("Total:\t\t\t\t$", format(fTotal, ",.2f"))
    print("Average:\t\t\t$", format(fAverage, ",.2f"))
    print("Median:\t\t\t\t$", format(fMedian, ",.2f"))
    print("Commission:\t\t\t$", format(fCommission, ",.2f"))

# Calling main function
main()
