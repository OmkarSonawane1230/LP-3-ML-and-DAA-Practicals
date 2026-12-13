// Practical 1: Non-Recursive and Recursive Fibonacci Numbers with Time & Space Complexity Analysis
#include <iostream>
using namespace std;

long long fibonacciIterative(int n) {
    long long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        long long next = a + b;
        a = b;
        b = next;
    }
    return a;
}

long long fibonacciRecursive(int n) {
    if (n <= 1) return n;
    return fibonacciRecursive(n - 1) + fibonacciRecursive(n - 2);
}

int main() {
    int n = 8;
    cout << "Fibonacci(" << n << ") using iteration: "
         << fibonacciIterative(n) << '\n';
    cout << "Fibonacci(" << n << ") using recursion: "
         << fibonacciRecursive(n) << '\n';
    cout << "Iterative: O(n) time and O(1) space.\n";
    cout << "Recursive: O(2^n) time and O(n) call-stack space.\n";
}
