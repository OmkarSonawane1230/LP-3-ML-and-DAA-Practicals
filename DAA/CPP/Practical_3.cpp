// Practical 3: Fractional Knapsack Problem (Greedy Method)
#include <algorithm>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

// Time: O(n log n); space: O(n) for sorting the item list.
int main() {
    vector<pair<double, double>> items = {{10, 60}, {20, 100}, {30, 120}};
    double capacity = 50;
    sort(items.begin(), items.end(), [](pair<double, double> a,
                                        pair<double, double> b) {
        return a.second / a.first > b.second / b.first;
    });

    double profit = 0;
    cout << fixed << setprecision(2);
    for (auto item : items) {
        double amount = min(item.first, capacity);
        double fraction = amount / item.first;
        profit += item.second * fraction;
        capacity -= amount;
        cout << "Weight " << item.first << ": take " << fraction << '\n';
        if (capacity == 0) break;
    }
    cout << "Maximum profit: " << profit << '\n';
}
