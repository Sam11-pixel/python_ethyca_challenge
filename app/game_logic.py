import random

EMPTY = "."
PLAYER = "X"
COMPUTER = "O"


def create_empty_board():
    return [[EMPTY for _ in range(3)] for _ in range(3)]


def is_valid_move(board, x, y):
    return 0 <= x < 3 and 0 <= y < 3 and board[y][x] == EMPTY


def make_move(board, x, y, symbol):
    if not is_valid_move(board, x, y):
        raise ValueError("Invalid move")
    board[y][x] = symbol
    return board


def get_available_moves(board):
    return [(x, y) for y in range(3) for x in range(3) if board[y][x] == EMPTY]


def computer_move(board):
    available = get_available_moves(board)
    if not available:
        return board
    move = random.choice(available)
    x, y = move
    board[y][x] = COMPUTER
    return board


def check_winner(board):
    lines = (
        board +  # rows
        [[board[y][x] for y in range(3)] for x in range(3)] +  # columns
        [[board[i][i] for i in range(3)], [board[i][2 - i] for i in range(3)]]  # diagonals
    )
    for line in lines:
        if line.count(line[0]) == 3 and line[0] != EMPTY:
            return line[0]
    if all(cell != EMPTY for row in board for cell in row):
        return "Draw"
    return None
