# Author: Sebastian Szot
# Topic - Grade Analyzer
#
# Calculation Formula
#
# With dropping lowest score - AverageScore = (Score 1 + Score 2 + Score 3) / 3
# Each option need to be checked
# Drop Lowest = Y
#
# Without dropping lowest score - AverageScore = (Score 1 + Score 2 + Score 3 + Score 4) / 4
# Drop Lowest = N
#
# Input

sName = str(input("Name of person that we are calculating the grandes for: "))
iScore1 = int(input("Test 1: "))
iScore2 = int(input("Test 2: "))
iScore3 = int(input("Test 3: "))
iScore4 = int(input("Test 4: "))
sDrop = str(input("Do you wish to Drop the Lowest Grade Y or N: "))

# Input Validation - Score can not be less than 0

if iScore1 < 0 or iScore2 < 0 or iScore3 < 0 or iScore4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

# Finding lowest score and calculation for every scenario

if sDrop == "Y":

    # Finding the lowest score to drop

    if iScore1 <= iScore2 and iScore1 <= iScore3 and iScore1 <= iScore4:
        fAverageScore = (iScore2 + iScore3 + iScore4) / 3
    elif iScore2 <= iScore1 and iScore2 <= iScore3 and iScore2 <= iScore4:
        fAverageScore = (iScore1 + iScore3 + iScore4) / 3
    elif iScore3 <= iScore1 and iScore3 <= iScore2 and iScore3 <= iScore4:
        fAverageScore = (iScore1 + iScore2 + iScore4) / 3
    else:
        fAverageScore = (iScore1 + iScore2 + iScore3) / 3

elif sDrop == "N":

    # When user decide to not drop lowest score

    fAverageScore = (iScore1 + iScore2 + iScore3 + iScore4) / 4

else:
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

#Converting Scores into Letter Grade

if fAverageScore >= 97.0:
     sGRADE = "A+"
elif fAverageScore >= 94.0:
       sGRADE = "A"
elif fAverageScore >= 90.0:
    sGRADE = "A-"
elif fAverageScore >= 87.0:
    sGRADE = "B+"
elif fAverageScore >= 84.0:
    sGRADE = "B"
elif fAverageScore >= 80.0:
    sGRADE = "B-"
elif fAverageScore >= 77.0:
    sGRADE = "C+"
elif fAverageScore >= 74.0:
    sGRADE = "C"
elif fAverageScore >= 70.0:
    sGRADE = "C-"
elif fAverageScore >= 67.0:
    sGRADE = "D+"
elif fAverageScore >= 64.0:
    sGRADE = "D"
elif fAverageScore >= 60.0:
    sGRADE = "D-"
else:
    sGRADE = "F"

#Output

print(sName, " test average is: ", format(fAverageScore, ',.1f'))
print("Letter Grade for the test is: ", sGRADE)