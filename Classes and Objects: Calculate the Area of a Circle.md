# Classes and Objects in Python: Calculate the Area of a Circle

## 🎯 Aim
To write a Python program that calculates the **area of a circle** based on the radius provided by the user. This program uses a class named `cse` and a method `mech` to perform the calculation.

## 🧠 Algorithm
1. **Get user input**: Take the radius of the circle as input from the user.
2. **Define the class**: Create a class named `cse`.
3. **Define the method**: Inside the class, define the method `mech` to calculate the area of the circle using the formula:  
   Area = pi *r^2 
4. **Execute the program**: Create an object of the class and call the method with the radius value.

## 🧾 Program

**Source File:** [circle_area.py](programs/circle_area.py)

```python
# Classes and Objects in Python: Calculate the Area of a Circle

import math

radius = float(input("Enter the radius of the circle: "))

class cse:
    def mech(self, r):
        area = math.pi * (r ** 2)
        print(f"Area of the circle: {area:.2f}")

obj = cse()
obj.mech(radius)
```

![circle_area.py Source Code](screenshots/circle_area_code.png)

## Output

```text
Enter the radius of the circle: 7
Area of the circle: 153.94
```

## Result

The Python program using class `cse` and method `mech` to calculate and display the area of a circle was implemented, executed, and verified successfully.

![circle_area.py Execution Result](screenshots/circle_area_output.png)

