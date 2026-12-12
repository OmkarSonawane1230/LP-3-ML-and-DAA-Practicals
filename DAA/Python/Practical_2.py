# Time: O(n log n + nD); space: O(n + D), where D is the largest deadline.
jobs = [("A", 2, 100), ("B", 1, 19), ("C", 2, 27),
        ("D", 1, 25), ("E", 3, 15)]
jobs.sort(key=lambda job: job[2], reverse=True)
slots = [None] * max(job[1] for job in jobs)
profit = 0

for job_id, deadline, value in jobs:
    for slot in range(min(deadline, len(slots)) - 1, -1, -1):
        if slots[slot] is None:
            slots[slot] = job_id
            profit += value
            break

print("Selected jobs:", " -> ".join(job for job in slots if job))
print("Maximum profit:", profit)
