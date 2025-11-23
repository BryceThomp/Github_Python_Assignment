# Simple Savings Tracker
# Author : Bryce Thompson

# Welcome message
print("Welcome to the Simple Savings Tracker!")

# Ask user for daily savings amount
amount = input("How much money did you save today? ")

# Convert input and handle erros
try:
    amount = float(amount)
except ValueError:
    print("Please enter a valid number.")
    exit()
weekly_total = amount * 7

# Clearly formatted output message
print(f"At this rate, you will save ${weekly_total:.2f} this week!")