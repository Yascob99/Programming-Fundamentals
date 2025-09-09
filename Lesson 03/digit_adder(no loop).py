number = int(input("Number Between 1 and 1000: "))
# Thousand's places
first_digit = number//1000
number -= first_digit*1000
# Hundred's place
second_digit = number//100
number -= second_digit*100
#Ten's place
third_digit = number//10
number -= third_digit*10
# One's place is the remainder
fouth_digit = number//1
total = first_digit + second_digit + third_digit + fouth_digit
print(f"The total of all digits combined is {total}.")