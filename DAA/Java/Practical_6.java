// Practical 6: Analysis of Deterministic and Randomized Quick Sort
import java.util.Random;

public class Practical_6 {
    static void swap(int[] values, int i, int j, int[] counts) {
        if (i != j) {
            int temp = values[i];
            values[i] = values[j];
            values[j] = temp;
            counts[1]++;
        }
    }

    static int partition(int[] values, int low, int high, boolean randomized,
                         int[] counts, Random random) {
        int pivotIndex = randomized ? low + random.nextInt(high - low + 1) : high;
        swap(values, pivotIndex, high, counts);
        int pivot = values[high], smaller = low - 1;

        for (int i = low; i < high; i++) {
            counts[0]++;
            if (values[i] <= pivot) {
                smaller++;
                swap(values, smaller, i, counts);
            }
        }
        swap(values, smaller + 1, high, counts);
        return smaller + 1;
    }

    static void quickSort(int[] values, int low, int high, boolean randomized,
                          int[] counts, Random random) {
        if (low < high) {
            int pivot = partition(values, low, high, randomized, counts, random);
            quickSort(values, low, pivot - 1, randomized, counts, random);
            quickSort(values, pivot + 1, high, randomized, counts, random);
        }
    }

    static void compare(int[] sample, String label) {
        System.out.println("\n" + label + " input:");
        for (boolean randomized : new boolean[]{false, true}) {
            int[] values = sample.clone();
            int[] counts = {0, 0}; // comparisons, swaps
            quickSort(values, 0, values.length - 1, randomized, counts, new Random(1));
            System.out.print(randomized ? "Randomized: " : "Deterministic: ");
            for (int value : values) System.out.print(value + " ");
            System.out.println(" comparisons=" + counts[0] + ", swaps=" + counts[1]);
        }
    }

    public static void main(String[] args) {
        compare(new int[]{1, 2, 3, 4, 5, 6, 7, 8}, "Sorted");
        compare(new int[]{8, 3, 1, 7, 0, 10, 2, 5}, "Random");
        System.out.println("\nAverage: O(n log n); worst case: O(n^2).");
        System.out.println("Random pivots make poor partitions less likely.");
    }
}
