// Practical 4: 0-1 Knapsack Problem (Dynamic Programming or Branch and Bound)
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

// Time: O(nW); space: O(nW), where W is the knapsack capacity.
int main() {
    vector<int> weights = {1, 3, 4, 5};
    vector<int> values = {1, 4, 5, 7};
    int capacity = 7;
    int n = weights.size();
    vector<vector<int>> dp(n + 1, vector<int>(capacity + 1, 0));

    for (int i = 1; i <= n; i++) {
        for (int cap = 0; cap <= capacity; cap++) {
            dp[i][cap] = dp[i - 1][cap];
            if (weights[i - 1] <= cap)
                dp[i][cap] = max(dp[i][cap],
                    values[i - 1] + dp[i - 1][cap - weights[i - 1]]);
        }
    }

    cout << "DP table:\n";
    for (const auto &row : dp) {
        for (int value : row) cout << value << ' ';
        cout << '\n';
    }
    cout << "Maximum profit: " << dp[n][capacity] << '\n';
}
