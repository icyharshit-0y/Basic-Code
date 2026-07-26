
# This code calculates the number of transistors on a chip after a certain number of years,
#  assuming the number of transistors doubles every two years.

transistors = 50000000
years = 10
transistors = transistors*2**(years/2)

print(transistors)