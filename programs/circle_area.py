# Classes and Objects in Python: Calculate the Area of a Circle

import math

radius = float(input("Enter the radius of the circle: "))

class cse:
    def mech(self, r):
        area = math.pi * (r ** 2)
        print(f"Area of the circle: {area:.2f}")

obj = cse()
obj.mech(radius)
