#include <cstdlib>
#include <iostream>
using namespace std;

const int SIZE = 8;

// For board size N: time O(N! * N^2) with this safety check; space O(N^2).
bool isSafe(int board[SIZE][SIZE], int row, int col) {
    for (int previousRow = 0; previousRow < row; previousRow++) {
        for (int previousCol = 0; previousCol < SIZE; previousCol++)
            if (board[previousRow][previousCol] &&
                (previousCol == col || abs(previousCol - col) == row - previousRow))
                return false;
    }
    return true;
}

bool solveQueens(int board[SIZE][SIZE], int row, int fixedRow) {
    if (row == SIZE) return true;
    if (row == fixedRow) return solveQueens(board, row + 1, fixedRow);

    for (int col = 0; col < SIZE; col++) {
        if (isSafe(board, row, col)) {
            board[row][col] = 1;
            if (solveQueens(board, row + 1, fixedRow)) return true;
            board[row][col] = 0;
        }
    }
    return false;
}

int main() {
    // Fixed queen position uses 1-based row and column numbers.
    int fixedRow = 1, fixedCol = 1;
    int board[SIZE][SIZE] = {};
    board[fixedRow - 1][fixedCol - 1] = 1;

    if (solveQueens(board, 0, fixedRow - 1)) {
        cout << "Solution with queen at (" << fixedRow << ", " << fixedCol << "):\n";
        for (int row = 0; row < SIZE; row++) {
            for (int col = 0; col < SIZE; col++) cout << board[row][col] << ' ';
            cout << '\n';
        }
    } else {
        cout << "No solution found.\n";
    }
}
