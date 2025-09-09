seconds = int(input("Time in seconds: "))
# Use floor devision to get the total rounded down to a whole number which is the number of minutes.
minutes = seconds//60
# Use modulo to ge the remainder which is the number of seconds.
seconds = seconds%60
print(f'Your time is {minutes} minutes and {seconds} seconds.')