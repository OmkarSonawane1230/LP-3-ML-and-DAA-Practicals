# For board size N: time O(N! * N^2) with this safety check; space O(N^2).
def safe(board, row, col):
    for r in range(row):
        c = board[r].index(1) if 1 in board[r] else -1
        if c == col or abs(c - col) == row - r:
            return False
    return True


def solve(board, row, fixed_row):
    if row == 8:
        return True
    if row == fixed_row:
        return solve(board, row + 1, fixed_row)
    for col in range(8):
        if safe(board, row, col):
            board[row][col] = 1
            if solve(board, row + 1, fixed_row):
                return True
            board[row][col] = 0
    return False


# Fixed queen position uses 1-based row and column numbers.
fixed_row, fixed_col = 1, 1
board = [[0] * 8 for _ in range(8)]
board[fixed_row - 1][fixed_col - 1] = 1

if solve(board, 0, fixed_row - 1):
    for row in board:
        print(*row)
else:
    print("No solution found.")
