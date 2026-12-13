// Practical 3: Fractional Knapsack Problem (Greedy Method)
public class Practical_3 {
    public static void main(String[] args) {
        double[][] items = {{10, 60}, {20, 100}, {30, 120}}; // weight, value
        double capacity = 50;

        // Sort items by value/weight ratio.
        for (int i = 0; i < items.length; i++) {
            for (int j = i + 1; j < items.length; j++) {
                if (items[j][1] / items[j][0] > items[i][1] / items[i][0]) {
                    double[] temp = items[i];
                    items[i] = items[j];
                    items[j] = temp;
                }
            }
        }

        double profit = 0;
        for (double[] item : items) {
            if (capacity == 0) break;
            double amount = Math.min(item[0], capacity);
            profit += item[1] * amount / item[0];
            capacity -= amount;
        }
        System.out.println("Maximum profit: " + profit);
    }
}
