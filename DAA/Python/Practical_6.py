# Practical 6: Analysis of Deterministic and Randomized Quick Sort
import random


def partition(values, low, high, stats, randomized):
    pivot_index = random.randint(low, high) if randomized else high
    if pivot_index != high:
        values[pivot_index], values[high] = values[high], values[pivot_index]
        stats["swaps"] += 1

    pivot = values[high]
    smaller = low - 1
    for current in range(low, high):
        stats["comparisons"] += 1
        if values[current] <= pivot:
            smaller += 1
            if smaller != current:
                values[smaller], values[current] = values[current], values[smaller]
                stats["swaps"] += 1

    if smaller + 1 != high:
        values[smaller + 1], values[high] = values[high], values[smaller + 1]
        stats["swaps"] += 1
    return smaller + 1


def quick_sort(values, low, high, stats, randomized):
    if low < high:
        pivot = partition(values, low, high, stats, randomized)
        quick_sort(values, low, pivot - 1, stats, randomized)
        quick_sort(values, pivot + 1, high, stats, randomized)


def compare_sorts(sample, label):
    print(f"\n{label} input: {sample}")
    for randomized in (False, True):
        values = sample.copy()
        stats = {"comparisons": 0, "swaps": 0}
        quick_sort(values, 0, len(values) - 1, stats, randomized)
        name = "Randomized" if randomized else "Deterministic"
        print(f"{name}: {values}, comparisons={stats['comparisons']}, "
              f"swaps={stats['swaps']}")


compare_sorts([1, 2, 3, 4, 5, 6, 7, 8], "Sorted")
compare_sorts([8, 3, 1, 7, 0, 10, 2, 5], "Random")
print("\nBoth versions: average O(n log n); worst case O(n^2).")
print("Random pivots make consistently poor partitions less likely.")
