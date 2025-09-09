COOKIES_PER_BAG = 40
CALORIES_PER_SERVING = 300
SERVINGS_PER_BAG = 10
CALORIES_PER_COOKIE = CALORIES_PER_SERVING*SERVINGS_PER_BAG/COOKIES_PER_BAG

cookies_consumed = int(input("How many cookies did you eat? "))

calories = CALORIES_PER_COOKIE * cookies_consumed
print (f'You ate {cookies_consumed} cookies.')
print (f'You consumed {calories} calories.')
