# Author: Sebastian Szot
# Topic - Paint Job with Functions and Output Files
#
# Required information
# - Square feet of the wall
# - Paint price
# - Feet per gallon of paint
# - Labor hours per gallon
# - Painting labor charge per hour
# Proper sales tax must be applied to the Estimate cost
# File has to be outputed in format [name]+_PaintJobOutput.txt

import math

# Input validation to get positive numbers from user
def getFloatInput(sInput):
    while True:
        try:
            fValue = float(input(sInput))
            if fValue <= 0:
                print("Input must be a positive numeric value.")
            else:
                return fValue
        except ValueError:
            print("Input must be a positive numeric value.")

# Define amount of paint rounded up and returned as an integer
def getGallonsOfPaint(fWall_Size, fFeet_Per_Gallon):
    fGallons_Needed = fWall_Size / fFeet_Per_Gallon
    iGallons_of_Paint = math.ceil(fGallons_Needed)
    return iGallons_of_Paint

# Define total labor hours
def getLaborHours(fLabor_Hours_Per_Gallon, iGallons_of_Paint):
    return fLabor_Hours_Per_Gallon * iGallons_of_Paint

# Define labor cost
def getLaborCost(fLabor_Hours, fLabor_Charge_Per_Hour):
    return fLabor_Hours * fLabor_Charge_Per_Hour

# Define cost of paint
def getPaintCost(iGallons_of_Paint, fPaint_Price):
    return iGallons_of_Paint * fPaint_Price

# Sales Taxes define (returns tax RATE)
def getSalesTax(sState):
    sState = sState.upper()

    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0

# Show cost estimate and write to file
def showCostEstimate(iGallons_of_Paint, fLabor_Hours, fPaint_Cost,
                     fLabor_Cost, fTax_Amount, fTotal_Cost,
                     sCustomer_LastName):

    sFileName = sCustomer_LastName + "_PaintJobOutput.txt"
    fOutFile = open(sFileName, "w")

    # helper to print to screen and file
    def print_and_write(sLine):
        print(sLine)
        fOutFile.write(sLine + "\n")

    print_and_write("Gallons of paint: " + str(iGallons_of_Paint))
    print_and_write("Hours of labor: " + format(fLabor_Hours, ".1f"))
    print_and_write("Paint charges: $" + format(fPaint_Cost, ",.2f"))
    print_and_write("Labor charges: $" + format(fLabor_Cost, ",.2f"))
    print_and_write("Tax: $" + format(fTax_Amount, ",.2f"))
    print_and_write("Total cost: $" + format(fTotal_Cost, ",.2f"))

    fOutFile.close()
    print("File:", sFileName, "was created.")

def main():
    # Collecting user input
    fWall_Size = getFloatInput("Enter wall space in square feet: ")
    fPaint_Price = getFloatInput("Enter paint price per gallon: ")
    fFeet_Per_Gallon = getFloatInput("Enter feet per gallon: ")
    fLabor_Hours_Per_Gallon = getFloatInput("How many labor hours per gallon: ")
    fLabor_Charge_Per_Hour = getFloatInput("Labor charge per hour: ")
    sState = input("State job is in: ")
    sCustomer_LastName = input("Customer last name: ")

    # Calculating using functions
    iGallons_of_Paint = getGallonsOfPaint(fWall_Size, fFeet_Per_Gallon)
    fLabor_Hours = getLaborHours(fLabor_Hours_Per_Gallon, iGallons_of_Paint)
    fLabor_Cost = getLaborCost(fLabor_Hours, fLabor_Charge_Per_Hour)
    fPaint_Cost = getPaintCost(iGallons_of_Paint, fPaint_Price)

    # Tax and total
    fTax_Rate = getSalesTax(sState)
    fTax_Amount = (fLabor_Cost + fPaint_Cost) * fTax_Rate
    fTotal_Cost = fLabor_Cost + fPaint_Cost + fTax_Amount

    # Output
    showCostEstimate(iGallons_of_Paint, fLabor_Hours, fPaint_Cost,
                     fLabor_Cost, fTax_Amount, fTotal_Cost,
                     sCustomer_LastName)

main()