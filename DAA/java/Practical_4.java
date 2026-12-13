// Practical 4: 0/1 Knapsack Problem (Dynamic Programming)
// Time: O(nW); Space: O(nW), where W is the knapsack capacity

public class Practical_4 {
    public static void main(String[] args) {
        int[] weights = {1, 3, 4, 5};
        int[] values = {1, 4, 5, 7};
        int capacity = 7;
        int n = weights.length;

        int[][] dp = new int[n + 1][capacity + 1];

        // Fill DP table bottom-up
        for (int i = 1; i <= n; i++) {
            for (int cap = 0; cap <= capacity; cap++) {
                dp[i][cap] = dp[i - 1][cap]; // Skip current item
                if (weights[i - 1] <= cap) {
                    int include = values[i - 1] + dp[i - 1][cap - weights[i - 1]];
                    dp[i][cap] = Math.max(dp[i][cap], include);
                }
            }
        }

        System.out.println("DP table:");
        for (int i = 0; i <= n; i++) {
            for (int cap = 0; cap <= capacity; cap++) {
                System.out.print(dp[i][cap] + " ");
            }
            System.out.println();
        }
        System.out.println("Maximum profit: " + dp[n][capacity]);
    }
}
