#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

// Time: O(n log n + nD); space: O(n + D), where D is the largest deadline.
struct Job {
    string id;
    int deadline;
    int profit;
};

int main() {
    vector<Job> jobs = {{"A", 2, 100}, {"B", 1, 19}, {"C", 2, 27},
                        {"D", 1, 25}, {"E", 3, 15}};
    sort(jobs.begin(), jobs.end(), [](const Job &a, const Job &b) {
        return a.profit > b.profit;
    });

    int maxDeadline = 0;
    for (const Job &job : jobs)
        maxDeadline = max(maxDeadline, job.deadline);
    vector<string> slots(maxDeadline, "");
    int totalProfit = 0;

    for (const Job &job : jobs) {
        for (int slot = min(job.deadline, maxDeadline) - 1; slot >= 0; slot--) {
            if (slots[slot].empty()) {
                slots[slot] = job.id;
                totalProfit += job.profit;
                break;
            }
        }
    }

    cout << "Selected job sequence: ";
    for (const string &job : slots)
        if (!job.empty()) cout << job << ' ';
    cout << "\nMaximum profit: " << totalProfit << '\n';
}
