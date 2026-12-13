// Practical 5: n-Queens Matrix with First Queen Placed (Backtracking)
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

bool isSafe(const vector<vector<int>> &board, int row, int col) {
    int n = board.size();
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            if (board[r][c] &&
                (c == col || abs(r - row) == abs(c - col)))
                return false;
        }
    }
    return true;
}

bool solveQueens(vector<vector<int>> &board, int row, int fixedRow) {
    int n = board.size();
    if (row == n) return true;
    if (row == fixedRow) return solveQueens(board, row + 1, fixedRow);

    for (int col = 0; col < n; col++) {
        if (isSafe(board, row, col)) {
            board[row][col] = 1;
            if (solveQueens(board, row + 1, fixedRow)) return true;
            board[row][col] = 0; // Backtrack
        }
    }
    return false;
}

int main() {
    // Sample input: first queen position uses 1-based row and column numbers.
    int n = 8, fixedRow = 1, fixedCol = 1;
    vector<vector<int>> board(n, vector<int>(n, 0));
    board[fixedRow - 1][fixedCol - 1] = 1;

    if (solveQueens(board, 0, fixedRow - 1)) {
        for (const auto &row : board) {
            for (int cell : row) cout << cell << ' ';
            cout << '\n';
        }
    } else {
        cout << "No solution found.\n";
    }
}
