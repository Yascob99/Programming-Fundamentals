number = input("Number Between 1 and 1000: ")
# declare the default of the total
total = 0
# Do the following for each digit in the provided number.
for i in range(len(number)):
    # Since strings are indexible get the character at that location and convert it to an integer, then add it to the total
    total += int(number[i])
print(f'The sum of digits is {total}.')