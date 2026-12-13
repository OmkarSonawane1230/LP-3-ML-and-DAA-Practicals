// Practical 5: n-Queens Matrix with First Queen Placed (Backtracking)
public class Practical_5 {
    static boolean safe(int[][] board, int row, int col) {
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board.length; c++) {
                if (board[r][c] == 1
                        && (c == col || Math.abs(r - row) == Math.abs(c - col)))
                    return false;
            }
        }
        return true;
    }

    static boolean solve(int[][] board, int row, int fixedRow) {
        if (row == board.length) return true;
        if (row == fixedRow) return solve(board, row + 1, fixedRow);

        for (int col = 0; col < board.length; col++) {
            if (safe(board, row, col)) {
                board[row][col] = 1;
                if (solve(board, row + 1, fixedRow)) return true;
                board[row][col] = 0; // Backtrack
            }
        }
        return false;
    }

    public static void main(String[] args) {
        int n = 8, fixedRow = 1, fixedCol = 1; // 1-based position
        int[][] board = new int[n][n];
        board[fixedRow - 1][fixedCol - 1] = 1;

        if (solve(board, 0, fixedRow - 1)) {
            for (int[] row : board) {
                for (int cell : row) System.out.print(cell + " ");
                System.out.println();
            }
        } else {
            System.out.println("No solution found.");
        }
    }
}
