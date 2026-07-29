"""
    This program checks if a person is eligible to drive based on their age, 
    whether they have a driver's license, and whether they have insurance.
"""



age = int(input())
has_license = input() == "true"
has_insurance = input() == "true"

result = age >= 18 and has_license and has_insurance

print(result)