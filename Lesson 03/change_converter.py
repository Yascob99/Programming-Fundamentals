cash = float(input("How much is the change? "))
# multiply by 100 and convert to an int to prevent IEEE issues with math. In other words convert from dollars to cents.
cash = int(cash*100)
quarters = cash//25
cash -= quarters*25
# Print off the total number of Quarters then repeat for each coin.
print(f"Quarters: {quarters}")
dimes = int(cash//10)
cash -= dimes*10
print(f"Dimes: {dimes}")
nickels = int(cash//5)
cash -= nickels*5
print(f"Nickels: {nickels}")
# Since this is the smallest coin, we don't need a remainder since there should be none.
pennies = cash
print(f"Pennies: {pennies}")
