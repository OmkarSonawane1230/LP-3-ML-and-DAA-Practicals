// Practical 4: 0-1 Knapsack Problem (Dynamic Programming or Branch and Bound)
public class Practical_4 {
    public static void main(String[] args) {
        int[] weights = {1, 3, 4, 5};
        int[] values = {1, 4, 5, 7};
        int capacity = 7;
        int[][] dp = new int[weights.length + 1][capacity + 1];

        for (int i = 1; i <= weights.length; i++) {
            for (int cap = 0; cap <= capacity; cap++) {
                dp[i][cap] = dp[i - 1][cap];
                if (weights[i - 1] <= cap)
                    dp[i][cap] = Math.max(dp[i][cap],
                            values[i - 1] + dp[i - 1][cap - weights[i - 1]]);
            }
        }

        System.out.println("Maximum profit: " + dp[weights.length][capacity]);
    }
}
