print("Welcome to the Simple Savings Tracker!")

amount = input("How much money did you save today?")

amount = float(amount)
weekly_total = amount * 7

print(f"At this rate, you will save ${weekly_total:.2f} this week!")

try:
    amount = float(amount)
except ValueError:
    print("Please enter a valid number.")
    exit()