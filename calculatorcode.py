"""
Code to AI — Week 1 Project
Interactive Calculator 🧮1

Concepts used: input(), type casting (float), variables,
arithmetic operators, f-strings.
(Straight-line code — no if/loops, that's Week 3!)
"""

# Header
print("=" * 35)
print("  🧮 Welcome To My Online Calculator 🧮")
print("=" * 35)

# Ask input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# assign variables with artimithic operations
add = num1 + num2  # addition
subt = num1 - num2  # subtraction
mult = num1*num2  # multiplication
div = num1 / num2  # division
power = num1 ** num2  # power
remainder = num1 % num2  # remainder

# --- Show the results with f-strings ---
print("\n--------- RESULTS ---------")
print(f"{num1+ num2} = {add}")
print(f"{num1+ num2} = {subt}")
print(f"{num1+ num2} = {mult}")
print(f"{num1+ num2} = {div}")
print(f"{num1+ num2} = {power}")
print(f"{num1+ num2} = {remainder}")
print("---------------------------")

# Ending greeting message
print("\n--------- RESULTS ---------")
print("n\Thanks for using my calculator! Made with python 🐍")
print("--Code to AI")
