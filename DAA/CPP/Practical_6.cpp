// Practical 6: Analysis of Deterministic and Randomized Quick Sort
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Counts {
    int comparisons = 0;
    int swaps = 0;
};

int partition(vector<int> &values, int low, int high, Counts &counts,
              bool randomized) {
    int pivotIndex = randomized ? low + rand() % (high - low + 1) : high;
    if (pivotIndex != high) {
        swap(values[pivotIndex], values[high]);
        counts.swaps++;
    }

    int pivot = values[high];
    int smaller = low - 1;
    for (int current = low; current < high; current++) {
        counts.comparisons++;
        if (values[current] <= pivot) {
            smaller++;
            if (smaller != current) {
                swap(values[smaller], values[current]);
                counts.swaps++;
            }
        }
    }

    if (smaller + 1 != high) {
        swap(values[smaller + 1], values[high]);
        counts.swaps++;
    }
    return smaller + 1;
}

void quickSort(vector<int> &values, int low, int high, Counts &counts,
               bool randomized) {
    if (low < high) {
        int pivot = partition(values, low, high, counts, randomized);
        quickSort(values, low, pivot - 1, counts, randomized);
        quickSort(values, pivot + 1, high, counts, randomized);
    }
}

void compareSorts(const vector<int> &sample, const string &label) {
    cout << "\n" << label << " input: ";
    for (int value : sample) cout << value << ' ';

    for (bool randomized : {false, true}) {
        vector<int> values = sample;
        Counts counts;
        quickSort(values, 0, values.size() - 1, counts, randomized);
        cout << "\n" << (randomized ? "Randomized" : "Deterministic") << ": ";
        for (int value : values) cout << value << ' ';
        cout << " comparisons=" << counts.comparisons
             << ", swaps=" << counts.swaps;
    }
    cout << '\n';
}

int main() {
    srand(7); // Fixed seed makes the sample run repeatable.
    compareSorts({1, 2, 3, 4, 5, 6, 7, 8}, "Sorted");
    compareSorts({8, 3, 1, 7, 0, 10, 2, 5}, "Random");
    cout << "\nBoth versions: average O(n log n); worst case O(n^2).\n"
         << "Random pivots make consistently poor partitions less likely.\n";
}
