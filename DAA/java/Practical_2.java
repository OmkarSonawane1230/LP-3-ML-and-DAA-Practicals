// Practical 2: Job Sequencing with Deadlines (Greedy Method)
// Time: O(n log n + nD); Space: O(n + D), where D is the largest deadline

import java.util.Arrays;

public class Practical_2 {
    static class Job {
        String id;
        int deadline;
        int profit;

        Job(String id, int deadline, int profit) {
            this.id = id;
            this.deadline = deadline;
            this.profit = profit;
        }
    }

    public static void main(String[] args) {
        Job[] jobs = {
            new Job("A", 2, 100),
            new Job("B", 1, 19),
            new Job("C", 2, 27),
            new Job("D", 1, 25),
            new Job("E", 3, 15)
        };

        // Sort jobs in descending order of profit
        Arrays.sort(jobs, (a, b) -> b.profit - a.profit);

        // Find maximum deadline to create time slots
        int maxDeadline = 0;
        for (Job job : jobs) {
            if (job.deadline > maxDeadline) {
                maxDeadline = job.deadline;
            }
        }

        String[] slots = new String[maxDeadline];
        int totalProfit = 0;

        // Place each job in the latest available slot before its deadline
        for (Job job : jobs) {
            for (int slot = Math.min(job.deadline, maxDeadline) - 1; slot >= 0; slot--) {
                if (slots[slot] == null) {
                    slots[slot] = job.id;
                    totalProfit += job.profit;
                    break;
                }
            }
        }

        System.out.print("Selected jobs: ");
        boolean first = true;
        for (String jobId : slots) {
            if (jobId != null) {
                if (!first) {
                    System.out.print(" -> ");
                }
                System.out.print(jobId);
                first = false;
            }
        }
        System.out.println();
        System.out.println("Maximum profit: " + totalProfit);
    }
}
