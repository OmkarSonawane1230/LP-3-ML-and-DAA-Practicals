// Practical 5: Binomial Coefficient C(n, k) (Dynamic Programming)
// Time: O(nk); Space: O(nk), assuming 0 <= k <= n

public class Practical_5 {
    public static void main(String[] args) {
        int n = 5;
        int k = 2;

        int[][] dp = new int[n + 1][k + 1];

        // Build Pascal's triangle up to row n, column k
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= Math.min(i, k); j++) {
                if (j == 0 || j == i) {
                    dp[i][j] = 1;
                } else {
                    dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j];
                }
            }
        }

        System.out.println("C(" + n + ", " + k + ") = " + dp[n][k]);
    }
}
