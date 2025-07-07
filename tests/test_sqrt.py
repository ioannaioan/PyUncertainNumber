from pyuncertainnumber import UncertainNumber as UN
import numpy as np

# 1. Create an UncertainNumber representing an interval
# For this example, let's use a simple interval [16, 25]
interval_un = UN(essence='interval', bounds=[16, 25])

print(f"Original UncertainNumber: {interval_un}")

# 2. Get the square root using the .sqrt() method
sqrt_un = interval_un.sqrt()


# 3. Print the result
print(f"Square root of the UncertainNumber: {sqrt_un}") 
# Expected output will be an UncertainNumber representing the interval [4.0, 5.0]