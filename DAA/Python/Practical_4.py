# Practical 4: 0-1 Knapsack Problem (Dynamic Programming or Branch and Bound)
# Time: O(nW); space: O(nW), where W is the knapsack capacity.
weights, values, capacity = [1, 3, 4, 5], [1, 4, 5, 7], 7
dp = [[0] * (capacity + 1) for _ in range(len(weights) + 1)]

for i in range(1, len(weights) + 1):
    for cap in range(capacity + 1):
        dp[i][cap] = dp[i - 1][cap]
        if weights[i - 1] <= cap:
            dp[i][cap] = max(dp[i][cap],
                             values[i - 1] + dp[i - 1][cap - weights[i - 1]])

print("DP table:")
for row in dp:
    print(row)
print("Maximum profit:", dp[-1][-1])
