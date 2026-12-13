// Practical 3: Fractional Knapsack Problem (Greedy Method)
// Time: O(n log n); Space: O(n) for sorting the items

import java.util.Arrays;

public class Practical_3 {
    static class Item {
        double weight;
        double value;

        Item(double weight, double value) {
            this.weight = weight;
            this.value = value;
        }
    }

    public static void main(String[] args) {
        Item[] items = {
            new Item(10, 60),
            new Item(20, 100),
            new Item(30, 120)
        };
        double capacity = 50;

        // Sort items in descending order of value/weight ratio
        Arrays.sort(items, (a, b) -> Double.compare(b.value / b.weight, a.value / a.weight));

        double totalProfit = 0;

        for (Item item : items) {
            if (capacity == 0) {
                break;
            }
            double amount = Math.min(item.weight, capacity);
            double fraction = amount / item.weight;
            totalProfit += item.value * fraction;
            capacity -= amount;
            System.out.printf("Weight %.0f: take %.2f%n", item.weight, fraction);
        }

        System.out.printf("Maximum profit: %.2f%n", totalProfit);
    }
}
