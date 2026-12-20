print('Welcome to Tic Tac Toe')

board = [
    [0,0,0],
    [0,0,0],
    [0,0,0],
]

def print_board(board):
    print('0 -- 1 -- 2')
    for row in board:
        print(" | ".join(str(cell) for cell in row))
    print()

def win_check(board):
    if (
        # Rows
        (board[0][0] == 'X' and board[0][1] == 'X' and board[0][2] == 'X') or
        (board[1][0] == 'X' and board[1][1] == 'X' and board[1][2] == 'X') or
        (board[2][0] == 'X' and board[2][1] == 'X' and board[2][2] == 'X') or

        # Columns
        (board[0][0] == 'X' and board[1][0] == 'X' and board[2][0] == 'X') or
        (board[0][1] == 'X' and board[1][1] == 'X' and board[2][1] == 'X') or
        (board[0][2] == 'X' and board[1][2] == 'X' and board[2][2] == 'X') or

        # Diagonals
        (board[0][0] == 'X' and board[1][1] == 'X' and board[2][2] == 'X') or
        (board[0][2] == 'X' and board[1][1] == 'X' and board[2][0] == 'X')
    ):
        print('Player 1 Wins!')
        return False

    elif (
        # Rows
        (board[0][0] == 'Y' and board[0][1] == 'Y' and board[0][2] == 'Y') or
        (board[1][0] == 'Y' and board[1][1] == 'Y' and board[1][2] == 'Y') or
        (board[2][0] == 'Y' and board[2][1] == 'Y' and board[2][2] == 'Y') or

        # Columns
        (board[0][0] == 'Y' and board[1][0] == 'Y' and board[2][0] == 'Y') or
        (board[0][1] == 'Y' and board[1][1] == 'Y' and board[2][1] == 'Y') or
        (board[0][2] == 'Y' and board[1][2] == 'Y' and board[2][2] == 'Y') or

        # Diagonals
        (board[0][0] == 'Y' and board[1][1] == 'Y' and board[2][2] == 'Y') or
        (board[0][2] == 'Y' and board[1][1] == 'Y' and board[2][0] == 'Y')
    ):
        print('Player 2 Wins!')
        return False

    else:
        print('No Winners yet, continue playing!')

def player_turn(player, board):
    while True:
        if player == 'player1':
            mark = "X"
        else:
            mark = "Y"

        choice = input(f"{player} ({mark}) - pick row and col (e.g. 0 1): ").strip()
        parts = choice.split()
        row, col = int(parts[0]), int(parts[1])
        if board[row][col] == 0:
            board[row][col] = mark
            break
        print('This spot is taken, pick a new spot')

host = True
while True:

    if host:
        curr_player = 'player1'
    else:
        curr_player = 'player2'

    player_turn(curr_player, board)
    print_board(board)

    result = win_check(board)
    if result is not None:
        break

    host = not host
