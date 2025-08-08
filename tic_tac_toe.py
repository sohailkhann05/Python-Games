def print_board(x_state, z_state):
    indexes = list(range(9))
    for i in range(0, len(indexes), 3):
        cell1 = 'X' if x_state[i] else ('O' if z_state[i] else ' ')
        cell2 = 'X' if x_state[i+1] else ('O' if z_state[i+1] else ' ')
        cell3 = 'X' if x_state[i+2] else ('O' if z_state[i+2] else ' ')

        print(f"{cell1} | {cell2} | {cell3}")
        if i + 3 < len(indexes):
            print("--|---|---")

# Winning combinations: indices on the board
winning_combinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]

def check_winner(state):
    for combo in winning_combinations:
        if state[combo[0]] == state[combo[1]] == state[combo[2]] == 1:
            return True
    return False

if __name__ == "__main__": # execute functions without running the code
    x_state = [0] * 9
    z_state = [0] * 9

    turn = 1 # 1 for X and 0 for O

    print("Welcome to Tic Tac Toe")

    while True:
        if check_winner(x_state):
            print("X wins!")
            break
        if check_winner(z_state):
            print("O wins!")
            break
        if sum(x_state) + sum(z_state) == 9:
            print("It's a draw!")
            break

        print_board(x_state, z_state)

        if (turn == 1):
            val = int(input('X number (0-8): '))
            if (x_state[val] == 1):
                print('Enter empty box number!')
                continue
            x_state[val] = 1
            turn = 0
        else:
            val = int(input('O number (0-8): '))
            if (x_state[val] == 1):
                print('Enter empty box number!')
                continue
            z_state[val] = 1
            turn = 1
