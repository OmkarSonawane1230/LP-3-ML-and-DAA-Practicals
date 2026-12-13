# Practical 5: n-Queens Matrix with First Queen Placed (Backtracking)

def is_safe(board, row, col):
    # Check every queen, including the queen fixed at the starting position.
    for r in range(len(board)):
        for c in range(len(board)):
            if board[r][c] == 1:
                if c == col or abs(r - row) == abs(c - col):
                    return False
    return True


def solve_queens(board, row, fixed_row):
    n = len(board)
    if row == n:
        return True
    if row == fixed_row:
        return solve_queens(board, row + 1, fixed_row)

    for col in range(n):
        if is_safe(board, row, col):
            board[row][col] = 1
            if solve_queens(board, row + 1, fixed_row):
                return True
            board[row][col] = 0  # Backtrack
    return False


# Sample input: board size and first queen position (1-based).
n = 8
fixed_row, fixed_col = 1, 1
board = [[0] * n for _ in range(n)]
board[fixed_row - 1][fixed_col - 1] = 1

if solve_queens(board, 0, fixed_row - 1):
    for row in board:
        print(*row)
else:
    print("No solution found.")
