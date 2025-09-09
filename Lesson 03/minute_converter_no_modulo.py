seconds = int(input("Time in seconds: "))
# Use floor devision to get the total rounded down to a whole number which is the number of minutes.
minutes = seconds//60
seconds -= minutes*60
print(f'Your time is {minutes} minutes and {seconds} seconds.')