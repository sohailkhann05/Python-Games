# Programming Steps
# Ask the user to make a choice
# if choice is not valid
#   print an error
# let the computer to make a choice
# print choices (emojies)
# determince the winner
# ask the user if they want to continue
# if not
#   terminate

import random

# Method 1
print('Welcome to ** Rock Paper Scissors Game **')

# # dictionary
# emojis = {'r' : 'Rock', 'p' : 'Paper', 's' : 'Scissors'}

# # tuples cannot be modifed
# choices = ('r', 'p', 's')

# while True:
#     choice = input('Rock, paper, scissors? (r/p/s): ').lower()
#     if choice not in choices:
#         print('Invalid choice!')
#         continue

#     computer_choice = random.choice(choices) # choose between the choices tuple

#     print(f'You choose:  {emojis[choice]}')
#     print(f'Computer choose:  {emojis[computer_choice]}')

#     if choice == computer_choice:
#         print('Tie!')
#     elif (
#         (choice == 'r' and computer_choice == 's') or 
#         (choice == 's' and computer_choice == 'p') or 
#         (choice == 'p' and computer_choice == 'r')):
#         print('You win!')
#     else:
#         print('You lose!')

#     should_continue = input('Continue? (y/n): ').lower()
#     if should_continue == 'n':
#         break

# Method 2
# def get_user_choice():
#     while True:
#         user_choice = input('Rock, paper, scissors? (r/p/s): ').lower()
#         if user_choice in choices:
#             return user_choice
#         else:
#             print('Invalid choice!')
#             continue

# def disply_choices(user_choice, computer_choice):
#     print(f'You choose:  {emojis[user_choice]}')
#     print(f'Computer choose:  {emojis[computer_choice]}')

# def determine_winner(user_choice, computer_choice):
#     if user_choice == computer_choice:
#         print('Tie!')
#     elif (
#         (user_choice == 'r' and computer_choice == 's') or 
#         (user_choice == 's' and computer_choice == 'p') or 
#         (user_choice == 'p' and computer_choice == 'r')):
#         print('You win!')
#     else:
#         print('You lose!')

# def play_game():
#     while True:
#         user_choice = get_user_choice()

#         computer_choice = random.choice(choices)

#         disply_choices(user_choice, computer_choice)

#         determine_winner(user_choice, computer_choice)

#         should_continue = input('Continue? (y/n): ').lower()
#         if should_continue == 'n':
#             print('Have a good day!')
#             break

# play_game()

# Method 3 - DRY (dont repeat yourself)

ROCK = 'r'
SCISSORS = 's'
PAPER = 'p'
1
# dictionary
emojis = {'r' : 'Rock', 'p' : 'Paper', 's' : 'Scissors'}

# tuples cannot be modifed
choices = tuple(emojis.keys())

def get_user_choice():
    while True:
        user_choice = input('Rock, paper, scissors? (r/p/s): ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print('Invalid choice!')
            continue

def disply_choices(user_choice, computer_choice):
    print(f'You choose:  {emojis[user_choice]}')
    print(f'Computer choose:  {emojis[computer_choice]}')

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print('Tie!')
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or 
        (user_choice == SCISSORS and computer_choice == PAPER) or 
        (user_choice == PAPER and computer_choice == ROCK)):
        print('You win!')
    else:
        print('You lose!')

def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        disply_choices(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)

        should_continue = input('Continue? (y/n): ').lower()
        if should_continue == 'n':
            print('Have a good day!')
            break

play_game()
