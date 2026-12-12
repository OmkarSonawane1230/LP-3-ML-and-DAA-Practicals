#include <iostream>
using namespace std;

// Iterative: O(n) time, O(1) space; recursive: O(2^n) time, O(n) stack.
long long fibIter(int n, int &steps) {
    long long a = 0, b = 1;
    for (steps = 0; steps < n; steps++) {
        long long next = a + b;
        a = b;
        b = next;
    }
    return a;
}

long long fibRec(int n, int &calls) {
    calls++;
    if (n <= 1) return n;
    return fibRec(n - 1, calls) + fibRec(n - 2, calls);
}

int main() {
    int n = 8;
    int steps, calls = 0;
    cout << "n = " << n << '\n';
    cout << "Iterative: " << fibIter(n, steps) << " (steps: " << steps << ")\n";
    cout << "Recursive: " << fibRec(n, calls) << " (calls: " << calls << ")\n";
}
