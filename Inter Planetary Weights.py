# Author: Sebastian Szot
# Topic - Inter Planetary Weights
#
# Formula for calculation weight on the other planets in Solar System.
# Weight = Earth Weight * Surface Gravity Factor

# Surface Gravity Factors
fMercury = 0.38
fVenus = 0.91
fMoon = 0.165
fMars = 0.38
fJupiter = 2.34
fSaturn = 0.93
fUranus = 0.92
fNeptune = 1.12
fPluto = 0.066

#Input from user.
sName = input("What is your name: ")
sEarthWeight = input("What is your weight: ")

#Convert string to float.
fEarthWeight = float(sEarthWeight)


# Formula to calculate weights.
fMercuryWeight = fEarthWeight * fMercury
fVenusWeight = fEarthWeight * fVenus
fMoonWeight = fEarthWeight * fMoon
fMarsWeight = fEarthWeight * fMars
fJupiterWeight = fEarthWeight * fJupiter
fSaturnWeight = fEarthWeight * fSaturn
fUranusWeight = fEarthWeight * fUranus
fNeptuneWeight = fEarthWeight * fNeptune
fPlutoWeight = fEarthWeight * fPluto

# Results for all planets in Solar System.
print(sName, "here are your weights on our Solar System\'s planets:")
print("Weight on Mercury" + (format(fMercuryWeight, "20.2f")))
print("Weight on Venus" + (format(fVenusWeight, "22.2f")))
print("Weight on Moon" + (format(fMoonWeight, "23.2f")))
print("Weight on Mars" + (format(fMarsWeight, "23.2f")))
print("Weight on Jupiter" + (format(fJupiterWeight, "20.2f")))
print("Weight on Saturn" + (format(fSaturnWeight, "21.2f")))
print("Weight on Uranus" + (format(fUranusWeight, "21.2f")))
print("Weight on Neptune" + (format(fNeptuneWeight, '20.2f')))
print("Weight on Pluto" + (format(fPlutoWeight, '22.2f')))