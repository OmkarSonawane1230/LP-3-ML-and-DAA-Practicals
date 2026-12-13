# Practical 1: Non-Recursive and Recursive Fibonacci Numbers with Time & Space Complexity Analysis

def fibonacci_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


n = 8
print(f"Fibonacci({n}) using iteration: {fibonacci_iterative(n)}")
print(f"Fibonacci({n}) using recursion: {fibonacci_recursive(n)}")
print("Iterative: O(n) time and O(1) space.")
print("Recursive: O(2^n) time and O(n) call-stack space.")
