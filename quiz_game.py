print('Welcome to ** Quiz Game ** \n')

# create a tuple of questions
questions = (
                "How many elements are in the periodic table?: ",
                "Which animal lays the largest eggs?: ",
                "What is the most abundant gas in Earth's atmosphere?: ",
                "How many bones are in the human body?: ",
                "Which planet in the solar system is the hottest?: "
            )

options = (
            ("A. 116", "B. 117", "C. 118", "D. 119"),
            ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
            ("A. Nitrogen", "B. Oxygen", "C. Carbon-Dioxide", "D. Hydrogen"),
            ("A. 206", "B. 207", "C. 208", "D. 209"),
            ("A. Mercury", "B. Venus", "C. Earth", "D. Mars")
        )

answers = ('C', 'D', 'A', 'A', 'B')
guesses = []
score = 0
question_num = 0

i = 0
for question in questions:
    print('------------------------')
    print(f"Q{i + 1}. {question}")

    for option in options[question_num]:
        print(option)

    guess = input('Enter (A, B, C, D): ').upper()
    guesses.append(guess)

    question_num += 1
    i += 1

print('\n----------------------------')
print('           Summary          ')
print('----------------------------')

i = 0
for guess in guesses:
    print(f"Q{i + 1}. {questions[i]}")
    print(f"Answer. {guess}")
    if guess == answers[i]:
        score += 5
        print('Correct!')
    else:
        print('Incorrect!')
        print(f'{answers[i]} is the correct answer')
    i += 1
    print('\n')

print(f'Your total score is: {score}.')
