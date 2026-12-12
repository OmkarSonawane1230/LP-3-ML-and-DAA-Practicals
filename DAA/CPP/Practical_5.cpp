#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

// Time: O(nk); space: O(nk), assuming 0 <= k <= n.
int main() {
    int n = 5, k = 2;
    vector<vector<int>> dp(n + 1, vector<int>(k + 1, 0));

    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= min(i, k); j++) {
            if (j == 0 || j == i) dp[i][j] = 1;
            else dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j];
        }
    }
    cout << "C(" << n << ", " << k << ") = " << dp[n][k] << '\n';
}
