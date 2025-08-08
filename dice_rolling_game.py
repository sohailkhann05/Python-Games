# Programming Steps
# Loop
# Ask: roll the dice?
# If user enters y
#   Generate two random numbers
#   Print them
# If user enters n
#   Print thank you message
#   Terminate
# Else
#   Print invalid choice

import random

# Method 1
print('Welcome to ** Dice Rolling Game **')
# flag = True

# def roll_the_dice():
#     print('Rolling the dice...')
#     die1 =  random.randint(1, 6)
#     die2 =  random.randint(1, 6)
#     print(f"({die1}, {die2})")

# while flag:
#     choice = input('Roll the dice? (y/n): ').lower()
#     if choice == 'y':
#         roll_the_dice()
#     elif choice == 'n':
#         flag = False
#     else:
#         print('Invalid choice!')
# else:
#     print('Thanks for playing...!')

# Method 2
while True:
    playing = input('Roll the dice? (y/n): ').lower()
    if playing == 'y':
        print('Rolling the dice...')
        die1 =  random.randint(1, 6)
        die2 =  random.randint(1, 6)
        print(f"({die1}, {die2})")
    elif playing == 'n':
        print('Thanks for playing...!')
        break
    else:
        print('Invalid choice!')
