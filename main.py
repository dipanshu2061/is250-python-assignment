# Pseudocode:
# 1. Ask user for total bill amount
# 2. Ask user for amount of tip % they want to add
# 3. Calculate tip = bill * (percentage / 100)
# 4. Calculate total = bill + tip
# 5. Print tip and total rounded to two decimals

# Tip Calculator Project
# Ask the user for total bill amount
bill = float(input("Enter the bill amount: "))

# Ask the user for amount of tip % they want to add
tip_percent = float(input("Enter tip percentage: "))

# Calculate the tip
tip = bill * (tip_percent / 100)

# Calculate total
total = bill + tip

# Print the tip amount
print(f"Tip amount: ${tip:.2f}")

# Print the total amount
print(f"Total bill: ${total:.2f}")

# Closing message
print("Thank you for using the tip calculator!")

# End of Tip Calculator Project


