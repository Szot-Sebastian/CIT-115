# Author: Sebastian Szot
# Topic - Temperature Converter
#
#
# Calculation to get Celcius
# (5.0 / 9) * (User Temperature - 32)
# Fahrenheit temperature can not be greater than 212 degree
# Calculation to get Fahrenheit
# ((9.0 / 5.0) * User Temperature + 32)
# Celcius temperature can not be greater than 100 degree

# Welcome message

print("Sebastian Szot - Temperature Converter:")

# Input

fTemperature = float(input("Enter a temperature: "))
sScale = str(input("Enter C for celcius or F for fahrenheit: "))

# Condition check

if sScale == "C" or sScale == "c":
    if fTemperature > 100:
        print("Temp can not be > 100")
        raise SystemExit

# Calculation and Output

    else:
        fFahrenheit = ((9.0 / 5.0) * fTemperature + 32)
        print("The Fahrenheit equivalent is: ", format(fFahrenheit, ",.1f"))

# Condition check

elif sScale == "F" or sScale == "f":
    if fTemperature > 212:
        print("Temp can not be > 212")
        raise SystemExit

# Calculation and Output

    else:
        fCelcius = (5.0 / 9.0) * (fTemperature - 32)
        print("The Celsius equivalent is: ", format(fCelcius, ",.1f"))

# Information if not proper symbol was chosen

else:
    print("You must enter a F or C")
