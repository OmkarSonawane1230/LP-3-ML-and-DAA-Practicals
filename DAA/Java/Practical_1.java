// Practical 1: Non-Recursive and Recursive Fibonacci Numbers with Time & Space Complexity Analysis
public class Practical_1 {
    static int iterativeFib(int n) {
        int a = 0, b = 1;
        for (int i = 0; i < n; i++) {
            int next = a + b;
            a = b;
            b = next;
        }
        return a;
    }

    static int recursiveFib(int n) {
        if (n <= 1) return n;
        return recursiveFib(n - 1) + recursiveFib(n - 2);
    }

    public static void main(String[] args) {
        int n = 8;
        System.out.println("Iterative: " + iterativeFib(n));
        System.out.println("Recursive: " + recursiveFib(n));
        System.out.println("Iterative: O(n) time, O(1) space.");
        System.out.println("Recursive: O(2^n) time, O(n) call-stack space.");
    }
}
