# Iterative: O(n) time, O(1) space; recursive: O(2^n) time, O(n) stack.
n = 8
calls = 0


def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_rec(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)


print(f"n = {n}")
print(f"Iterative: {fib_iter(n)} (steps: {n})")
print(f"Recursive: {fib_rec(n)} (calls: {calls})")
