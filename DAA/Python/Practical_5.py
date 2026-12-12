# Time: O(nk); space: O(nk), assuming 0 <= k <= n.
n, k = 5, 2
dp = [[0] * (k + 1) for _ in range(n + 1)]

for i in range(n + 1):
    for j in range(min(i, k) + 1):
        if j == 0 or j == i:
            dp[i][j] = 1
        else:
            dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]

print(f"C({n}, {k}) = {dp[n][k]}")
