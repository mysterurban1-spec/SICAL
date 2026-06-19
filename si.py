# Prompting user for inputs and converting them to floating-point numbers
principal = float(input("Enter the principal amount ($): "))
rate = float(input("Enter the annual interest rate (%): "))
time = float(input("Enter the time period (in years): "))

# Applying the mathematical formula for Simple Interest
simple_interest = (principal * rate * time) / 100

# Calculating the final accumulated amount (Principal + Interest)
total_amount = principal + simple_interest

# Displaying the final outcomes using formatted strings (f-strings)
print(f"\n--- Financial Summary ---")
print(f"Calculated Simple Interest: ${simple_interest:,.2f}")
print(f"Total Accumulated Value: ${total_amount:,.2f}")
