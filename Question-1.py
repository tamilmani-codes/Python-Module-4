
import math


class cse:
  def mech(self, radius):
    area = math.pi * (radius**2)
    return area


# Get user input
r = float(input("Enter the radius of the circle: "))

# Create an object of the class and call the method
obj = cse()
result = obj.mech(r)

print(f"Area of the circle: {result:.2f}")
