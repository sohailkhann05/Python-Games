# Programming Steps
# Gemerate a random number
# Ask the user to make a guess
# if not a valid number
#   print an error
# if number < guess
#   print too low
# if number > guess
#   print too high
# else
#   print well done

import random

print('Welcome to ** Number Guessing Game **')

# Method 1
# while True:
#     n = int(input('Guess the number between 1 and 100: '))
#     if 1 <= n <= 100:
#         if n == 8:
#             print('Congratulations! You guessed the number.')
#             break
#         elif n > 5 and n < 10:
#             print('Too close!')
#         elif n < 5:
#             print('Too low!')
#         elif n >= 11:
#             print('Too high!')
#     else:
#         print('Please enter a valid number')

# Method 2
number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input('Guess the number between 1 and 100: '))

        if guess < number_to_guess:
            print('Too low!')
        elif guess > number_to_guess:
            print('Too high!')
        else:
            print('Congratulations! You guessed the number.')
            break
    except ValueError:
        print('Please enter a valid number')
