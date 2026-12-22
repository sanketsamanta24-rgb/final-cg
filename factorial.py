import math

try:
    raw = input("Enter a non-negative whole number: ")
    n = int(raw)
    if n < 0:
        print("Factorial is not defined for negative numbers.")
    else:
        print(f"{n}! = {math.factorial(n)}")
except ValueError:
    print("Please enter a valid whole number (like 0, 5, or 12).")
