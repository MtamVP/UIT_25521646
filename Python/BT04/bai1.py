# Constants for players and empty space
PLAYER_X = 'X'
PLAYER_O = 'O'
EMPTY = '_'

def evaluate(board):
    """
    Checks the board state and returns a score.
    +10 if X wins, -10 if O wins, 0 otherwise.
    """
    # Check rows for a win
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] != EMPTY:
            return 10 if board[row][0] == PLAYER_X else -10

    # Check columns for a win
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != EMPTY:
            return 10 if board[0][col] == PLAYER_X else -10

    # Check diagonals for a win
    if (board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY) or \
       (board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY):
        return 10 if board[1][1] == PLAYER_X else -10

    # No win, so it's a tie or the game is ongoing
    return 0

def is_moves_left(board):
    """
    Returns True if there are empty spaces on the board, False otherwise.
    """
    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                return True
    return False

def minimax(board, depth, is_maximizing_player):
    """
    The Minimax algorithm.
    """
    score = evaluate(board)

    # If Maximizer ('X') has won, return their score
    if score == 10:
        return score - depth

    # If Minimizer ('O') has won, return their score
    if score == -10:
        return score + depth

    # If there are no more moves and no winner, it's a tie
    if not is_moves_left(board):
        return 0

    if is_maximizing_player:
        best_score = -float('inf')
        for row in range(3):
            for col in range(3):
                if board[row][col] == EMPTY:
                    # Make the move
                    board[row][col] = PLAYER_X
                    # Recur for the next move
                    best_score = max(best_score, minimax(board, depth + 1, not is_maximizing_player))
                    # Undo the move
                    board[row][col] = EMPTY
        return best_score
    else:  # Minimizing player ('O')
        best_score = float('inf')
        for row in range(3):
            for col in range(3):
                if board[row][col] == EMPTY:
                    # Make the move
                    board[row][col] = PLAYER_O
                    # Recur for the next move
                    best_score = min(best_score, minimax(board, depth + 1, not is_maximizing_player))
                    # Undo the move
                    board[row][col] = EMPTY
        return best_score

def nextMove(player, board):
    """
    Finds the best move for the current player using Minimax.
    """
    best_move_row = -1
    best_move_col = -1

    if player == PLAYER_X:
        best_score = -float('inf')
        for row in range(3):
            for col in range(3):
                if board[row][col] == EMPTY:
                    board[row][col] = player
                    current_score = minimax(board, 0, False)
                    board[row][col] = EMPTY
                    if current_score > best_score:
                        best_score = current_score
                        best_move_row = row
                        best_move_col = col
    else:  # player == PLAYER_O
        best_score = float('inf')
        for row in range(3):
            for col in range(3):
                if board[row][col] == EMPTY:
                    board[row][col] = player
                    current_score = minimax(board, 0, True)
                    board[row][col] = EMPTY
                    if current_score < best_score:
                        best_score = current_score
                        best_move_row = row
                        best_move_col = col

    print(f"{best_move_row} {best_move_col}")


board_example = [
    ['X', 'O', 'X'],
    ['O', 'O', '_'],
    ['_', '_', '_']
]

print("Example 1: Player O's turn")
nextMove(PLAYER_O, board_example) # Expected output: 1 2 (Block X from winning)
print("-" * 20)

board_example_2 = [
    ['X', '_', 'O'],
    ['_', 'X', '_'],
    ['_', 'O', '_']
]

print("Example 2: Player O's turn")
nextMove(PLAYER_O, board_example_2) # Expected output: 2 0 (Block X from winning)