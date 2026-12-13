// Practical 1: Fibonacci Numbers (Iterative and Recursive)
// Iterative: O(n) time, O(1) space
// Recursive: O(2^n) time, O(n) stack space

public class Practical_1 {
    static int calls = 0;

    // Iterative approach
    static long fibIter(int n) {
        long a = 0, b = 1;
        for (int i = 0; i < n; i++) {
            long next = a + b;
            a = b;
            b = next;
        }
        return a;
    }

    // Recursive approach
    static long fibRec(int n) {
        calls++;
        if (n <= 1) {
            return n;
        }
        return fibRec(n - 1) + fibRec(n - 2);
    }

    public static void main(String[] args) {
        int n = 8;

        System.out.println("n = " + n);
        System.out.println("Iterative: " + fibIter(n) + " (steps: " + n + ")");
        System.out.println("Recursive: " + fibRec(n) + " (calls: " + calls + ")");
    }
}
