// Practical 6: 8-Queens Problem with First Queen Placed (Backtracking)
// For board size N: Time O(N! * N^2); Space O(N^2)

public class Practical_6 {
    static final int N = 8;

    // Check if placing a queen at (row, col) is safe from all other queens
    static boolean isSafe(int[][] board, int row, int col) {
        for (int r = 0; r < N; r++) {
            if (r == row) {
                continue;
            }
            for (int c = 0; c < N; c++) {
                if (board[r][c] == 1 && (c == col || Math.abs(c - col) == Math.abs(r - row))) {
                    return false;
                }
            }
        }
        return true;
    }

    // Place queens row by row using backtracking
    static boolean solve(int[][] board, int row, int fixedRow) {
        if (row == N) {
            return true;
        }
        if (row == fixedRow) {
            return solve(board, row + 1, fixedRow);
        }

        for (int col = 0; col < N; col++) {
            if (isSafe(board, row, col)) {
                board[row][col] = 1;
                if (solve(board, row + 1, fixedRow)) {
                    return true;
                }
                board[row][col] = 0; // Backtrack
            }
        }
        return false;
    }

    public static void main(String[] args) {
        // Fixed queen position uses 1-based row and column numbers
        int fixedRow = 1;
        int fixedCol = 1;

        int[][] board = new int[N][N];
        board[fixedRow - 1][fixedCol - 1] = 1;

        if (solve(board, 0, fixedRow - 1)) {
            System.out.println("Solution with queen at (" + fixedRow + ", " + fixedCol + "):");
            for (int r = 0; r < N; r++) {
                for (int c = 0; c < N; c++) {
                    System.out.print(board[r][c] + " ");
                }
                System.out.println();
            }
        } else {
            System.out.println("No solution found.");
        }
    }
}
