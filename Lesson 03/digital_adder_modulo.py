number = int(input("Number Between 1 and 1000: "))
# Thousands place
first_digit = number//1000
number = number%1000
# Hundreds place
second_digit = number//100
number = number%100
# Tens place
third_digit = number//10
number = number%10
# Ones place
fouth_digit = number
total = first_digit + second_digit + third_digit + fouth_digit
print(f"The total of all digits combined is {total}.")